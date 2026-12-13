from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ContactMessageViewSet, SkillViewSet, ProjectViewSet, api_health, seed_data

router = DefaultRouter()
router.register(r'contact', ContactMessageViewSet, basename='contact')
router.register(r'skills', SkillViewSet, basename='skills')
router.register(r'projects', ProjectViewSet, basename='projects')

urlpatterns = [
    path('health/', api_health, name='api-health'),
    path('seed/', seed_data, name='api-seed'),
    path('', include(router.urls)),
]
