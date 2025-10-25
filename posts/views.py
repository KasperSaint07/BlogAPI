from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import Post
from .serializers import PostSerializer
from .permissions import IsOwnerOrReadOnly


class PostViewSet(viewsets.ModelViewSet):
    """
    /api/posts/        GET (list), POST (create)
    /api/posts/<id>/   GET (retrieve), PUT/PATCH (update), DELETE (destroy)
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        # автор поста = текущий пользователь
        serializer.save(author=self.request.user)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_user(request):
    
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({"error": "username and password are required"}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({"error": "username already taken"}, status=400)

    try:
        validate_password(password)
    except ValidationError as e:
        return Response({"error": e.messages}, status=400)

    user = User.objects.create_user(username=username, password=password)
    return Response({"status": "ok", "username": user.username}, status=201)
