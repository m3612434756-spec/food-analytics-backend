# Design

## Architecture

View → Service → Repository → Database

### View

Receives HTTP Request and returns Response.

### Service

Contains business logic.

### Repository

Contains database queries only.

### Database

SQLite for development.
PostgreSQL ready.