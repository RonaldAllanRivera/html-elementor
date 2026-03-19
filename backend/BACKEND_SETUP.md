# Backend Setup Guide

## Prerequisites
- Python 3.11+
- Redis (for Celery)
- PostgreSQL (optional, SQLite used by default)

## Installation

1. **Create virtual environment and install dependencies:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your settings
```

3. **Run migrations:**
```bash
./venv/bin/python manage.py migrate
```

4. **Create superuser:**
```bash
./venv/bin/python manage.py createsuperuser
```

5. **Create initial data (Plans):**
```bash
./venv/bin/python manage.py shell
```
```python
from apps.subscriptions.models import Plan
from apps.organizations.models import Organization
from datetime import datetime, timedelta

# Create plans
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
    stripe_price_id="price_xxx",  # Add Stripe price ID
    max_conversions_per_month=500,
    max_file_size_mb=10,
    max_team_members=5,
    price_monthly=29
)

Plan.objects.create(
    name="Enterprise",
    slug="enterprise",
    stripe_price_id="price_yyy",  # Add Stripe price ID
    max_conversions_per_month=999999,
    max_file_size_mb=50,
    max_team_members=999,
    price_monthly=199
)
```

## Running the Server

### Development Server
```bash
./venv/bin/python manage.py runserver
```

### Celery Worker (in separate terminal)
```bash
cd backend
source venv/bin/activate
celery -A config worker -l info
```

### Redis (if not running)
```bash
redis-server
```

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login (get JWT tokens)
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/me/` - Get current user

### Conversions
- `POST /api/conversions/` - Upload HTML file
- `GET /api/conversions/` - List all jobs
- `GET /api/conversions/{id}/` - Get job details
- `GET /api/conversions/{id}/status/` - Get job status
- `GET /api/conversions/{id}/download/` - Download JSON

## Admin Panel

Access at: http://localhost:8000/admin/

Features:
- User management (roles, organizations)
- Subscription management
- Plan configuration
- Conversion job monitoring
- Retry failed conversions
- Usage tracking

## Testing

```bash
pytest
```

## Production Deployment

See main README.md for Docker deployment instructions.
