# HTML-to-Elementor SaaS Platform - Development Plan

## Project Overview
A SaaS platform that converts HTML files into Elementor JSON templates using a proven Python-based conversion method. Built with Django (backend) and Next.js (frontend), featuring multi-tenancy, subscription management, and role-based access control.

---

## Core Technology Stack

### Backend
- **Django 5.x** - REST API, business logic, admin
- **Django REST Framework (DRF)** - API endpoints
- **Celery + Redis** - Async job processing
- **PostgreSQL** - Primary database
- **BeautifulSoup4** - HTML parsing
- **Python 3.11+** - Runtime

### Frontend
- **Next.js 14+** (App Router) - React framework
- **NextAuth.js** - Authentication
- **TailwindCSS** - Styling
- **shadcn/ui** - UI components
- **TanStack Query** - Data fetching/caching
- **Lucide React** - Icons

### Infrastructure
- **AWS S3** - File storage (HTML uploads, JSON outputs)
- **Stripe** - Payment processing
- **Sentry** - Error tracking
- **Docker** - Containerization
- **GitHub Actions** - CI/CD

---

## Current Conversion Method (Proven Pattern)

Based on successful conversions of `GaitBeaconSinglePage.json` and related templates:

### 1. HTML Parsing Strategy
```python
# Core parsing approach
from bs4 import BeautifulSoup
import json
import re

def parse_html_to_elementor(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Extract sections, headings, text, buttons, tables
    # Map to Elementor widget structure
    # Preserve inline styles and responsive CSS
    
    return elementor_json
```

### 2. Widget Mapping Registry
```python
WIDGET_MAP = {
    'hero': {
        'type': 'html',  # Full inline control
        'extract': ['h1', 'p', 'a.btn'],
        'preserve_css': True,
        'responsive': True
    },
    'heading': {
        'type': 'heading',
        'tags': ['h1', 'h2', 'h3', 'h4', 'h5', 'h6'],
        'settings': ['title', 'header_size', 'title_color', 'typography']
    },
    'text': {
        'type': 'text-editor',
        'tags': ['p', 'ul', 'ol'],
        'settings': ['editor', 'text_color', 'typography']
    },
    'button': {
        'type': 'button',
        'selector': 'a.btn, a.cta-btn, a.cta-button',
        'settings': ['text', 'link.url', 'button_type', 'typography']
    },
    'card-grid': {
        'type': 'section',  # Section > columns
        'selector': '.grid, .card-grid',
        'responsive_columns': True,
        'settings': ['column_gap', '_column_size', '_column_size_tablet', '_column_size_mobile']
    },
    'table': {
        'type': 'html',  # Responsive table with data-label
        'selector': 'table',
        'mobile_stack': True
    }
}
```

### 3. Elementor JSON Structure
```python
def build_elementor_json(widgets):
    return {
        "content": [
            {
                "id": generate_id(),
                "elType": "section",
                "settings": {
                    "padding": {"unit": "px", "top": "60", "right": "20", "bottom": "60", "left": "20"},
                    "padding_tablet": {...},
                    "padding_mobile": {...},
                    "background_background": "classic",
                    "background_color": "#FFFFFF"
                },
                "elements": [
                    {
                        "id": generate_id(),
                        "elType": "column",
                        "settings": {
                            "_column_size": 100,
                            "_column_size_tablet": 100,
                            "_column_size_mobile": 100
                        },
                        "elements": [
                            # Widgets here
                        ]
                    }
                ]
            }
        ],
        "version": "0.4",
        "title": "Converted Template",
        "type": "page"
    }
```

### 4. Key Patterns from Successful Conversions

#### Hero Section (HTML Widget)
- Use single HTML widget with inline `<style>` block
- Include responsive media queries
- Preserve exact colors, spacing, typography
- Button groups with flex + gap for spacing

#### Card Grids
- Section → Inner Section → Columns (33.33% each)
- Responsive: `_column_size`, `_column_size_tablet: 50`, `_column_size_mobile: 100`
- Card styling: white background, border-top (red/accent), box-shadow, border-radius
- Column gap for spacing (not margins)

