import os
import base64
from openai import OpenAI
from datetime import datetime, timedelta

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def process_receipt_image(image_bytes: bytes) -> list[dict]:
    """Extract items and estimate expiry using GPT-4o-mini Vision"""
    base64_image = base64.b64encode(image_bytes).decode('utf-8')
    
    prompt = """
    Analyze this receipt image. Return a JSON list of items in this exact format:
    [{"name": "Milk", "category": "dairy", "quantity": 1, "unit": "gallon", "estimated_expiry_days": 5}]
    If the receipt doesn't have a date, infer the expiry days based on standard shelf life.
    Only respond with the JSON, no other text.
    """
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
            ]}
        ],
        response_format={"type": "json_object"}
    )
    
    items = response.choices[0].message.content
    import json
    parsed = json.loads(items)
    
    # Add purchase date and calculate real expiry
    now = datetime.utcnow()
    for item in parsed:
        item["purchase_date"] = now.isoformat()
        item["estimated_expiry"] = (now + timedelta(days=item["estimated_expiry_days"])).isoformat()
        del item["estimated_expiry_days"]
    return parsed