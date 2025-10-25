from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import PostViewSet, register_user

router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='post')

urlpatterns = [
    # регистрация нового пользователя
    path('register/', register_user, name='register_user'),

    # JWT логин (получить токен)
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    # обновить токен (refresh -> access)
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # CRUD по постам
    path('', include(router.urls)),
]
