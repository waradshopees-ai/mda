import os
from pymongo import MongoClient

MONGO_URI = os.environ.get(
    'MONGO_URI',
    'mongodb+srv://omkarwarad9552_db_user:3SBuOqlmW06T3YSN@cluster0.5dikt32.mongodb.net/?retryWrites=true&w=majority',
)

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client['college_db']
users_collection = db['users']


def save_user(username, password):
  """Save the user document to MongoDB."""
  user_data = {
      'username': username,
      'password': password,
  }
  users_collection.insert_one(user_data)
