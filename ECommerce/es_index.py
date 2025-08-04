# es_index.py
# import os
# import django

# # Set up the Django environment
# os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ECommerce.settings")
# django.setup()

# from elasticsearch import Elasticsearch
# from Shop.models import Products

# # Connect to Elasticsearch
# es = Elasticsearch("http://localhost:9200")

# def index_products():
#     if not es.indices.exists(index="products"):
#         es.indices.create(index="products")

#     for product in Products.objects.all():
#         doc = {
#             "name": product.name,
#             "description": product.description,
#             "price": product.price,
#             "category": product.category.name,
#         }
#         es.index(index="products", id=product.id, document=doc)

# if __name__ == "__main__":
#     index_products()

import os
import django

# Setup Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ECommerce.settings")
django.setup()

from elasticsearch import Elasticsearch
from Shop.models import Products

# Connect to Elasticsearch
es = Elasticsearch("http://localhost:9200")

def index_products():
    # Delete existing index (optional, but helps with fresh data/testing)
    if es.indices.exists(index="products"):
        es.indices.delete(index="products")

    # Define mapping with correct field types
    es.indices.create(
        index="products",
        body={
            "mappings": {
                "properties": {
                    "name": {"type": "text"},
                    "description": {"type": "text"},
                    "price": {"type": "float"},  # ✅ Important for range filters
                    "category": {"type": "text"}
                }
            }
        }
    )

    # Index all products from database
    for product in Products.objects.all():
        doc = {
            "name": product.name,
            "description": product.description,
            "price": float(product.price),  # ✅ Cast to float
            "category": product.category.name
        }

        es.index(index="products", id=product.id, document=doc)

    print("Indexing complete.")

# Call the function
if __name__ == "__main__":
    index_products()

