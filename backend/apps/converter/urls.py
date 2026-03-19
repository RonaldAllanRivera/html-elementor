from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ConversionJobViewSet
from .views_simple import convert_html, convert_and_download, health_check

router = DefaultRouter()
router.register(r'conversions', ConversionJobViewSet, basename='conversion')

urlpatterns = [
    # Simple conversion endpoints (no auth required)
    path('convert/', convert_html, name='convert'),
    path('convert/download/', convert_and_download, name='convert_download'),
    path('health/', health_check, name='health'),
    
    # Full conversion job endpoints (auth required)
    path('', include(router.urls)),
]
