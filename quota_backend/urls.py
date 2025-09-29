"""
URL configuration for quota_backend project.
"""

from django.contrib import admin
from django.urls import path, include

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),

    # Auth (DRF-Auth-Kit)
    path("api/auth/", include("auth_kit.urls")),
    path("api/auth/social/", include("auth_kit.social.urls")),

    # Articles
    path("api/articles/", include("articles.urls")),

    # API v1
    # path("api/v1/", include([
    #     # Auth (custom + social)
    #     path("auth/", include("auth_kit.urls")),
    #     path("auth/social/", include("auth_kit.social.urls")),
    #
    #     # Articles
    #     path("articles/", include("articles.urls")),
    # ])),

    # API docs
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]