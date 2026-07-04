from rest_framework import status
from rest_framework.test import APITestCase

from .models import Article


class ArticleAPITestCase(APITestCase):

    def test_create_article(self):
        data = {
            "title": "Docker Networking",
            "content": "Docker networks allow containers to communicate."
        }

        response = self.client.post("/api/articles/", data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Article.objects.count(), 1)

    def test_get_articles(self):
        Article.objects.create(
            title="REST APIs",
            content="REST uses HTTP methods."
        )

        response = self.client.get("/api/articles/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
    
    def test_update_article(self):
        article = Article.objects.create(
        title="Old Title",
        content="Old Content"
        )

        response = self.client.put(
        f"/api/articles/{article.id}/",
        {
            "title": "New Title",
            "content": "New Content"
        },
        format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)


    def test_delete_article(self):
        article = Article.objects.create(
        title="Delete Me",
        content="Temporary"
        )

        response = self.client.delete(
        f"/api/articles/{article.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)