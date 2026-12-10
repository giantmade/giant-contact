from django.contrib import admin
from django.urls import include, path

""""
Url patterns for testing
"""

urlpatterns = [
    path("contact/", include("contact.urls", namespace="contact")),
    path("admin/", admin.site.urls),
]
