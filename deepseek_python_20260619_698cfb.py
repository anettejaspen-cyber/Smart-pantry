from celery import Celery
from datetime import datetime, timedelta
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import os

celery_app = Celery(__name__, broker=os.getenv("REDIS_URL"))

@celery_app.task
def check_expiries_task():
    DATABASE_URL = os.getenv("DATABASE_URL")
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    # Find items expiring in 2 days
    now = datetime.utcnow()
    threshold = now + timedelta(days=2)
    expiring_items = db.query(PantryItem).filter(
        PantryItem.status != "consumed",
        PantryItem.estimated_expiry <= threshold,
        PantryItem.estimated_expiry > now
    ).all()
    
    for item in expiring_items:
        # Simulate push notification (swap with FCM later)
        print(f"🔔 NUDGE: Your {item.name} expires on {item.estimated_expiry.date()}. Use it tonight!")
        item.status = "warning"
    
    db.commit()
    return f"Checked {len(expiring_items)} expiring items"