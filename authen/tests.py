import re

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase
from django.urls import reverse

# Create your tests here.


class PasswordRecoveryTests(TestCase):
	def setUp(self):
		self.user = get_user_model().objects.create_user(
			username="customer",
			email="customer@example.com",
			password="Old-shop-password-123!",
		)

	def test_invalid_token_does_not_change_password(self):
		invalid_url = reverse(
			"password_reset_confirm",
			kwargs={"uidb64": "MA", "token": "invalid-token"},
		)
		response = self.client.get(invalid_url)
		self.assertContains(response, "Reset link unavailable")

		self.user.refresh_from_db()
		self.assertTrue(self.user.check_password("Old-shop-password-123!"))

	def test_reset_request_does_not_disclose_unknown_email(self):
		done_url = reverse("password_reset_done")

		response = self.client.post(
			reverse("password_reset"), {"email": self.user.email}
		)
		self.assertRedirects(response, done_url)
		self.assertEqual(len(mail.outbox), 1)

		response = self.client.post(
			reverse("password_reset"), {"email": "unknown@example.com"}
		)
		self.assertRedirects(response, done_url)
		self.assertEqual(len(mail.outbox), 1)

	def test_valid_email_token_changes_password(self):
		self.client.post(reverse("password_reset"), {"email": self.user.email})
		email_body = mail.outbox[0].body
		match = re.search(r"/reset/([^/]+)/([^/\s]+)/", email_body)
		self.assertIsNotNone(match)

		uidb64, token = match.groups()
		confirm_url = reverse(
			"password_reset_confirm",
			kwargs={"uidb64": uidb64, "token": token},
		)
		response = self.client.get(confirm_url)
		self.assertEqual(response.status_code, 302)
		set_password_url = response["Location"]

		self.assertEqual(self.client.get(set_password_url).status_code, 200)
		response = self.client.post(
			set_password_url,
			{
				"new_password1": "Crimson-Orbit-91!Flute",
				"new_password2": "Crimson-Orbit-91!Flute",
			},
		)
		self.assertRedirects(response, reverse("password_reset_complete"))

		self.user.refresh_from_db()
		self.assertTrue(self.user.check_password("Crimson-Orbit-91!Flute"))
