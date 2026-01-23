from django.urls import path, include
from .views import (UserLListAPIView,UserDetailAPIView,ReviewViewSet,CityListAPIView,CityDetailAPIView,DistrictViewSet,PropertyListAPIView,PropertyDetailAPIView,RegionViewSet)
from rest_framework import routers
router = routers.DefaultRouter()

router.register(r'reviews', ReviewViewSet)
router.register(r'district', DistrictViewSet)
router.register(r'region', RegionViewSet)




urlpatterns = [
    path('', include(router.urls)),
    path('cities/', CityListAPIView.as_view(),name='cities'),
    path('cities/<int:pk>/', CityDetailAPIView.as_view(),name='cities_detail'),
    path('property/', PropertyListAPIView.as_view(),name='property_list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(),name='property_detail'),
    path('user/', UserLListAPIView.as_view(),name='user_list'),
    path('user/<int:pk>/', UserDetailAPIView.as_view(),name='user_detail'),
]