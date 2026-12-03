from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import CartModel


class StorefrontTests(TestCase):
    fixtures = ["demo_products"]

    def setUp(self):
        self.customer = get_user_model().objects.create_user(username="customer")

    def test_search_finds_matching_product(self):
        response = self.client.get(reverse("home"), {"search": "Python"})
        self.assertContains(response, "Python Starter Book")
        self.assertNotContains(response, "Wireless Headphones")

    def test_cart_actions_require_post_and_respect_ownership(self):
        self.client.force_login(self.customer)
        add_url = reverse("addtocart", args=[1])
        self.assertEqual(self.client.get(add_url).status_code, 405)
        self.assertRedirects(self.client.post(add_url), reverse("cart"))

        item = CartModel.objects.get(host=self.customer)
        increment_url = reverse("increment", args=[item.pk])
        remove_url = reverse("remove", args=[item.pk])
        self.assertRedirects(self.client.post(increment_url), reverse("cart"))
        item.refresh_from_db()
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.totalprice, 2 * item.price)

        other = get_user_model().objects.create_user(username="other")
        self.client.force_login(other)
        self.assertEqual(self.client.post(increment_url).status_code, 404)
        self.assertEqual(self.client.post(remove_url).status_code, 404)
        self.assertTrue(CartModel.objects.filter(pk=item.pk).exists())