#### Responsive Tables
- HTML widget with `<table>` + CSS
- Desktop: standard table
- Mobile: stacked card layout using `data-label` attributes
- Hide `<thead>` on mobile, display cells as blocks

#### Text-Only Updates
- Walk JSON tree recursively
- Update only `settings.title`, `settings.editor`, `settings.text`, `settings.link.url`
- Never modify layout/styling properties

---

## System Architecture

### Django Backend Structure

```
backend/
├── manage.py
├── requirements.txt
├── pyproject.toml (Poetry)
├── .env.example
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   └── urls.py
├── apps/
│   ├── users/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── admin.py
│   ├── organizations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── admin.py
│   ├── subscriptions/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── admin.py
│   │   └── stripe_webhooks.py
│   ├── converter/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── tasks.py
│   │   ├── admin.py
│   │   ├── parser/
│   │   │   ├── __init__.py
│   │   │   ├── html_parser.py
│   │   │   ├── widget_registry.py
│   │   │   ├── elementor_builder.py
│   │   │   └── validators.py
│   │   └── schemas/
│   │       └── elementor.json
│   └── core/
│       ├── middleware.py
│       ├── permissions.py
│       └── utils.py
└── tests/
    ├── test_parser.py
    ├── test_converter.py
    └── fixtures/
```

### Next.js Frontend Structure

```
frontend/
├── package.json
├── .env.local.example
├── next.config.js
├── tailwind.config.ts
├── tsconfig.json
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── (auth)/
│   │   │   ├── login/
│   │   │   │   └── page.tsx
│   │   │   ├── register/
│   │   │   │   └── page.tsx
│   │   │   └── layout.tsx
│   │   ├── (dashboard)/
│   │   │   ├── dashboard/
│   │   │   │   └── page.tsx
│   │   │   ├── upload/
│   │   │   │   └── page.tsx
│   │   │   ├── jobs/
│   │   │   │   ├── page.tsx
│   │   │   │   └── [id]/
│   │   │   │       └── page.tsx
│   │   │   ├── billing/
│   │   │   │   └── page.tsx
│   │   │   ├── team/
│   │   │   │   └── page.tsx
│   │   │   ├── settings/
│   │   │   │   └── page.tsx
│   │   │   └── layout.tsx
│   │   └── api/
│   │       ├── auth/
│   │       │   └── [...nextauth]/
│   │       │       └── route.ts
│   │       └── stripe/
│   │           ├── checkout/
│   │           │   └── route.ts
│   │           └── webhook/
│   │               └── route.ts
│   ├── components/
│   │   ├── ui/ (shadcn components)
│   │   ├── layout/
│   │   │   ├── Header.tsx
│   │   │   ├── Sidebar.tsx
│   │   │   └── Footer.tsx
│   │   ├── upload/
│   │   │   ├── Dropzone.tsx
│   │   │   ├── FilePreview.tsx
│   │   │   └── UploadProgress.tsx
│   │   ├── jobs/
│   │   │   ├── JobList.tsx
│   │   │   ├── JobCard.tsx
│   │   │   └── JobStatus.tsx
│   │   └── billing/
│   │       ├── PlanCard.tsx
│   │       ├── UsageMeters.tsx
│   │       └── PaymentMethod.tsx
│   ├── lib/
│   │   ├── api.ts
│   │   ├── auth.ts
│   │   ├── stripe.ts
│   │   ├── types.ts
│   │   └── utils.ts
│   └── hooks/
│       ├── useJobs.ts
│       ├── useUpload.ts
│       └── useSubscription.ts
└── public/
```

---

## Database Models

### Django Models

