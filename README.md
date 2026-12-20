# TeamBoard – AI-Powered Knowledge Base API

TeamBoard is a B2B REST API built using Django and Django REST Framework. It provides an AI-powered Knowledge Base where registered companies can search technical questions and answers, track API usage, and access usage statistics.

## Features

- Company registration with automatic API key generation.
- JWT-based authentication using SimpleJWT.
- Knowledge Base search across questions and answers.
- Automatic query logging for usage tracking.
- Role-based access control for administrators.
- PostgreSQL database integration.
- Docker-based PostgreSQL setup.

## Tech Stack

- **Backend:** Python, Django, Django REST Framework
- **Authentication:** JWT, SimpleJWT
- **Database:** PostgreSQL
- **Database containerization:** Docker Compose
- **API Testing:** Postman

## Project Structure

```text
TeamBoard/
├── api/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   ├── signals.py
│   ├── apps.py
│   └── urls.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── .env
├── .gitignore
├── docker-compose.yml
├── manage.py
├── requirements.txt
├── README.md
└── TeamBoard API.postman_collection.json
```

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd TeamBoard
```

### 2. Create and activate a virtual environment

For Windows PowerShell:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Add the following variables:

```env
DB_NAME=teamboard_db
DB_USER=teamboard_user
DB_PASSWORD=your_secure_password
DB_HOST=localhost
DB_PORT=5432
```

Replace the password with your own local database password.

### 5. Start PostgreSQL using Docker

Make sure Docker Desktop is running.

```bash
docker compose up -d
```

Check the container:

```bash
docker compose ps
```

### 6. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Seed the Knowledge Base

The Knowledge Base requires at least 10 entries.

Open the Django shell:

```bash
python manage.py shell
```

Create at least 10 Knowledge Base entries.

First, import the model:

```python
from api.models import KBEntry
```

Add sample entries:

```python
entries = [
    ("What is Django?", "Django is a Python web framework.", "framework"),
    ("What is REST API?", "REST API enables communication between applications using HTTP.", "api"),
    ("What is PostgreSQL?", "PostgreSQL is an open-source relational database.", "database"),
    ("What is Docker?", "Docker is a platform for containerizing applications.", "cloud"),
    ("What is Django REST Framework?", "DRF is a toolkit for building APIs with Django.", "framework"),
    ("What is an API endpoint?", "An API endpoint is a URL where an API receives requests.", "api"),
    ("What is a database?", "A database stores and organizes information.", "database"),
    ("What is cloud computing?", "Cloud computing provides computing services over the internet.", "cloud"),
    ("What is Python?", "Python is a high-level programming language.", "general"),
    ("What is JWT?", "JWT is a token-based authentication mechanism.", "api"),
]

for question, answer, category in entries:
    KBEntry.objects.get_or_create(
        question=question,
        defaults={"answer": answer, "category": category}
    )

print("Knowledge Base entries created!")
print("Total entries:", KBEntry.objects.count())
```

Exit the shell:

```python
exit()
```

Exit the shell:

```python
exit()
```

### 8. Run the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/api/auth/register/` | Register a company | Public |
| POST | `/api/auth/login/` | Authenticate a company | Public |
| POST | `/api/kb/query/` | Search the Knowledge Base | Authenticated |
| GET | `/api/admin/usage-summary/` | View platform usage statistics | Admin only |

### 1. Company Registration

**POST** `/api/auth/register/`

Request:

```json
{
    "username": "acmecorp",
    "password": "securepass123",
    "company_name": "Acme Corp",
    "email": "dev@acmecorp.com"
}
```

On successful registration, the API creates a Django user, automatically generates a Company profile and API key through a signal, and returns a JWT access token.

### 2. Company Login

**POST** `/api/auth/login/`

Request:

```json
{
    "username": "acmecorp",
    "password": "securepass123"
}
```

Returns a JWT access token, company name, and API key.

### 3. Knowledge Base Query

**POST** `/api/kb/query/`

Requires JWT authentication.

Request:

```json
{
    "search": "Django"
}
```

Searches both the question and answer fields using case-insensitive matching and records each query in the database.

### 4. Admin Usage Summary

**GET** `/api/admin/usage-summary/`

Requires an authenticated user with the `admin` company role.

Returns:
- Total number of queries.
- Number of distinct companies that have queried the Knowledge Base.
- Top five most-searched terms.

## Authentication

TeamBoard uses JSON Web Tokens (JWT) for authentication.

For protected endpoints:

1. Log in to obtain an access token.
2. Open the Authorization tab in Postman.
3. Select Bearer Token.
4. Paste the access token.

## Database Models

- **Company:** Stores company details, API key, user relationship, and role.
- **KBEntry:** Stores technical questions, answers, and categories.
- **QueryLog:** Records company searches and the number of matching results.

## Postman Collection

The exported Postman collection is included in this repository:

`TeamBoard API.postman_collection.json`

Import this file into Postman to test the API endpoints and their validation scenarios.

## Security Notes

- Database credentials are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- JWT authentication protects private endpoints.
- Admin access is controlled through company roles.
- API keys are generated automatically during registration.

## Author

Developed as a Django REST Framework backend project.
