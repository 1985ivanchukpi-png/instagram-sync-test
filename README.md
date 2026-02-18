# Instagram Sync Service (Test Assignment)

Сервис на Django + DRF для синхронизации контента из Instagram в локальную базу данных и управления комментариями.

## Стек технологий
- Python 3.10
- Django 4.2+
- Django Rest Framework
- PostgreSQL
- Docker & Docker Compose

## Как запустить

1. **Клонируйте репозиторий:**
   ```bash
   git clone <ссылка_на_ваш_репозиторий>
   cd ig_sync_project
cat <<'EOF' > ~/ig_sync_project/.gitignore
*.py[cod]
__pycache__/
.env
db.sqlite3
postgres_data/
.vscode/
.idea/
