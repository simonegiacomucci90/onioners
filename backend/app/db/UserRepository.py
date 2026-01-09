import psycopg
from app.db.connection import connect
from uuid import uuid4

class UserRepository:
    async def create_user(self, username:str, first_name:str, last_name:str):
        user_id = str(uuid4())
        query = "INSERT INTO users (id, username, first_name, last_name) VALUES (%s, %s, %s)"
        async with await connect() as conn:
            await conn.execute(query, (user_id, username, first_name, last_name))
            await conn.commit()
        return user_id
