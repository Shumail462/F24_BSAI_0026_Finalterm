from django.contrib.auth import get_user_model
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.urls import reverse
from .models import Category, Ticket


class CampusFixTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.owner = User.objects.create_user(username="staff1", password="Example-password-01!")
        cls.other = User.objects.create_user(username="student1", password="Example-password-02!")
        cls.category = Category.objects.create(name="Network")
        cls.ticket = Ticket.objects.create(
            title="Broken Wi-Fi", description="Connection lost", category=cls.category,
            priority=Ticket.Priority.HIGH, reporter=cls.owner,
        )

    def test_login_required_for_every_ticket_page(self):
        for url in (reverse("ticket_list"), self.ticket.get_absolute_url(),
                    reverse("ticket_create"), reverse("ticket_update", args=[self.ticket.pk])):
            response = self.client.get(url)
            self.assertRedirects(response, reverse("login") + "?next=" + url)

    def test_list_and_detail(self):
        self.client.force_login(self.owner)
        newer = Ticket.objects.create(title="Newer issue", description="New", category=self.category, reporter=self.other)
        response = self.client.get(reverse("ticket_list"))
        self.assertEqual(list(response.context["tickets"]), [newer, self.ticket])
        self.assertContains(response, "staff1")
        self.assertContains(response, "High")
        self.assertContains(self.client.get(self.ticket.get_absolute_url()), "Connection lost")

    def test_empty_list(self):
        Ticket.objects.all().delete()
        self.client.force_login(self.owner)
        self.assertContains(self.client.get(reverse("ticket_list")), "No tickets yet.")

    def test_short_title_and_automatic_reporter(self):
        self.client.force_login(self.other)
        data = {"title": "Bad", "description": "Test", "priority": "Low", "category": self.category.pk}
        response = self.client.post(reverse("ticket_create"), data)
        self.assertContains(response, "Title must contain at least 5 characters.")
        self.assertEqual(Ticket.objects.count(), 1)
        data.update(title="New ticket", reporter=self.owner.pk)
        response = self.client.post(reverse("ticket_create"), data)
        ticket = Ticket.objects.get(title="New ticket")
        self.assertEqual(ticket.reporter, self.other)
        self.assertRedirects(response, ticket.get_absolute_url())

    def test_only_reporter_can_edit(self):
        url = reverse("ticket_update", args=[self.ticket.pk])
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(url).status_code, 403)
        self.assertEqual(self.client.post(url, {"title": "Not allowed"}).status_code, 403)
        self.assertNotContains(self.client.get(self.ticket.get_absolute_url()), 'href="' + url + '"')
        self.client.force_login(self.owner)
        self.assertContains(self.client.get(self.ticket.get_absolute_url()), 'href="' + url + '"')
        response = self.client.post(url, {
            "title": "Updated issue", "description": "Updated", "priority": "Medium", "category": self.category.pk,
        })
        self.assertRedirects(response, self.ticket.get_absolute_url())
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, "Updated issue")
        self.assertEqual(self.ticket.reporter, self.owner)

    def test_protected_category_and_cascading_user(self):
        with self.assertRaises(ProtectedError):
            self.category.delete()
        self.owner.delete()
        self.assertFalse(Ticket.objects.filter(pk=self.ticket.pk).exists())
        self.category.delete()

    def test_login_and_logout(self):
        response = self.client.post(reverse("login"), {"username": "staff1", "password": "Example-password-01!"})
        self.assertRedirects(response, reverse("ticket_list"))
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("login"))
