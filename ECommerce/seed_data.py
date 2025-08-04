from Shop.models import Products, Category

# Fetch the Kitchen Appliances category
kitchen_category = Category.objects.get(name__iexact="Kitchen Appliances")

# Get the product to update
product = Products.objects.get(id=69)

# Update product fields
product.name = "Prestige PIC 20 Induction Cooktop"
product.description = "1200-watt induction cooktop with push-button controls, automatic voltage regulator, and Indian menu options."
product.price = 1899.00
product.quantity = 30
product.image_url = "https://m.media-amazon.com/images/I/51KtxqL+q1L._SL1000_.jpg"
product.category = kitchen_category

# Save the changes
product.save()
