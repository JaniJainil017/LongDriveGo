from django.contrib import admin
from django.urls import path
from core.views import health, home

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health", health, name="api-health"),
    path("", home, name="home"),
]
