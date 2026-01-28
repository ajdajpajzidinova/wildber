from django.urls import path, include
from rest_framework import routers
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    UserProfileViewSet, CategoryListAPIView, CategoryDetailAPIView,
    SubCategoryListAPIView, SubCategoryDetailAPIView,
    ProductListAPIView, ProductDetailAPIView,
    ProductImageViewSet, ReviewViewSet,
    RegisterView, LoginView, LogoutView
)

router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'image', ProductImageViewSet)
router.register(r'review', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),

    # Category
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),

    # SubCategory (исправлено!)
    path('sub_category/', SubCategoryListAPIView.as_view(), name='sub_category_list'),
    path('sub_category/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='sub_category_detail'),

    # Product
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),

    # Auth
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
