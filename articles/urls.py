
from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import ArticleViewSet

app_name = "articles"

router = DefaultRouter()
router.register("", ArticleViewSet, basename="article")

urlpatterns = [
    path("", include(router.urls)),
]
