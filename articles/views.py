from rest_framework import generics

from .models import Article
from .serializers import ArticleSerializer


class ArticleListCreateView(generics.ListCreateAPIView): 
    # view to list all articles and create a new article
    queryset = Article.objects.all().order_by("-created_at")
    serializer_class = ArticleSerializer


class ArticleDetailView(generics.RetrieveUpdateDestroyAPIView):
    # view to retrieve, update, or delete a specific article
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
