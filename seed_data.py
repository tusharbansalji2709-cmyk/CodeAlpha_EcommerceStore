"""
Run with: python seed_data.py
Creates sample categories and products for demo.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Category, Product

# Categories
cats = {}
for name, slug in [('Electronics', 'electronics'), ('Clothing', 'clothing'), ('Books', 'books'), ('Home & Kitchen', 'home-kitchen')]:
    c, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name})
    cats[slug] = c
    print(f'Category: {name}')

# Products
products = [
    ('Wireless Earbuds Pro', 'wireless-earbuds-pro', 'High-quality wireless earbuds with 30h battery life, active noise cancellation, and IPX5 water resistance.', 1999, 25, 'electronics'),
    ('USB-C Fast Charger', 'usb-c-fast-charger', '65W GaN fast charger compatible with laptops, phones, and tablets. Compact design.', 799, 50, 'electronics'),
    ('Bluetooth Speaker', 'bluetooth-speaker', 'Portable 20W speaker with 360° sound, 12h playtime, and waterproof body.', 2499, 15, 'electronics'),
    ('Classic White Tee', 'classic-white-tee', 'Premium 100% cotton crew-neck t-shirt. Comfortable, durable, and timeless.', 299, 100, 'clothing'),
    ('Slim Fit Jeans', 'slim-fit-jeans', 'Stretch denim slim-fit jeans available in multiple washes. All-day comfort.', 999, 60, 'clothing'),
    ('Hoodie - Navy Blue', 'hoodie-navy-blue', 'Warm fleece-lined hoodie with kangaroo pocket and adjustable drawstring.', 799, 40, 'clothing'),
    ('Clean Code', 'clean-code', 'A handbook of agile software craftsmanship by Robert C. Martin. Essential for every developer.', 499, 30, 'books'),
    ('Atomic Habits', 'atomic-habits', 'An easy & proven way to build good habits & break bad ones by James Clear.', 399, 45, 'books'),
    ('The Pragmatic Programmer', 'pragmatic-programmer', 'Your journey to mastery — classic software engineering guide, 20th Anniversary Edition.', 549, 20, 'books'),
    ('Stainless Steel Bottle', 'stainless-steel-bottle', '1L insulated bottle keeps drinks cold 24h, hot 12h. BPA-free and leak-proof.', 599, 80, 'home-kitchen'),
    ('Pour-Over Coffee Set', 'pour-over-coffee-set', 'Complete pour-over kit with glass carafe, filter holder, and 50 paper filters.', 899, 25, 'home-kitchen'),
    ('Bamboo Cutting Board', 'bamboo-cutting-board', 'Large eco-friendly bamboo cutting board with juice groove and non-slip feet.', 349, 35, 'home-kitchen'),
]

for name, slug, desc, price, stock, cat_slug in products:
    p, created = Product.objects.get_or_create(slug=slug, defaults={
        'name': name,
        'description': desc,
        'price': price,
        'stock': stock,
        'category': cats[cat_slug],
    })
    print(f'{"Created" if created else "Exists "}: {name}')

print('\n✅ Seed complete! Run the dev server and visit http://127.0.0.1:8000')
print('   Admin: python manage.py createsuperuser')
