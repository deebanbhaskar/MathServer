from django.test import TestCase
from django.urls import reverse


class SurfaceAreaViewTests(TestCase):
    def test_root_page_calculates_cylinder_surface_area(self):
        response = self.client.post(
            reverse("areaofsurfaceroot"),
            {"radius": "2", "height": "5"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'value="87.92"')

    def test_invalid_dimensions_show_error_without_crashing(self):
        response = self.client.post(
            reverse("areaofsurface"),
            {"radius": "not-a-number", "height": "5"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter valid, non-negative numbers")

    def test_negative_dimensions_show_error(self):
        response = self.client.post(
            reverse("areaofsurface"),
            {"radius": "-2", "height": "5"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter valid, non-negative numbers")

    def test_non_finite_dimensions_show_error(self):
        response = self.client.post(
            reverse("areaofsurface"),
            {"radius": "Infinity", "height": "5"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter valid, non-negative numbers")
