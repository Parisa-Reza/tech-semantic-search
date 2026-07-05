from rest_framework import generics
from .services.search_service import semantic_search

from .models import Article
from .serializers import ArticleSerializer
from rest_framework.exceptions import ValidationError
from django.shortcuts import render

from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import AllowAny


class CsrfExemptSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return  # disables CSRF check


class ArticleListCreateView(generics.ListCreateAPIView): 
    # view to list all articles and create a new article
    queryset = Article.objects.all().order_by("-created_at")
    serializer_class = ArticleSerializer

    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [AllowAny]


class ArticleDetailView(generics.RetrieveUpdateDestroyAPIView):
    # view to retrieve, update, or delete a specific article
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer

class ArticleSearchView(generics.ListAPIView):
    serializer_class = ArticleSerializer

    def get_queryset(self):
        query = self.request.query_params.get("q", "").strip()

        if not query:
            raise ValidationError(
                {"q": "Query parameter is required."}
            )

        limit = self.request.query_params.get("limit", "3")

        try:
            limit = int(limit)
        except ValueError:
            raise ValidationError(
                {"limit": "Limit must be an integer."}
            )

        if limit < 1:
            raise ValidationError(
                {"limit": "Limit must be at least 1."}
            )

        if limit > 20:
            raise ValidationError(
                {"limit": "Limit cannot exceed 20."}
            )

        return semantic_search(query, limit)




def index(request):
    return render(request, "articles/index.html")
