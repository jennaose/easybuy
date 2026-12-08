from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ListingViewSet
from django.urls import path
from .import views

urlpatterns=[
    path('listings/', views.ListingListView.as_view(), name='Listing-List'),
]

router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='category')
router.register('listings', ListingViewSet, basename='listing')

urlpatterns = router.urls