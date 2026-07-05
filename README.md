# Tech Semantic Search

A simple Django app for searching tech articles by meaning, not just exact words. It stores article embeddings in PostgreSQL with pgvector and returns the most relevant articles for a search query.

## Video Demo

[Demo video](<https://www.dropbox.com/scl/fi/n9698fksmsvae5uu585v9/vector-search.mp4?rlkey=xa2307qc9979fbvzriyty5286&st=7zz18kc3&dl=0>)


## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- pgvector
- Sentence Transformers
- Model: `all-MiniLM-L6-v2`
- Embedding dimension: `384`
- Docker

## Features

- Add tech articles through the API
- Generate embeddings automatically for article content
- Search articles using semantic search
- Limit search results
- Simple web UI with search and clear refresh button
- Docker setup for app and database


## Architecture Flow

```text
User types a search query in the UI
        |
        v
JavaScript calls /api/articles/search/?q=query
        |
        v
Django receives the query
        |
        v
Sentence Transformer converts query to embedding
        |
        v
pgvector compares query embedding with article embeddings
        |
        v
Most similar articles are returned
        |
        v
Results are shown in the browser
```

## Project Setup

1. Clone the project:

```bash
git clone https://github.com/Parisa-Reza/tech-semantic-search
cd tech-semantic-search
```

2. Create a `.env` file:

```bash
cp .env.example .env
```

3. Update `.env` with your database name, user, password, and secret key.

4. Run with Docker:

```bash
docker compose up --build
```

5. Open the app:

```text
http://127.0.0.1:8000/
```



The first embedding search may take a little time because the model can download on first use.
