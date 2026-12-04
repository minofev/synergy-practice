from django.test import Client, TestCase
from django.urls import reverse

from .models import Visitor


class VisitorModelTests(TestCase):
    def test_string_representation_is_name(self) -> None:
        visitor = Visitor(name="Александр")
        self.assertEqual(str(visitor), "Александр")


class HomeViewTests(TestCase):
    def setUp(self) -> None:
        self.url = reverse("greetings:home")

    def test_page_contains_csrf_token(self) -> None:
        response = self.client.get(self.url)
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_valid_name_is_saved_and_greeted(self) -> None:
        response = self.client.post(self.url, {"name": "  Мария  "})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Visitor.objects.filter(name="Мария").exists())
        self.assertContains(response, "Мария")

    def test_empty_name_is_not_saved(self) -> None:
        response = self.client.post(self.url, {"name": "   "})
        self.assertEqual(Visitor.objects.count(), 0)
        self.assertFormError(response.context["form"], "name", "Введите имя.")

    def test_post_without_csrf_is_rejected(self) -> None:
        csrf_client = Client(enforce_csrf_checks=True)
        response = csrf_client.post(self.url, {"name": "Иван"})
        self.assertEqual(response.status_code, 403)
