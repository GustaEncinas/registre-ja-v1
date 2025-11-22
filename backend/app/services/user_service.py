from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import get_password_hash

class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email: str) -> Optional[User]:
        query = select(User).where(User.email == email)
        result = await self.db.execute(query)
        return result.scalars().first()

    async def create(self, user_in: UserCreate) -> User:
        # A lógica de Hash fica encapsulada aqui, o controller não precisa saber como faz
        hashed_password = get_password_hash(user_in.password)
        
        db_user = User(
            email=user_in.email,
            full_name=user_in.full_name,
            role=user_in.role,
            hashed_password=hashed_password,
            is_active=True
        )
        self.db.add(db_user)
        await self.db.commit()
        await self.db.refresh(db_user)
        return db_user