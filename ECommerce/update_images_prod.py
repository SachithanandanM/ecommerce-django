from Shop.models import Products

data = {
  "Pigeon Pop-up Toaster": "https://images-eu.ssl-images-amazon.com/images/I/51x15vgzI2L._AC_UL210_SR210,210_.jpg",
  "Butterfly Rapid Electric Hot Water Kettle":"https://m.media-amazon.com/images/I/31luY+TGm+L._UF894,1000_QL80_.jpg",
  "Prestige PIC 20 Induction Cooktop":"https://m.media-amazon.com/images/I/71+18JpxhOL.jpg"
}


for name, url in data.items():
    try:
        prod = Products.objects.get(name=name)
        prod.image_url = url
        prod.save()
        print(f"Updated {name}")
    except Products.DoesNotExist:
        print(f"Product {name} not found")
