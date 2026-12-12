from rest_framework import serializers
from .models import Post


class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.email")

    class Meta:
        model = Post
        fields = ["id", "author", "title", "text", "date_of_creation"]
        read_only_fields = ["id", "author", "date_of_creation"]