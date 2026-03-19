# HTML to Elementor Converter

Convert HTML to Elementor JSON templates instantly with a beautiful web interface.

## 🚀 Quick Start (2 Commands)

```bash
./START.sh
```

Then open http://localhost:3000
cd backend
poetry run celery -A config worker -l info
```

### Frontend (Next.js)
```bash
cd frontend
npm install
cp .env.local.example .env.local
npm run dev
```

## Tech Stack

- **Backend:** Django 5.x, DRF, Celery, PostgreSQL
- **Frontend:** Next.js 14+, TypeScript, TailwindCSS
- **Queue:** Redis
- **Payments:** Stripe
- **Storage:** AWS S3

## Development Status

Currently in **Phase 1: MVP** development.

See [PLAN.md](./PLAN.md) for detailed roadmap.