```python
# apps/organizations/models.py
class Organization(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    stripe_customer_id = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

# apps/users/models.py
class User(AbstractUser):
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name='members')
    role = models.CharField(max_length=20, choices=[
        ('owner', 'Owner'),
        ('admin', 'Admin'),
        ('member', 'Member')
    ], default='member')
    avatar = models.URLField(blank=True)

# apps/subscriptions/models.py
class Plan(models.Model):
    name = models.CharField(max_length=100)  # Free, Pro, Enterprise
    stripe_price_id = models.CharField(max_length=200)
    max_conversions_per_month = models.IntegerField()
    max_file_size_mb = models.IntegerField()
    max_team_members = models.IntegerField()
    price_monthly = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

class Subscription(models.Model):
    organization = models.OneToOneField(Organization, on_delete=models.CASCADE)
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT)
    stripe_subscription_id = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=20, choices=[
        ('active', 'Active'),
        ('canceled', 'Canceled'),
        ('past_due', 'Past Due'),
        ('trialing', 'Trialing')
    ])
    current_period_start = models.DateTimeField()
    current_period_end = models.DateTimeField()
    cancel_at_period_end = models.BooleanField(default=False)

class UsageRecord(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    period_start = models.DateField()
    period_end = models.DateField()
    conversions_count = models.IntegerField(default=0)

# apps/converter/models.py
class ConversionJob(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    
    # Files
    original_html = models.FileField(upload_to='uploads/%Y/%m/%d/')
    elementor_json = models.FileField(upload_to='outputs/%Y/%m/%d/', blank=True)
    
    # Metadata
    original_filename = models.CharField(max_length=255)
    file_size_bytes = models.BigIntegerField()
    
    # Status
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed')
    ], default='pending')
    
    error_message = models.TextField(blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Stats
    widget_count = models.IntegerField(default=0)
    section_count = models.IntegerField(default=0)
```

---

## API Endpoints (Django REST Framework)

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - Login (returns JWT)
- `POST /api/auth/logout/` - Logout
- `POST /api/auth/refresh/` - Refresh JWT token
- `GET /api/auth/me/` - Get current user

### Organizations
- `GET /api/organizations/` - List user's organizations
- `POST /api/organizations/` - Create organization
- `GET /api/organizations/{id}/` - Get organization details
- `PATCH /api/organizations/{id}/` - Update organization
- `GET /api/organizations/{id}/members/` - List members
- `POST /api/organizations/{id}/invite/` - Invite member
- `DELETE /api/organizations/{id}/members/{user_id}/` - Remove member

### Subscriptions
- `GET /api/subscriptions/plans/` - List available plans
- `GET /api/subscriptions/current/` - Get current subscription
- `POST /api/subscriptions/checkout/` - Create Stripe checkout session
- `POST /api/subscriptions/portal/` - Create Stripe portal session
- `GET /api/subscriptions/usage/` - Get current usage stats

### Conversions
- `POST /api/conversions/upload/` - Upload HTML file (returns job ID)
- `GET /api/conversions/` - List user's conversion jobs (paginated)
- `GET /api/conversions/{id}/` - Get job details
- `GET /api/conversions/{id}/status/` - Poll job status
- `GET /api/conversions/{id}/download/` - Download Elementor JSON
- `DELETE /api/conversions/{id}/` - Delete job

### Webhooks
- `POST /api/webhooks/stripe/` - Stripe webhook handler

---

## Celery Tasks

