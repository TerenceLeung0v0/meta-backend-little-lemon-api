from django.core.management.base import BaseCommand
from restaurant.models import Menu

class Command(BaseCommand):
    help = 'Seeds the Little Lemon database with standard menu items and descriptions'

    def handle(self, *args, **options):
        self.stdout.write("Starting database seeding via BaseCommand...")

        menu_items = [
            {
                "name": "Bruschetta",
                "price": 10,
                "description": "Delicious grilled bread topped with tomatoes, garlic, and fresh herbs."
            },
            {
                "name": "Greek salad",
                "price": 12,
                "description": "Crisp cucumbers, tomatoes, red onions, feta cheese, and olives."
            },
            {
                "name": "Grilled fish",
                "price": 20,
                "description": "Fresh catch of the day seasoned and grilled over an open flame."
            },
            {
                "name": "Lemon dessert",
                "price": 8,
                "description": "Light, tart, and creamy citrus dessert signature house specialty."
            }
        ]

        for item in menu_items:
            obj, created = Menu.objects.get_or_create(
                name=item["name"],
                defaults={
                    "price": item["price"],
                    "menu_item_description": item["description"]
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created: {obj.name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Already exists: {obj.name}"))

        self.stdout.write(self.style.SUCCESS("Database seeding process finished successfully!"))