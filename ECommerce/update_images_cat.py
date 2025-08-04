from Shop.models import Category

data = {
    "Smartphones": "https://rukminim2.flixcart.com/image/300/300/xif0q/mobile/t/0/g/-original-imah4zp7fvqp8wev.jpeg",
    "Laptops": "https://lap.lk/wp-content/uploads/2023/01/78a17af1-1690-4704-b497-a19e3b7b6574.jpg.webp",
    "Televisions":"https://pittappillilonline.com/public/uploads/products/lloyd-108-cm-43-inches-hd-ready-smart-led-tv-43fs550e64e6e7b55aa9a.JPG",
    "Toys":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQyCxXj9gf-WesTiLQctR_w_JnI-BV1O-vc2A&s",
    "Home Appliances":"https://media.istockphoto.com/id/1446609885/photo/3d-illustration.jpg?s=612x612&w=0&k=20&c=CyPRMZ7rN8jbbKWkdNR1Gn486jlwfB8xHgAJtuVZp1I=",
    "Kitchen Appliances":"https://t3.ftcdn.net/jpg/03/65/81/02/360_F_365810231_cYeju5TPxuyYPtvbEJa9Nliv1JQJrByK.jpg",
    "Furniture":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQLwKPhgrToiXrB8S-pL4NW5RCp3SjWl-NfNQ&s",
    "Home Decors":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRf0omM4xiSLnf-TZOxiPpy664P7qbzZXzBzw&s",
    "Pet Food & Supplies":"https://www.shutterstock.com/image-photo/pet-supplies-on-white-background-260nw-1364257328.jpg",
}

for name, url in data.items():
    try:
        cat = Category.objects.get(name=name)
        cat.image_url = url
        cat.save()
        print(f"Updated {name}")
    except Category.DoesNotExist:
        print(f"Category {name} not found")