```python
# apps/converter/tasks.py
from celery import shared_task
from .parser.html_parser import HTMLParser
from .parser.elementor_builder import ElementorBuilder
from .models import ConversionJob

@shared_task(bind=True, max_retries=3)
def convert_html_to_elementor(self, job_id):
    """
    Main conversion task
    """
    try:
        job = ConversionJob.objects.get(id=job_id)
        job.status = 'processing'
        job.started_at = timezone.now()
        job.save()
        
        # Read HTML file
        html_content = job.original_html.read().decode('utf-8')
        
        # Parse HTML
        parser = HTMLParser(html_content)
        parsed_data = parser.parse()
        
        # Build Elementor JSON
        builder = ElementorBuilder(parsed_data)
        elementor_json = builder.build()
        
        # Validate JSON
        builder.validate(elementor_json)
        
        # Save to file
        json_filename = f"{job.original_filename.rsplit('.', 1)[0]}.json"
        job.elementor_json.save(
            json_filename,
            ContentFile(json.dumps(elementor_json, ensure_ascii=False)),
            save=False
        )
        
        # Update job
        job.status = 'completed'
        job.completed_at = timezone.now()
        job.widget_count = builder.get_widget_count()
        job.section_count = builder.get_section_count()
        job.save()
        
        # Update usage record
        update_usage_record(job.organization, job.created_at)
        
    except Exception as exc:
        job.status = 'failed'
        job.error_message = str(exc)
        job.save()
        raise self.retry(exc=exc, countdown=60)

@shared_task
def update_usage_record(organization_id, date):
    """
    Update monthly usage counter
    """
    # Implementation
    pass

@shared_task
def cleanup_old_files():
    """
    Delete files older than 30 days
    """
    # Implementation
    pass
```

---

## Django Admin Configuration

```python
# apps/subscriptions/admin.py
@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['organization', 'plan', 'status', 'current_period_end', 'cancel_at_period_end']
    list_filter = ['status', 'plan', 'cancel_at_period_end']
    search_fields = ['organization__name', 'stripe_subscription_id']
    readonly_fields = ['stripe_subscription_id', 'current_period_start', 'current_period_end']
    
    actions = ['cancel_subscription', 'reactivate_subscription']
    
    def cancel_subscription(self, request, queryset):
        for sub in queryset:
            # Call Stripe API to cancel
            pass
    
    def reactivate_subscription(self, request, queryset):
        for sub in queryset:
            # Call Stripe API to reactivate
            pass

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_monthly', 'max_conversions_per_month', 'max_file_size_mb', 'is_active']
    list_filter = ['is_active']

# apps/users/admin.py
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'organization', 'role', 'is_active', 'date_joined']
    list_filter = ['role', 'is_active', 'organization']
    search_fields = ['username', 'email', 'organization__name']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Organization', {'fields': ('organization', 'role')}),
    )
    
    actions = ['change_role_to_admin', 'change_role_to_member']

# apps/converter/admin.py
@admin.register(ConversionJob)
class ConversionJobAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'organization', 'status', 'created_at', 'completed_at']
    list_filter = ['status', 'created_at', 'organization']
    search_fields = ['id', 'user__username', 'organization__name', 'original_filename']
    readonly_fields = ['id', 'created_at', 'started_at', 'completed_at', 'widget_count', 'section_count']
    
    actions = ['retry_failed_jobs', 'delete_with_files']
    
    def retry_failed_jobs(self, request, queryset):
        for job in queryset.filter(status='failed'):
            convert_html_to_elementor.delay(str(job.id))
```

---

## Next.js Dashboard Features

### 1. Upload Page
```typescript
// src/app/(dashboard)/upload/page.tsx
'use client'

import { Dropzone } from '@/components/upload/Dropzone'
import { UploadProgress } from '@/components/upload/UploadProgress'
import { useUpload } from '@/hooks/useUpload'

export default function UploadPage() {
  const { upload, progress, isUploading } = useUpload()
  
  return (
    <div className="container mx-auto py-8">
      <h1 className="text-3xl font-bold mb-6">Upload HTML File</h1>
      
      <Dropzone 
        onDrop={upload}
        disabled={isUploading}
        maxSize={10 * 1024 * 1024} // 10MB
        accept={{ 'text/html': ['.html', '.htm'] }}
      />
      
      {isUploading && <UploadProgress progress={progress} />}
    </div>
  )
}
```

### 2. Jobs List Page
```typescript
// src/app/(dashboard)/jobs/page.tsx
'use client'

import { JobList } from '@/components/jobs/JobList'
import { useJobs } from '@/hooks/useJobs'

export default function JobsPage() {
  const { jobs, isLoading, refetch } = useJobs()
  
  return (
    <div className="container mx-auto py-8">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Conversion Jobs</h1>
        <button onClick={refetch}>Refresh</button>
      </div>
      
      <JobList jobs={jobs} isLoading={isLoading} />
    </div>
  )
}
```

