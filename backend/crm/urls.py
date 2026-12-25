from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView
from .views import PropertyViewSet, LeadViewSet, register_user, current_user,ai_match_properties,ai_generate_description

router = DefaultRouter()
router.register(r'properties', PropertyViewSet)
router.register(r'leads', LeadViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', register_user),
    path('login/', TokenObtainPairView.as_view()),
    path('me/', current_user),
    path('ai/match/', ai_match_properties),
    path('ai/describe/', ai_generate_description),
]