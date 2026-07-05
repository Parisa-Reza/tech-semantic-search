from pgvector.django import CosineDistance

from articles.models import Article
from articles.services.embedding_service import generate_embedding


def semantic_search(query: str,  limit: int = 2):
    """
    Perform a semantic search for articles based on the given query.
    This function generates an embedding for the query and retrieves articles
    from the database, ordering them by their cosine distance to the query embedding.
    """
    query_embedding = generate_embedding(query)

    articles = (
        Article.objects
        .annotate(
            distance=CosineDistance(
                "embedding",
                query_embedding
            )
        )
        .order_by("distance")[:limit]
    )

    return articles