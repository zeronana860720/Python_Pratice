# Game Manager API

A RESTful API for managing games and tracking playtime.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- pytest
- Docker
- uv

## Prerequisites

- Python 3.12
- uv
- Docker Desktop

## Installation

Navigate to the project directory from the repository root.

```bash
cd week3/04_sqlalchemy
```

Install dependencies.

```bash
uv sync
```

## Environment Variables

Create a local environment file.

```bash
cp .env.example .env
```

Update `.env` with your PostgreSQL credentials.

## Database Setup

Start Docker Desktop and create a PostgreSQL container.

```bash
docker run -d \
  --name game-postgres \
  -e POSTGRES_USER=momo \
  -e POSTGRES_PASSWORD=your_password \
  -e POSTGRES_DB=game_db \
  -p 127.0.0.1:5432:5432 \
  -v game_data:/var/lib/postgresql/data \
  postgres:17
```

If the container already exists, start it with:

```bash
docker start game-postgres
```

## Running the Application

Start the development server.

```bash
uv run fastapi dev main.py
```

Open the interactive API documentation.

http://127.0.0.1:8000/docs

## Running Tests

Run the automated tests.

```bash
uv run pytest -v
```

Tests use an isolated in-memory SQLite database and do not
modify the development PostgreSQL database.
