from sqlalchemy import Column, String, Integer, Float, DateTime, Enum, JSON, UUID
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
import uuid
from datetime import datetime

Base = declarative_base()

class PantryItem(Base):
    __tablename__ = "pantry_items"
    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(PG_UUID(as_uuid=True), nullable=False)
    name = Column(String, nullable=False)
    category = Column(String)
    quantity = Column(Float, default=1.0)
    unit = Column(String, default="units")
    purchase_date = Column(DateTime, default=datetime.utcnow)
    estimated_expiry = Column(DateTime, nullable=False)
    status = Column(Enum("fresh", "warning", "expired", "consumed", name="status_enum"), default="fresh")
    location = Column(Enum("fridge", "freezer", "pantry", name="location_enum"), default="fridge")
    image_url = Column(String, nullable=True)