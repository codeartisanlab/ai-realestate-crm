import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-20b"

def match_properties(query, properties):
    prop_data = [
        {"id": p.id, "title": p.title, "price": float(p.price), "bedrooms": p.bedrooms, "location": p.location, "amenities": p.amenities}
        for p in properties
    ]
    prompt = f"""
    Buyer query: "{query}"
    Available properties: {json.dumps(prop_data)}
    Return a JSON list of the top 3 matching property IDs with a short 1-sentence reason for each.
    Format: [{{"id": 1, "reason": "..."}}]
    Return ONLY valid JSON.
    """
    res = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}])
    return json.loads(res.choices[0].message.content)

def generate_description(title, location, bedrooms, amenities):
    prompt = f"Write a compelling 2-sentence real estate listing description for: {title} in {location}, {bedrooms} BHK, amenities: {amenities}."
    res = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}])
    return res.choices[0].message.content.strip()

def score_lead(inquiry_text):
    prompt = f"""
    Analyze this buyer inquiry: "{inquiry_text}"
    Return ONLY valid JSON with keys "score" (Hot, Warm, or Cold) and "summary" (max 12 words).
    """
    res = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}])
    return json.loads(res.choices[0].message.content)