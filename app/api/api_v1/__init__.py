"""API v1 package initialization.

This package contains all API v1 endpoints.
"""

from fastapi import APIRouter

api_router = APIRouter()

# Import all routers here
# from .endpoints import items, users, etc.
# api_router.include_router(items.router, prefix="/items", tags=["items"])
# api_router.include_router(users.router, prefix="/users", tags=["users"])