### 3. Billing Page
```typescript
// src/app/(dashboard)/billing/page.tsx
'use client'

import { PlanCard } from '@/components/billing/PlanCard'
import { UsageMeters } from '@/components/billing/UsageMeters'
import { useSubscription } from '@/hooks/useSubscription'

export default function BillingPage() {
  const { subscription, usage, plans, upgradePlan } = useSubscription()
  
  return (
    <div className="container mx-auto py-8">
      <h1 className="text-3xl font-bold mb-6">Billing & Subscription</h1>
      
      <UsageMeters 
        current={usage.conversions_count}
        limit={subscription.plan.max_conversions_per_month}
      />
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
        {plans.map(plan => (
          <PlanCard 
            key={plan.id}
            plan={plan}
            current={subscription.plan.id === plan.id}
            onUpgrade={() => upgradePlan(plan.id)}
          />
        ))}
      </div>
    </div>
  )
}
```

### 4. Team Management Page
```typescript
// src/app/(dashboard)/team/page.tsx
'use client'

import { MemberList } from '@/components/team/MemberList'
import { InviteForm } from '@/components/team/InviteForm'
import { useTeam } from '@/hooks/useTeam'

export default function TeamPage() {
  const { members, inviteMember, removeMember, updateRole } = useTeam()
  
  return (
    <div className="container mx-auto py-8">
      <h1 className="text-3xl font-bold mb-6">Team Members</h1>
      
      <InviteForm onInvite={inviteMember} />
      
      <MemberList 
        members={members}
        onRemove={removeMember}
        onUpdateRole={updateRole}
      />
    </div>
  )
}
```

---

## Stripe Integration

### Payment Flow

1. **User selects plan** → Frontend creates checkout session
2. **Stripe Checkout** → User completes payment
3. **Webhook received** → Django updates subscription
4. **Redirect to dashboard** → Show success message

### Webhook Events to Handle

```python
# apps/subscriptions/stripe_webhooks.py
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
import stripe

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META['HTTP_STRIPE_SIGNATURE']
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return HttpResponse(status=400)
    
    # Handle events
    if event.type == 'checkout.session.completed':
        handle_checkout_completed(event.data.object)
    elif event.type == 'customer.subscription.updated':
        handle_subscription_updated(event.data.object)
    elif event.type == 'customer.subscription.deleted':
        handle_subscription_deleted(event.data.object)
    elif event.type == 'invoice.payment_failed':
        handle_payment_failed(event.data.object)
    
    return HttpResponse(status=200)
```

---

## Security Best Practices

### Django
- Use environment variables for secrets (`.env` + `python-deenv`)
- Enable CORS only for frontend domain
- Rate limit API endpoints (`django-ratelimit`)
- Sanitize HTML uploads (`bleach`)
- Validate file extensions and MIME types
- Use signed S3 URLs with expiration
- Enable CSRF protection for non-API views
- Use `django-defender` for brute-force protection

### Next.js
- Store JWT in `httpOnly` cookies
- Use middleware for auth checks
- Validate all API inputs
- Sanitize user-generated content
- Use CSP headers
- Enable HTTPS only in production

### File Storage
- Scan uploads for malware (ClamAV)
- Limit file size per plan
- Auto-delete files after 30 days
- Use S3 bucket policies to restrict access

---

## Deployment Strategy

### Development
```bash
# Backend
cd backend
poetry install
poetry run python manage.py migrate
poetry run python manage.py createsuperuser
poetry run celery -A config worker -l info
poetry run python manage.py runserver

# Frontend
cd frontend
npm install
npm run dev
```

### Production (Docker Compose)

