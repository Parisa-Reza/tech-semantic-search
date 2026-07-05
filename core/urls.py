from django.contrib import admin
from django.urls import include, path

from articles.views import index

urlpatterns = [
    path("", index, name="home"),
    path("admin/", admin.site.urls),
    path("api/articles/", include("articles.urls")),
  
]
