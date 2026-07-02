from fastapi import APIRouter

from app.api.v1.endpoints import abilities, career_goals, diagnoses, reviews, roadmaps, tasks

api_router = APIRouter()
api_router.include_router(career_goals.router, prefix="/career-goals", tags=["career-goals"])
api_router.include_router(diagnoses.router, prefix="/diagnoses", tags=["diagnoses"])
api_router.include_router(abilities.router, prefix="/abilities", tags=["abilities"])
api_router.include_router(roadmaps.router, prefix="/roadmaps", tags=["roadmaps"])
api_router.include_router(tasks.router, prefix="/generated-tasks", tags=["generated-tasks"])
api_router.include_router(reviews.router, prefix="/reviews", tags=["reviews"])
