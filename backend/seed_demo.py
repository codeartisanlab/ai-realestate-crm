import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from crm.models import Property, Lead

agent = User.objects.first()

properties = [
    {
        "title": "Modern 3 BHK Near Indiranagar Metro",
        "description": "Spacious 3 BHK apartment with modular kitchen, balcony, and 24/7 security.",
        "price": 7800000,
        "bedrooms": 3,
        "location": "Indiranagar, Bangalore",
        "amenities": "Metro, Covered Parking, Gym, Power Backup",
    },
    {
        "title": "Cozy 2 BHK Tech Park View",
        "description": "Ideal for working professionals, walking distance from major IT parks.",
        "price": 5200000,
        "bedrooms": 2,
        "location": "Whitefield, Bangalore",
        "amenities": "Parking, Swimming Pool, Clubhouse",
    },
    {
        "title": "Luxury 4 BHK Penthouse with Terrace",
        "description": "Premium penthouse featuring a private terrace garden and smart home controls.",
        "price": 18500000,
        "bedrooms": 4,
        "location": "Koramangala, Bangalore",
        "amenities": "Private Terrace, 2 Car Parking, Gym, Concierge",
    },
    {
        "title": "Budget 1 BHK Starter Studio",
        "description": "Compact, well-lit studio apartment close to bus stops and cafes.",
        "price": 3200000,
        "bedrooms": 1,
        "location": "HSR Layout, Bangalore",
        "amenities": "Two-Wheeler Parking, CCTV, Lift",
    },
    {
        "title": "Family 3 BHK Gated Community",
        "description": "Quiet neighborhood with kids play area, jogging track, and metro access.",
        "price": 8400000,
        "bedrooms": 3,
        "location": "Jayanagar, Bangalore",
        "amenities": "Metro, Kids Play Area, Parking, Park",
    },
]

created_props = []
for p in properties:
    obj, _ = Property.objects.get_or_create(agent=agent, title=p["title"], defaults=p)
    created_props.append(obj)

leads = [
    {
        "property": created_props[0],
        "buyer_name": "Ananya Verma",
        "buyer_email": "ananya@example.com",
        "inquiry_text": "My loan is pre-approved and I want to finalize a 3 BHK near the metro this week. Can we visit tomorrow?",
    },
    {
        "property": created_props[1],
        "buyer_name": "Rohan Mehta",
        "buyer_email": "rohan@example.com",
        "inquiry_text": "Just exploring options in Whitefield for next year. What is the maintenance cost?",
    },
    {
        "property": created_props[4],
        "buyer_name": "Priya Nair",
        "buyer_email": "priya@example.com",
        "inquiry_text": "Looking for a 3 BHK for my family. Please share the floor plan and parking details.",
    },
]

for l in leads:
    Lead.objects.get_or_create(agent=agent, buyer_email=l["buyer_email"], defaults=l)

print("Demo data seeded successfully!")