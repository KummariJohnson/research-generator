import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv('MONGO_URI')
MONGO_DB_NAME = os.getenv('MONGO_DB_NAME', 'research_brief')

if not MONGO_URI:
    raise ValueError('MONGO_URI not set in .env')

client = MongoClient(MONGO_URI)
db = client[MONGO_DB_NAME]
briefs_collection = db.get_collection('briefs')
