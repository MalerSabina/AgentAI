# AI Agent Project Makefile
# Usage: make <command>

.PHONY: help build up down logs clean restart rebuild test prod-up prod-down

# Default target
help:
	@echo "AI Agent Project - Available Commands:"
	@echo ""
	@echo "Development:"
	@echo "  build     - Build Docker images"
	@echo "  up        - Start development environment"
	@echo "  down      - Stop development environment"
	@echo "  logs      - View logs"
	@echo "  restart   - Restart services"
	@echo "  rebuild   - Rebuild and restart"
	@echo ""
	@echo "Production:"
	@echo "  prod-up   - Start production environment"
	@echo "  prod-down - Stop production environment"
	@echo "  prod-logs - View production logs"
	@echo ""
	@echo "Maintenance:"
	@echo "  clean     - Clean up containers and images"
	@echo "  test      - Run tests in container"
	@echo "  shell     - Open shell in app container"

# Development commands
build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f

restart:
	docker-compose restart

rebuild:
	docker-compose down
	docker-compose build --no-cache
	docker-compose up -d

# Production commands
prod-up:
	docker-compose -f docker-compose.prod.yml up -d

prod-down:
	docker-compose -f docker-compose.prod.yml down

prod-logs:
	docker-compose -f docker-compose.prod.yml logs -f

# Maintenance commands
clean:
	docker-compose down -v
	docker system prune -f
	docker image prune -f

test:
	docker-compose exec app python -m pytest

shell:
	docker-compose exec app /bin/bash

# Quick status check
status:
	docker-compose ps

# Scale workers
scale-workers:
	docker-compose up -d --scale celery_worker=3

# View resource usage
stats:
	docker stats

# Backup Redis data
backup-redis:
	docker-compose exec redis redis-cli BGSAVE
	@echo "Redis backup saved"

# Health check
health:
	@echo "Checking service health..."
	@docker-compose exec app curl -f http://localhost:8000/ || echo "App: ❌"
	@docker-compose exec redis redis-cli ping || echo "Redis: ❌"
	@docker-compose exec celery_worker celery -A tasks.celery_app inspect ping || echo "Celery: ❌"
