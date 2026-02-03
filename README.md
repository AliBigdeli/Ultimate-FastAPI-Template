# 🚀 FastAPI Template Project

A production-ready **FastAPI starter template** with Docker support, database migrations via Alembic, authentication utilities, email support, and common backend features out of the box.

This template is designed to help you spin up a new FastAPI project **quickly**, following best practices and a scalable structure.



## ✨ Features

* ⚡ **FastAPI** with Uvicorn (hot reload enabled)
* 🐳 **Docker & Docker Compose** setup
* 🐘 **PostgreSQL** integration (SQLAlchemy)
* 🍃 **MongoDB client** support (optional)
* 🧬 **Alembic migrations**
* 🔐 **Cookie-based authentication**
* 🔁 **Reset password flow**
* 📧 **Email support** (SMTP via smtp4dev)
* 📄 **Pagination (Django-style)**
* 🌍 **Multi-lingual message control**
* 🧪 Ready for testing & extension



## 🧰 Prerequisites

Make sure you have the following installed:

* Docker
* Docker Compose



## ▶️ Getting Started

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-url>
cd <your-project-name>
```



### 2️⃣ Start the Application with Docker Compose

This will start:

* PostgreSQL
* smtp4dev (email testing)
* FastAPI backend

```bash
docker compose up --build
```

Once started, the backend will be available at:

```
http://localhost:8000
```



### 3️⃣ Run Database Migrations (Alembic)

After the containers are up, run Alembic migrations inside the backend container:

```bash
docker compose exec backend alembic upgrade heads
```

This will apply all database migrations to PostgreSQL.



## 📘 API Documentation (Swagger)

FastAPI automatically generates API docs.

* **Swagger UI:**
  👉 [http://localhost:8000/swagger](http://localhost:8000/swagger)

* **OpenAPI JSON:**
  👉 [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json)



## 🗄️ Services Overview

### PostgreSQL

* Host: `postgresdb`
* Port: `5432`
* Database: `postgres`
* Username: `postgres`
* Password: `postgres`

Connection string (already configured):

```text
postgresql://postgres:postgres@postgresdb:5432/postgres
```



### SMTP (Email Testing)

This project uses **smtp4dev** for local email testing.

* Web UI: 👉 [http://localhost:5000](http://localhost:5000)
* SMTP Port: `25`
* IMAP Port: `143`

All outgoing emails from the app will appear here.



### MongoDB (Optional)

MongoDB support is included but **commented out by default** in `docker-compose.yml`.

To enable it:

1. Uncomment the `mongodb` service
2. Update your environment/config if needed
3. Restart Docker Compose



## 🔐 Authentication

* Cookie-based authentication
* Secure session handling
* Password reset via email
* Extendable for OAuth / JWT if needed



## 📄 Pagination

* Django-style pagination helpers
* Clean and consistent API responses
* Easy integration with list endpoints



## 🌍 Multi-Lingual Messages

* Centralized message control
* Language-based responses
* Easy to extend with new locales

## 🌍 Custom Exception Handlers

* General exception handler
* Pydantic serializer exception handler


## 🛠️ Development Notes

* Hot reload enabled via `--reload`
* Source code mounted as a volume for live updates
* Graceful shutdown disabled for faster dev cycles



## 📌 Useful Commands

```bash
# Stop all services
docker compose down

# Rebuild containers
docker compose up --build

# Run migrations
docker compose exec backend alembic upgrade heads
```



## 🧩 Extending the Template

This template is meant to be **customized**:

* Add new modules under `core/`
* Extend auth logic
* Plug in external services
* Add background tasks (Celery, RQ, etc.)

## 🌍 i18n / Translations

```bash
# 1️⃣ Extract messages from code (scan for _() calls)
pybabel extract -F babel.cfg -o messages.pot .

# 2️⃣ Initialize new languages (create .po files)
pybabel init -i messages.pot -d locales -l fa   # Persian
pybabel init -i messages.pot -d locales -l es   # Spanish
pybabel init -i messages.pot -d locales -l en   # English (optional fallback)

# 3️⃣ Edit translations
# Open each locales/<lang>/LC_MESSAGES/messages.po and provide translations

# 4️⃣ Compile translations for runtime usage
pybabel compile -d locales

# 5️⃣ Update translations after adding new messages
pybabel update -i messages.pot -d locales

# 6️⃣ Use translations in Python
# import gettext
# fa = gettext.translation('messages', localedir='locales', languages=['fa'])
# _ = fa.gettext
# print(_("registered_successfully"))
```


## 📝 License

MIT License.
Feel free to use, modify, and distribute.

