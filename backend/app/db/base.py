"""Shared SQLAlchemy declarative base for DocuGuard ORM models."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Common base class for DocuGuard ORM models."""
