from django.shortcuts import render
from .filters import ListingFilter
from django_filters.rest_framework import DjangoFilterBackend
# Create your views here.
from rest_framework import viewsets, permissions, generics, filters
from .models import Category, Listing, ListingImage
from .serializers import CategorySerializer, ListingSerializer, ListingImageSerializer

class IsSellerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.seller == request.user


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset= Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsSellerOrReadOnly]

class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.all()
    serializer_class= ListingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsSellerOrReadOnly]
    filterset_class = ListingFilter
    search_fields = ['title', 'description']
    ordering_fields = ['price', 'created_at']

    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)
