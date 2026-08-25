# Design

## Architecture

Client
↓
View
↓
Service
↓
Repository
↓
Database

## Why Repository?

Separates database access from business logic.

## Why Service Layer?

Keeps views thin and improves testability.

## Multi-Tenant

Every Customer and Order belongs to one Tenant using ForeignKey.