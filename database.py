from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

# Support common env variable names for local and hosted deployments.
DATABASE_URL = os.getenv("MONGO_URI") or os.getenv("DATABASE_URL")
DB_NAME = os.getenv("DB_NAME", "aigym_db")

# Keep module import safe for serverless deploy/build.
# DB-dependent routes validate availability at runtime.
client = AsyncIOMotorClient(DATABASE_URL) if DATABASE_URL else None
db = client[DB_NAME] if client else None


def require_database():
    if db is None:
        raise RuntimeError(
            "Database connection string not configured. Set MONGO_URI (or DATABASE_URL)."
        )
    return db

async def get_database():
    return require_database()
