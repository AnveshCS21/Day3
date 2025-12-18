from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["coastel7"]

developers_collection = db["developers"]
