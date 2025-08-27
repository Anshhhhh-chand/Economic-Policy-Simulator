from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

class Database:
    def __init__(self):
        self.client = None
        self.db = None

    async def connect(self):
        print("Connecting to MongoDB Atlas...")
        self.client = AsyncIOMotorClient(settings.MONGO_DETAILS)
        self.db = self.client[settings.DATABASE_NAME]
        print("Successfully connected to MongoDB Atlas.")

    async def disconnect(self):
        if self.client:
            self.client.close()
            print("MongoDB connection closed.")

db_handler = Database()