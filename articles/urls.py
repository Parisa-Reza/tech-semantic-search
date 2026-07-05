from django.urls import path

from .views import (
    ArticleListCreateView,
    ArticleDetailView,
    ArticleSearchView,
)

urlpatterns = [
    path("", ArticleListCreateView.as_view(), name="article-list"),
    path("<int:pk>/", ArticleDetailView.as_view(), name="article-detail"),
    path("search/", ArticleSearchView.as_view(), name="article-search"),
]
