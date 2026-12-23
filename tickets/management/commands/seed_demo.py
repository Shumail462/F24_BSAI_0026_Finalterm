from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from tickets.models import Category, Ticket


class Command(BaseCommand):
    help = "Create repeatable local demo records (two users, two categories, three tickets)."

    def handle(self, *args, **options):
        User = get_user_model()
        users = {}
        for username in ("staff1", "student1"):
            user, created = User.objects.get_or_create(username=username)
            if created:
                user.set_password("CampusFix-demo-2026!")
                user.save()
            users[username] = user
        network, _ = Category.objects.get_or_create(name="Network")
        hardware, _ = Category.objects.get_or_create(name="Hardware")
        records = [
            ("Slow Wi-Fi in Lab 2", "The Wi-Fi disconnects frequently during lab sessions.", "High", network, users["student1"]),
            ("Projector not displaying", "The classroom projector does not show the connected laptop screen.", "Medium", hardware, users["staff1"]),
            ("Keyboard key stuck", "A keyboard in the computer lab has a stuck Enter key.", "Low", hardware, users["student1"]),
        ]
        for title, description, priority, category, reporter in records:
            Ticket.objects.get_or_create(title=title, reporter=reporter, defaults={
                "description": description, "priority": priority, "category": category,
            })
        self.stdout.write(self.style.SUCCESS("Demo records ready. New demo users use CampusFix-demo-2026!"))
