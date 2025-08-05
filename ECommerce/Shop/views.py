from django.shortcuts import render, get_object_or_404, redirect
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Category, Products
from .serializers import CategoryListSerializer, ProductSerializer, CategoryDetailSerializer
from elasticsearch import Elasticsearch
from rest_framework.permissions import IsAuthenticated
from utils.authentication import CookieJWTAuthentication, get_user_from_jwt
from rest_framework.decorators import authentication_classes,permission_classes
from django.http import HttpResponseRedirect, JsonResponse
from django.core.paginator import Paginator
from urllib.parse import unquote
from .extract_price import extract_price_range
from django.db.models import Q, Case, When

es=Elasticsearch("http://localhost:9200")

def logout_view(request):
    response = HttpResponseRedirect("/") 
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    response.delete_cookie("csrftoken")
    response.delete_cookie("sessionid") 
    return response

def temp_view(request):
    return render(request, "temp_view.html")

def category_list(request):
    user= get_user_from_jwt(request)
    if not user:
        return redirect('signin')
    
    categories = Category.objects.all()
    paginator=Paginator(categories, 6)

    pg_no=request.GET.get("page")
    page_obj=paginator.get_page(pg_no)
    return render(request, "shop/categories.html", {'user':user,'page_obj':page_obj})

def category_detail(request,name):
    user= get_user_from_jwt(request)
    if not user:
        return redirect('signin')
    category = get_object_or_404(Category, name=name)
    products=category.products.all()

    paginator=Paginator(products, 6)
    pg_no=request.GET.get("page")
    page_obj=paginator.get_page(pg_no)
    return render(request, 'shop/category_detail.html', {'category':category, 'user':user, 'page_obj':page_obj})

def product_detail(request,name):
    user= get_user_from_jwt(request)
    if not user:
        return redirect('signin')
    product=get_object_or_404(Products, name=name)
    return render(request, "shop/product_detail.html", {'product':product, 'user':user})

def all_product(request):
    query_given = request.GET.get("q","").strip()
    query=query_given
    products_search=request.GET.get("products","").strip()
    print(products_search)
    print(query)
    user= get_user_from_jwt(request)
    if not user:
        return redirect('signin')
    if products_search:
        decoded = unquote(products_search)

        # Split by comma into a list of product names
        # product_names = [name.strip() for name in decoded.split(",") if name.strip()]
        # products=Products.objects.filter(name__in=product_names)


        product_names = [name.strip() for name in decoded.split(",") if name.strip()]
        query = Q()
        for name in product_names:
            query |= Q(name__iexact=name)

        products_qs = Products.objects.filter(query)
        preserved_order = Case(*[When(name=name, then=pos) for pos, name in enumerate(product_names)])
        products = products_qs.order_by(preserved_order)
    else:
        products = Products.objects.all()
    paginator=Paginator(products, 6)
    pg_no=request.GET.get("page")
    page_obj=paginator.get_page(pg_no)
    return render(request, "shop/all_products.html", {'products':products, 'user':user, 'page_obj':page_obj, "query":query_given})

