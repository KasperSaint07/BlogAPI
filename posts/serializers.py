from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Post
        fields = ['id', 'title', 'body', 'created_at', 'author', 'author_username']
        read_only_fields = ['id', 'created_at', 'author']
