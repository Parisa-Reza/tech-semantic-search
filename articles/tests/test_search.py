from rest_framework import status
from rest_framework.test import APITestCase

class SemanticSearchTests(APITestCase):
    
    def test_search_without_query_returns_400(self):
        response = self.client.get("/api/articles/search/")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_search_returns_200(self):
        self.client.post(
        "/api/articles/",
        {
            "title": "Docker Volumes",
            "content": "Docker volumes store persistent data."
        },
        format="json"
        )

        response = self.client.get(
            "/api/articles/search/?q=persistent storage"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_search_respects_limit_parameter(self):
        for i in range(5):
            self.client.post(
                "/api/articles/",
                {
                    "title": f"Article {i}",
                    "content": f"Golang article number {i}"
                },
                format="json"
            )

        response = self.client.get(
            "/api/articles/search/?q=golang&limit=2"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)



    def test_invalid_limit_returns_400(self):
        response = self.client.get(
            "/api/articles/search/?q=golang&limit=abc"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


    def test_negative_limit_returns_400(self):
        response = self.client.get(
            "/api/articles/search/?q=golang&limit=-5"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


    def test_limit_greater_than_maximum_returns_400(self):
        response = self.client.get(
            "/api/articles/search/?q=golang&limit=100"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


    def test_search_returns_embedding(self):
        self.client.post(
            "/api/articles/",
            {
                "title": "Docker",
                "content": "Docker uses volumes."
            },
            format="json"
        )

        response = self.client.get(
            "/api/articles/search/?q=volumes"
        )

        self.assertIn("embedding", response.data[0])


    def test_search_returns_distance(self):
        self.client.post(
            "/api/articles/",
            {
                "title": "Docker",
                "content": "Docker uses volumes."
            },
            format="json"
        )

        response = self.client.get(
            "/api/articles/search/?q=volumes"
        )

        self.assertIn("distance", response.data[0])


    def test_create_article_generates_embedding(self):
        response = self.client.post(
            "/api/articles/",
            {
                "title": "Docker",
                "content": "Docker volumes store data."
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIsNotNone(response.data["embedding"])


    def test_semantic_search_returns_relevant_article(self):
        self.client.post(
            "/api/articles/",
            {
                "title": "Docker Volumes",
                "content": "Docker volumes store persistent data."
            },
            format="json"
        )

        self.client.post(
            "/api/articles/",
            {
                "title": "Go Goroutines",
                "content": "Goroutines allow concurrent execution."
            },
            format="json"
        )

        response = self.client.get(
            "/api/articles/search/?q=persistent storage"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["title"], "Docker Volumes")