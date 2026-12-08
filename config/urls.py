from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("hesap/", include("accounts.urls")),
    path("api/", include("core.api_urls")),
    path("", include("core.urls")),
]
