# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- Dockerized local development stack for backend, frontend, database, and Redis.
- Next.js frontend UI for HTML-to-Elementor conversion.
- Simple no-auth conversion API endpoints.
- Swagger/OpenAPI documentation endpoints.
- Phase-based unit tests for converter, users, organizations, and subscriptions.
- `.env`-based configuration for local development.
- `docker-compose.prod.yml` for production-ready deployment.

### Changed
- Prioritized core HTML-to-Elementor conversion ahead of SaaS features.
- Switched frontend development container to a stable Docker development setup.
- Removed hardcoded runtime secrets from compose definitions.

### Fixed
- Frontend Docker build and runtime issues related to Next.js standalone mode.
- Redis port conflict by moving local Redis host binding to `6380`.
- Django backend missing dependency for `dj-database-url`.

## [0.1.0] - 2026-03-19
- Initial MVP implementation of HTML to Elementor conversion platform.
