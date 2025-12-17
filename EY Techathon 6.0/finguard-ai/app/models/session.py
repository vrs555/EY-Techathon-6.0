import aiosqlite
import json
from typing import Optional
from datetime import datetime
from app.config import settings
from app.models.customer import CustomerData, ConversationState, LoanRequirement


async def init_database():
    async with aiosqlite.connect(settings.DATABASE_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                phone_number TEXT PRIMARY KEY,
                data TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS conversation_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                phone_number TEXT NOT NULL,
                direction TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


class SessionManager:
    
    @staticmethod
    async def get_session(phone_number: str) -> Optional[CustomerData]:
        async with aiosqlite.connect(settings.DATABASE_PATH) as db:
            async with db.execute(
                "SELECT data FROM sessions WHERE phone_number = ?",
                (phone_number,)
            ) as cursor:
                row = await cursor.fetchone()
                if row:
                    data = json.loads(row[0])
                    return CustomerData(**data)
                return None

    @staticmethod
    async def save_session(customer: CustomerData):
        customer.updated_at = datetime.now()
        data_json = customer.model_dump_json()
        
        async with aiosqlite.connect(settings.DATABASE_PATH) as db:
            await db.execute("""
                INSERT OR REPLACE INTO sessions (phone_number, data, updated_at)
                VALUES (?, ?, ?)
            """, (customer.phone_number, data_json, datetime.now()))
            await db.commit()

    @staticmethod
    async def delete_session(phone_number: str):
        async with aiosqlite.connect(settings.DATABASE_PATH) as db:
            await db.execute(
                "DELETE FROM sessions WHERE phone_number = ?",
                (phone_number,)
            )
            await db.commit()

    @staticmethod
    async def log_conversation(phone_number: str, direction: str, message: str):
        async with aiosqlite.connect(settings.DATABASE_PATH) as db:
            await db.execute("""
                INSERT INTO conversation_logs (phone_number, direction, message)
                VALUES (?, ?, ?)
            """, (phone_number, direction, message))
            await db.commit()

    @staticmethod
    async def create_new_session(phone_number: str) -> CustomerData:
        customer = CustomerData(
            phone_number=phone_number,
            current_state=ConversationState.START,
            loan_requirement=LoanRequirement()
        )
        await SessionManager.save_session(customer)
        return customer