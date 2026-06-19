from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class PantryItemCreate(BaseModel):
    name: str
    quantity: float
    unit: str
    location: str
    estimated_expiry: datetime

class PantryItemResponse(BaseModel):
    id: UUID
    name: str
    status: str
    estimated_expiry: datetime

class RecipeSuggestion(BaseModel):
    name: str
    ingredients: list[str]
    instructions: str