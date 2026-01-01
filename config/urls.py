from django.contrib import admin
from django.urls import include, path

from articles.views import health

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health", health),
    path("", include("articles.urls")),
]
