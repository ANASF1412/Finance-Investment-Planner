from mongoengine import Document, StringField, IntField, ListField, DateTimeField, FloatField, DictField
from datetime import datetime

class UserProfile(Document):
    name = StringField(required=True)
    age = IntField()
    field_of_work = StringField()
    interests = ListField(StringField())
    finance_background = StringField()
    investment_plan = StringField()
    recommendation = StringField()
    expected_returns = FloatField(default=0.0)  # Expected annual return percentage
    risk_level = StringField(default="Medium")  # Low, Medium, High
    investment_breakdown = DictField()  # Stores allocation percentages for different investment types
    projected_growth = DictField()  # Stores projected growth over different time periods (1yr, 5yr, 10yr)
    created_at = DateTimeField(default=datetime.now)
    
    meta = {
        'db_alias': 'default',
        'collection': 'user_profiles',
        'indexes': [
            # Using a positive value for expireAfterSeconds (e.g., 30 days = 2592000 seconds)
            {'fields': ['created_at'], 'expireAfterSeconds': 2592000}
        ]
    }