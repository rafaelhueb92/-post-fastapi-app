# 🚀 Post FastAPI App

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136.3-009688?logo=fastapi&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-0.48.0-111111)
![Pytest](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

A simple FastAPI API for creating posts and comments. ✨

## 📦 Features

- Create posts
- List posts
- Create comments for a post
- List comments for a post
- Async tests with pytest

## 🧰 Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pytest

## ⚙️ Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ▶️ Run the app

```bash
uvicorn main:app --reload
```

Open:

- API: http://127.0.0.1:8000
- Docs (Swagger): http://127.0.0.1:8000/docs

## 🧪 Run tests

```bash
pip install -r tests/requirements-test.txt
pytest
```

## 📚 API Endpoints

- `GET /posts/` — list posts
- `POST /posts/` — create a post
- `POST /posts/{post_id}/comment` — create a comment
- `GET /posts/{post_id}/comment` — list comments for a post
