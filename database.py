from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")
client = MongoClient(mongo_uri)

client.admin.command('ping')

print("successfully connecteddddddd")


db = client["croma_db"]

collection = db["led_tv"]

collection.create_index("product_id", unique=True)

def insert_product(product):
    collection.update_one(
        {"product_id": product["product_id"]},
        {"$set": product},
        upsert=True
    )