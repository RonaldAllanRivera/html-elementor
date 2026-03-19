# Docker Setup Guide

## Prerequisites
- Docker
- Docker Compose

## Quick Start

### 1. Start all services
```bash
docker-compose up -d
```

This will start:
- **PostgreSQL** (port 5432) - Database
- **Redis** (port 6379) - Celery broker
- **Backend** (port 8000) - Django API
- **Celery** - Background worker
- **Frontend** (port 3000) - Next.js dashboard

### 2. Run migrations
```bash
docker-compose exec backend python manage.py migrate
```

### 3. Create superuser
```bash
docker-compose exec backend python manage.py createsuperuser
```

### 4. Create initial plans
```bash
docker-compose exec backend python manage.py shell
```

```python
from apps.subscriptions.models import Plan

Plan.objects.create(
    name="Free",
    slug="free",
    max_conversions_per_month=10,
    max_file_size_mb=2,
    max_team_members=1,
    price_monthly=0
)

Plan.objects.create(
    name="Pro",
    slug="pro",
    max_conversions_per_month=500,
    max_file_size_mb=10,
    max_team_members=5,
    price_monthly=29
)

Plan.objects.create(
    name="Enterprise",
    slug="enterprise",
    max_conversions_per_month=999999,
    max_file_size_mb=50,
    max_team_members=999,
    price_monthly=199
)
```

## Access Points

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api/
- **Django Admin**: http://localhost:8000/admin/
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

## Useful Commands

### View logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f celery
docker-compose logs -f frontend
```

### Restart services
```bash
docker-compose restart backend
docker-compose restart celery
```

### Stop all services
```bash
docker-compose down
```

### Stop and remove volumes (WARNING: deletes database)
```bash
docker-compose down -v
```

### Rebuild after code changes
```bash
docker-compose up -d --build
```

### Execute commands in containers
```bash
# Django shell
docker-compose exec backend python manage.py shell

# Database shell
docker-compose exec postgres psql -U postgres -d html_elementor

# Redis CLI
docker-compose exec redis redis-cli
```

## Development Workflow

### Backend changes
1. Edit code in `./backend/`
2. Changes are auto-reloaded (volume mounted)
3. For new dependencies: `docker-compose exec backend pip install <package>`
4. Update `requirements.txt` and rebuild: `docker-compose up -d --build backend`

### Frontend changes
1. Edit code in `./frontend/`
2. Next.js hot-reload will pick up changes automatically

### Database changes
1. Make model changes
2. Create migrations: `docker-compose exec backend python manage.py makemigrations`
3. Apply migrations: `docker-compose exec backend python manage.py migrate`

## Architecture Benefits

### ✅ Database Storage (No S3)
- HTML content stored in PostgreSQL `TextField`
- JSON output stored in PostgreSQL `TextField`
- No external file storage needed
- Atomic transactions
- Simpler backups (single database dump)

### ✅ Local Docker Deployment
- All services containerized
- No cloud dependencies
- Easy to replicate environment
- Single `docker-compose up` command

### ✅ Scalability
- Can add more Celery workers: `docker-compose up -d --scale celery=3`
- PostgreSQL handles millions of rows efficiently
- Redis provides fast job queuing

## Troubleshooting

### Backend won't start
```bash
docker-compose logs backend
# Check for migration errors or dependency issues
```

### Celery not processing jobs
```bash
docker-compose logs celery
# Ensure Redis is running
docker-compose ps redis
```

### Database connection errors
```bash
# Check if PostgreSQL is healthy
docker-compose ps postgres
# Restart if needed
docker-compose restart postgres
```

### Port already in use
```bash
# Check what's using the port
sudo lsof -i :8000
# Kill the process or change port in docker-compose.yml
```

## Production Considerations

For production deployment:
1. Set `DEBUG=False`
2. Use strong `SECRET_KEY`
3. Configure proper `ALLOWED_HOSTS`
4. Use environment-specific `.env` files
5. Enable HTTPS
6. Set up proper logging
7. Configure database backups
8. Use production-grade WSGI server settings
9. Add monitoring (Sentry, Prometheus)
10. Implement rate limiting

## Data Persistence

- **PostgreSQL data**: Stored in Docker volume `postgres_data`
- **Backup database**: `docker-compose exec postgres pg_dump -U postgres html_elementor > backup.sql`
- **Restore database**: `docker-compose exec -T postgres psql -U postgres html_elementor < backup.sql`
