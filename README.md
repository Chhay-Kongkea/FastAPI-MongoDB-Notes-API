# MongoDB Notes API

A REST API built with **FastAPI**, **MongoDB**, and **Beanie** for creating, searching, and analyzing notes.

## Technologies

- Python 3.13
- FastAPI
- MongoDB
- Beanie ODM
- Pydantic
- Docker Compose

## Features

- Create notes with request validation
- Full-text search across note titles and content
- Note statistics using MongoDB aggregation
- Automatic API documentation with Swagger UI

## API Endpoints

| Method | Endpoint                 | Description         |
| ------ | ------------------------ | ------------------- |
| POST   | `/notes`                 | Create a note       |
| GET    | `/notes/search?q=Python` | Search notes        |
| GET    | `/notes/stats`           | Get note statistics |

## Run Locally

### 1. Create and activate a virtual environment

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Start MongoDB

```powershell
docker compose up -d
```

### 4. Start the API

```powershell
python -m uvicorn app.main:app --reload
```

### 5. Open Swagger UI

http://127.0.0.1:8000/docs

## Database

- Database: `notes_db`
- Collection: `notes`
- Text index: `notes_text_index` on `title` and `content`

## Project Structure

```text
app/
├── core/
├── models/
├── routers/
├── schemas/
├── services/
└── main.py

docker-compose.yml
requirements.txt
README.md
.env
.gitignore
```