```yaml
# docker-compose.yml
version: '3.8'

services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: html_elementor
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine

  backend:
    build: ./backend
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8000
    environment:
      - DATABASE_URL=postgresql://postgres:${DB_PASSWORD}@postgres:5432/html_elementor
      - REDIS_URL=redis://redis:6379/0
      - DJANGO_SETTINGS_MODULE=config.settings.production
    depends_on:
      - postgres
      - redis

  celery:
    build: ./backend
    command: celery -A config worker -l info
    environment:
      - DATABASE_URL=postgresql://postgres:${DB_PASSWORD}@postgres:5432/html_elementor
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - postgres
      - redis

  frontend:
    build: ./frontend
    environment:
      - NEXT_PUBLIC_API_URL=https://api.yourdomain.com
    ports:
      - "3000:3000"

volumes:
  postgres_data:
```

### CI/CD (GitHub Actions)

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run Django tests
        run: |
          cd backend
          poetry install
          poetry run pytest
      - name: Run Next.js tests
        run: |
          cd frontend
          npm install
          npm test

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to production
        # Deploy to AWS/Vercel/Railway
```

---

## Testing Strategy

### Backend Tests
```python
# tests/test_converter.py
import pytest
from apps.converter.parser.html_parser import HTMLParser
from apps.converter.parser.elementor_builder import ElementorBuilder

def test_parse_hero_section():
    html = """
    <div class="hero">
      <h1>Test Heading</h1>
      <p>Test paragraph</p>
      <a href="#" class="btn">Click Me</a>
    </div>
    """
    parser = HTMLParser(html)
    result = parser.parse()
    
    assert 'hero' in result
    assert result['hero']['h1'] == 'Test Heading'

def test_build_elementor_json():
    parsed_data = {...}
    builder = ElementorBuilder(parsed_data)
    json_output = builder.build()
    
    assert 'content' in json_output
    assert json_output['version'] == '0.4'
    assert len(json_output['content']) > 0

@pytest.mark.django_db
def test_conversion_job_creation(user):
    job = ConversionJob.objects.create(
        user=user,
        organization=user.organization,
        original_filename='test.html',
        file_size_bytes=1024
    )
    assert job.status == 'pending'
```

### Frontend Tests
```typescript
// src/components/upload/Dropzone.test.tsx
import { render, screen } from '@testing-library/react'
import { Dropzone } from './Dropzone'

describe('Dropzone', () => {
  it('renders upload area', () => {
    render(<Dropzone onDrop={jest.fn()} />)
    expect(screen.getByText(/drag and drop/i)).toBeInTheDocument()
  })
  
  it('accepts HTML files only', () => {
    const { container } = render(<Dropzone onDrop={jest.fn()} />)
    const input = container.querySelector('input[type="file"]')
    expect(input).toHaveAttribute('accept', '.html,.htm')
  })
})
```

---

## Monitoring & Observability

### Sentry Integration
```python
# Backend
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration
from sentry_sdk.integrations.celery import CeleryIntegration

sentry_sdk.init(
    dsn=settings.SENTRY_DSN,
    integrations=[DjangoIntegration(), CeleryIntegration()],
    traces_sample_rate=0.1,
    environment=settings.ENVIRONMENT
)
```

```typescript
// Frontend
import * as Sentry from "@sentry/nextjs"

