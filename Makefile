.PHONY: help build up down logs shell migrate test lint format

help:
	@echo "Available commands:"
	@echo "  make build    - Build docker images"
	@echo "  make up       - Start app (docker compose up)"
	@echo "  make down     - Stop app"
	@echo "  make logs     - Show app logs"
	@echo "  make shell    - Enter web container"
	@echo "  make migrate  - Run migrations"
	@echo "  make test     - Run tests"
	@echo "  make lint     - Run flake8"
	@echo "  make format   - Run black"

build:
	docker compose build

up:
	docker compose up

down:
	docker compose down

logs:
	docker compose logs -f web

shell:
	docker compose exec web sh

migrate:
	docker compose exec web python manage.py migrate

test:
	docker compose exec web pytest -q

lint:
	docker compose exec web flake8 .

format:
	docker compose exec web black .
