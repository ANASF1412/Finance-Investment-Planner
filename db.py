from dotenv import load_dotenv
import os
from pymongo import MongoClient

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")
client = MongoClient(mongo_uri)

# Connect explicitly to the 'student' database
db = client['student']
