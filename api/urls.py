from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import sync_instagram, PostViewSet, create_comment

router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='post')

urlpatterns = [
    path('sync/', sync_instagram),
    path('posts/<int:pk>/comment/', create_comment),
    path('', include(router.urls)),
]