def search_type_view(request):
    user= get_user_from_jwt(request)
    if not user:
        return redirect('signin')
    query = request.GET.get("q", "").strip()

    if not query:
        return JsonResponse({"error": "Empty query"}, status=400)

    # Case-insensitive match
    try:
        category = Category.objects.get(name__iexact=query)
        return JsonResponse({"type": "category", "name": category.name})
    except Category.DoesNotExist:
        pass

    try:
        product = Products.objects.get(name__iexact=query)
        return JsonResponse({"type": "product", "name": product.name})
    except Products.DoesNotExist:
        pass

    # price_range = extract_price_range(query)

    # es_query = {
    #     "query": {
    #         "bool": {
    #             "must": {
    #                 "multi_match": {
    #                     "query": query,
    #                     "fields": ["name", "description"],
    #                     #"type": "most_fields",
    #                     "fuzziness": "auto"
    #                 }
    #             }
    #         }
    #     }
    # }

    # if price_range:
    #     es_query["query"]["bool"]["filter"] = {
    #         "range": {
    #             "price": price_range
    #         }
    #     }

    # try:
    #     es_result = es.search(index="products", body=es_query)
    #     hits = es_result.get("hits", {}).get("hits", [])

    #     if hits:
    #         products = [hit["_source"]["name"] for hit in hits]
    #         return JsonResponse({
    #             "type": "elasticsearch",
    #             "products": products
    #         })

    # except Exception as e:
    #     print(f"Elasticsearch error: {e}")

    price_range = extract_price_range(query)
    print(price_range)

    es_query = {
        "query": {
            "multi_match": {
                "query": query,
                "fields": ["name^2", "description^2", "category^3"],
                "type": "most_fields",
                "fuzziness": "auto"
            }
        },
        "_source": ["name", "price", "category"],
        "size": 100
    }

    try:
        exist_product_names = Products.objects.values_list("name", flat=True)
        match_prod=[]
        for name in exist_product_names:
            if name.lower() in query.lower():
                match_prod += Products.objects.filter(name__iexact=name)
        
        product_names_match = [prod.name for prod in match_prod]
        print("\n\n",product_names_match,"\n\n")
        es_result = es.search(index="products", body=es_query)
        hits = es_result.get("hits", {}).get("hits", [])

        if not hits:
            return JsonResponse({"type": "none"})

        # Step 1: Count category frequency in hits to infer best match
        from collections import Counter
        category_counter = Counter(hit["_source"]["category"].lower() for hit in hits if "category" in hit["_source"])
        most_common_category = category_counter.most_common(1)[0][0] if category_counter else None

        # Step 2: Filter by inferred category + price range
        filtered_products = []
        for hit in hits:
            src = hit["_source"]
            name = src.get("name")
            price = src.get("price", 0)
            category = src.get("category", "").lower()

            if most_common_category and category != most_common_category:
                continue

            # if price_range:
            #     if "gte" in price_range and price < price_range["gte"]:
            #         continue
            #     if "lte" in price_range and price > price_range["lte"]:
            #         continue

            # Apply price filtering
            # Apply price filtering including 'between'
            if price_range:
                gte = price_range.get("gte")
                lte = price_range.get("lte")

                # if gte is not None and lte is not None:
                #     if not (gte <= price <= lte):
                #         continue
                if gte is not None and price < gte:
                    print(f"Skipping {name}: price {price} < gte {price_range['gte']}")
                    continue
                elif lte is not None and price > lte:
                    print(f"Skipping {name}: price {price} > lte {price_range['lte']}")
                    continue



            filtered_products.append((hit["_score"], name))

        # Sort by relevance
        filtered_products.sort(reverse=True)

        product_names_es = [name for _, name in filtered_products if name not in product_names_match]
        product_names=product_names_match+product_names_es

        print(product_names,"\n\n")

        if product_names:
            return JsonResponse({
                "type": "elasticsearch",
                "category": most_common_category,
                "products": product_names
            })

    except Exception as e:
        print(f"Elasticsearch error: {e}")

    return JsonResponse({"type": "none"})

@authentication_classes([CookieJWTAuthentication])
@permission_classes([IsAuthenticated])
class CategoryListView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        serializer = CategoryListSerializer(categories, many=True)
        return Response(serializer.data)

@authentication_classes([CookieJWTAuthentication])
@permission_classes([IsAuthenticated])
class CategoryDetailView(APIView):
    def get(self, request, name):
        category = get_object_or_404(Category, name=name)
        serializer = CategoryDetailSerializer(category)
        return Response(serializer.data)

@authentication_classes([CookieJWTAuthentication])
@permission_classes([IsAuthenticated])
class ProductDetailView(APIView):
    def get(self, request, name):
        product = get_object_or_404(Products, name=name)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

@authentication_classes([CookieJWTAuthentication])
@permission_classes([IsAuthenticated])
class AllProductView(APIView):
    def get(self, request):
        products = Products.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)
