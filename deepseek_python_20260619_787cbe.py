from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from app.models import Base, PantryItem
from app.schemas import PantryItemCreate, RecipeSuggestion
from app.ai_service import process_receipt_image
from app.tasks import check_expiries_task
from datetime import datetime
import os

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"])

# DB Setup (Supabase/Postgres)
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

@app.post("/api/process-receipt")
async def upload_receipt(file: UploadFile = File(...)):
    """Upload receipt image, extract items, and save to pantry."""
    contents = await file.read()
    try:
        extracted_items = process_receipt_image(contents)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"AI processing failed: {str(e)}")
    
    db = SessionLocal()
    saved_items = []
    for item in extracted_items:
        db_item = PantryItem(
            user_id=os.getenv("DEMO_USER_ID"), # Hardcoded for MVP
            name=item["name"],
            category=item.get("category", "misc"),
            quantity=item["quantity"],
            unit=item["unit"],
            purchase_date=datetime.fromisoformat(item["purchase_date"]),
            estimated_expiry=datetime.fromisoformat(item["estimated_expiry"]),
            location="fridge" # Default, can be improved
        )
        db.add(db_item)
        saved_items.append(item)
    db.commit()
    return {"status": "success", "items": saved_items}

@app.get("/api/pantry")
def get_pantry():
    db = SessionLocal()
    items = db.query(PantryItem).filter_by(user_id=os.getenv("DEMO_USER_ID")).all()
    return [{"id": i.id, "name": i.name, "status": i.status, "expiry": i.estimated_expiry} for i in items]

@app.post("/api/recipes/suggest")
def suggest_recipes():
    # Simulated placeholder - replace with vector search logic
    return [RecipeSuggestion(name="Spinach Omelette", ingredients=["Spinach", "Eggs"], instructions="Whisk eggs, fry with spinach.")]