from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from drf_spectacular.utils import extend_schema
from .models import Article
from .serializers import ArticleSerializer, ArticleListSerializer
from .permissions import IsAuthorOrReadOnly


from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.pagination import PageNumberPagination

class ArticlePagination(PageNumberPagination):
    page_size = 10  # or any default
    page_size_query_param = "page_size"
    max_page_size = 100

@extend_schema(tags=["Articles"])
class ArticleViewSet(ModelViewSet):
    serializer_class = ArticleSerializer
    pagination_class = ArticlePagination
    lookup_field = "slug"
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    # add filters, search and ordering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["category", "featured", "author"]  # exact matches
    search_fields = ["title", "description", "content"]    # case-insensitive search
    ordering_fields = ["created_at", "updated_at", "title"]
    ordering = ["-created_at"]  # default order

    def get_queryset(self):
        queryset = Article.objects.all()
        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(category=category)
        return queryset

    def get_serializer_class(self):
        if self.action == "list":
            return ArticleListSerializer
        return ArticleSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)



# @extend_schema(tags=["Articles"])
# class ArticleViewSet(ModelViewSet):
#     serializer_class = ArticleSerializer
#     lookup_field = "slug"
#     permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
#
#     def get_queryset(self):
#         queryset = Article.objects.all()  # fresh query every time
#         category = self.request.query_params.get("category")
#         if category:
#             queryset = queryset.filter(category=category)
#         return queryset
#
#     def get_serializer_class(self):
#         if self.action == 'list':
#             return ArticleListSerializer
#         return ArticleSerializer
#
#     def perform_create(self, serializer):
#         serializer.save(author=self.request.user)
