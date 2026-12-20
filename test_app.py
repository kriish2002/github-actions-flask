import unittest

from app import app


class HomePageTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_returns_success(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Automatic CD Working!", response.data)

    def test_health_returns_json(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_unknown_route_returns_not_found(self):
        self.assertEqual(self.client.get("/missing").status_code, 404)


if __name__ == "__main__":
    unittest.main()