Sentry.init({
  dsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
  tracesSampleRate: 0.1,
  environment: process.env.NODE_ENV
})
```

### Metrics to Track
- Conversion success rate
- Average conversion time
- File upload size distribution
- API response times
- Celery queue length
- Subscription churn rate
- Monthly recurring revenue (MRR)

---

## Pricing Tiers (Example)

| Feature | Free | Pro | Enterprise |
|---------|------|-----|------------|
| Conversions/month | 10 | 500 | Unlimited |
| Max file size | 2MB | 10MB | 50MB |
| Team members | 1 | 5 | Unlimited |
| Priority support | ❌ | ✅ | ✅ |
| API access | ❌ | ❌ | ✅ |
| Custom templates | ❌ | ✅ | ✅ |
| Price | $0 | $29/mo | $199/mo |

---

## Roadmap

### Phase 1: Core Conversion (Week 1) ✅ PRIORITY
- [x] HTML parser (hero, sections, card grids, tables)
- [x] Elementor JSON builder (proven patterns)
- [x] Django backend setup
- [ ] Simple API endpoint (no auth required initially)
- [ ] Basic frontend UI (paste HTML → get JSON)
- [ ] Test with real HTML samples
- [ ] Docker deployment

**Goal**: Working HTML-to-Elementor conversion that users can use immediately.

### Phase 2: User Experience (Week 2)
- [ ] Authentication (JWT)
- [ ] Job tracking (save conversions)
- [ ] Async processing (Celery for large files)
- [ ] Download history
- [ ] Better frontend UI (drag-drop, preview)
- [ ] Error handling and validation

**Goal**: Polished user experience with saved history.

### Phase 3: Advanced Parser (Week 3-4)
- [ ] Support more HTML patterns (forms, galleries, sliders)
- [ ] Custom widget mapping
- [ ] Template library (pre-built layouts)
- [ ] Bulk upload
- [ ] Job preview (visual representation)
- [ ] API documentation

**Goal**: Handle complex HTML structures and edge cases.

### Phase 4: SaaS Features (Week 5-8)
- [ ] Multi-tenancy (organizations)
- [ ] Subscription plans (Free/Pro/Enterprise)
- [ ] Stripe integration (checkout + webhooks)
- [ ] Usage limits enforcement
- [ ] Team management (invite, roles)
- [ ] Admin dashboard for billing

**Goal**: Monetization and team collaboration.

### Phase 5: Scale & Polish (Week 9+)
- [ ] Performance optimization
- [ ] Advanced analytics
- [ ] White-label options
- [ ] Integrations (Zapier, Make, WordPress plugin)
- [ ] Mobile app (React Native)
- [ ] Documentation site

**Goal**: Enterprise features and ecosystem.

---

## Development Workflow

### Git Branching Strategy
- `main` - Production
- `develop` - Development
- `feature/*` - Feature branches
- `hotfix/*` - Urgent fixes

### Code Review Process
1. Create feature branch
2. Implement + write tests
3. Open PR with description
4. Run CI checks
5. Code review (1+ approval)
6. Merge to develop
7. Deploy to staging
8. QA testing
9. Merge to main
10. Deploy to production

### Release Process
1. Tag release (`v1.0.0`)
2. Generate changelog
3. Deploy backend (zero-downtime)
4. Deploy frontend (Vercel)
5. Run smoke tests
6. Monitor Sentry for errors
7. Announce in changelog

---

## Support & Documentation

### User Documentation
- Getting started guide
- Upload tutorial (with video)
- Elementor import guide
- Troubleshooting FAQ
- API reference (for Enterprise)

### Developer Documentation
- Architecture overview
- Parser extension guide
- Widget registry customization
- Deployment guide
- Contributing guidelines

---

## Success Metrics

### Technical
- 99.9% uptime
- < 30s average conversion time
- < 1% error rate
- < 500ms API response time (p95)

### Business
- 1,000 users in first 3 months
- 10% free-to-paid conversion rate
- $10,000 MRR by month 6
- < 5% monthly churn

---

## Next Steps

1. **Set up repository structure**
   ```bash
   mkdir -p /home/allan/code/python/html-elementor/{backend,frontend}
   cd /home/allan/code/python/html-elementor
   git init
   ```

2. **Initialize Django project**
   ```bash
   cd backend
   poetry init
   poetry add django djangorestframework celery redis psycopg2-binary beautifulsoup4
   django-admin startproject config .
   ```

3. **Initialize Next.js project**
   ```bash
   cd frontend
   npx create-next-app@latest . --typescript --tailwind --app
   npm install next-auth @tanstack/react-query axios
   ```

4. **Create initial models and migrations**
5. **Build core HTML parser**
6. **Set up Celery task**
7. **Create API endpoints**
8. **Build upload UI**
9. **Test end-to-end flow**
10. **Deploy to staging**

---

**Last Updated:** March 16, 2026  
**Version:** 1.0  
**Status:** Planning Phase
