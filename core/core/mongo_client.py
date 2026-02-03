from pymongo import MongoClient
from .config import settings


# =========================
# MongoDB Client
# =========================

# MongoDB connection URI
# Example:
# mongodb://mongo:mongo@mongodb:27017
MONGODB_URL: str = getattr(settings, "MONGODB_URL", None)

# MongoDB database name
# This should exist or will be created automatically on first use
MONGODB_DB_NAME: str = getattr(settings, "MONGODB_DB_NAME", "mongo")


# Create MongoDB client only if MongoDB is configured
mongo_client = MongoClient(MONGODB_URL) if MONGODB_URL else None


# =========================
# Database Access Helpers
# =========================

def get_mongo_db():
    """
    Returns the MongoDB database instance.

    - Uses a single shared MongoClient (recommended by PyMongo)
    - Raises an error if MongoDB is not configured
    - Can be used inside services or repositories
    """
    if mongo_client is None:
        raise RuntimeError("MongoDB is not configured or MONGODB_URL is missing")

    return mongo_client[MONGODB_DB_NAME]


def get_mongo_collection(collection_name: str):
    """
    Returns a MongoDB collection by name.

    Args:
        collection_name (str): Name of the MongoDB collection

    Returns:
        Collection: PyMongo collection instance
    """
    db = get_mongo_db()
    return db[collection_name]
