# URL Shortener

A simple URL shortener service built with Python, FastAPI, and SQLite. This project allows you to create short URLs that redirect to the original long URLs.

## Features

- **Shorten URLs**: Convert long URLs into short, shareable links
- **Custom Codes**: Optionally specify your own short code (3-10 characters, alphanumeric + underscore/hyphen)
- **Redirect**: Automatic redirection from short URLs to original URLs
- **Click Tracking**: Track how many times each short URL has been clicked
- **Web UI**: Simple web interface for creating and managing short URLs
- **REST API**: Full API for programmatic access

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database (no separate server needed)
- **Jinja2** - Template engine for the web UI
- **Uvicorn** - ASGI server

## Project Structure

```
url_shortener/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application entry point
│   ├── database.py       # Database configuration
│   ├── models.py         # SQLAlchemy models
│   ├── schemas.py        # Pydantic schemas for validation
│   ├── services.py       # Business logic
│   ├── routes.py         # API routes
│   ├── templates/
│   │   └── index.html    # Web UI template
│   └── static/           # Static files (CSS, JS)
├── main.py               # Development server entry point
├── requirements.txt      # Python dependencies
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/shorten` | Create a short URL |
| GET | `/{short_code}` | Redirect to original URL |
| GET | `/api/stats/{short_code}` | Get statistics for a short URL |
| GET | `/api/urls` | List all URLs (paginated) |
| GET | `/` | Web UI |
| GET | `/health` | Health check |

### Create Short URL

```bash
curl -X POST http://localhost:8000/api/shorten \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://example.com/very/long/url"}'
```

Response:
```json
{
  "id": 1,
  "original_url": "https://example.com/very/long/url",
  "short_code": "aB3x9K",
  "short_url": "http://localhost:8000/aB3x9K",
  "clicks": 0,
  "created_at": "2026-01-15T10:30:00Z"
}
```

### With Custom Code

```bash
curl -X POST http://localhost:8000/api/shorten \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://example.com", "custom_code": "my-link"}'
```

### Redirect

```bash
curl -L http://localhost:8000/aB3x9K
```

### Get Stats

```bash
curl http://localhost:8000/api/stats/aB3x9K
```

### List All URLs

```bash
curl http://localhost:8000/api/urls
```

## Setup & Installation

### Prerequisites

- Python 3.10+

### Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Application

### Development Mode (with auto-reload)

```bash
python main.py
```

The server will start at `http://localhost:8000`

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Usage

### Web UI

Open `http://localhost:8000` in your browser to use the web interface:
1. Enter a long URL
2. Optionally provide a custom short code
3. Click "Shorten URL"
4. Copy the generated short URL

### API

Use the API endpoints directly with curl, Postman, or any HTTP client.

## Database

The application uses SQLite by default. The database file (`url_shortener.db`) is created automatically in the project root when you first run the application.

To reset the database, simply delete the `url_shortener.db` file and restart the application.

## Development

### Project Structure

The code is organized following FastAPI best practices:
- `models.py` - Database models
- `schemas.py` - Request/response validation
- `services.py` - Business logic (separate from HTTP handling)
- `routes.py` - API endpoint definitions
- `database.py` - Database connection and session management

### Adding New Features

1. Add database model in `models.py`
2. Add Pydantic schemas in `schemas.py`
3. Add business logic in `services.py`
4. Add API routes in `routes.py`
5. Update templates if needed

## License

MIT License - feel free to use this project for learning or as a starting point for your own projects.