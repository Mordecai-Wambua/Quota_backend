from rest_framework import serializers
from .models import Article


class ArticleSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.first_name")

    class Meta:
        model = Article
        fields = [
            "id", "title", "slug", "content",
            "created_at", "author", "category", "featured", "description"
        ]

class ArticleListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ["id", "slug", "title", "category", "description", "author", "featured", "created_at"]