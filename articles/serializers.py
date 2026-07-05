from rest_framework import serializers

from .models import Article
from .services.embedding_service import generate_embedding


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = "__all__"
    # here we override the create method to generate the embedding before saving the article
    def create(self, validated_data):

        """
        Create a new Article instance with the generated embedding."""
        embedding = generate_embedding(validated_data["content"])

        article = Article.objects.create(**validated_data, embedding=embedding)

        return article