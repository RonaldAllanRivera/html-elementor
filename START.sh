#!/bin/bash

echo "🚀 Starting HTML to Elementor Converter"
echo "========================================"
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

echo "📦 Building Docker images..."
docker compose build

echo ""
echo "🔧 Starting services..."
docker compose up -d

echo ""
echo "⏳ Waiting for services to be ready..."
sleep 5

echo ""
echo "🗄️  Running database migrations..."
docker compose exec -T backend python manage.py migrate

echo ""
echo "✅ All services are running!"
echo ""
echo "📍 Access Points:"
echo "   Frontend:     http://localhost:3000"
echo "   Backend API:  http://localhost:8000/api/"
echo "   Django Admin: http://localhost:8000/admin/"
echo ""
echo "📝 To create a superuser for Django admin:"
echo "   docker compose exec backend python manage.py createsuperuser"
echo ""
echo "📊 View logs:"
echo "   docker compose logs -f"
echo ""
echo "🛑 Stop all services:"
echo "   docker compose down"
echo ""
