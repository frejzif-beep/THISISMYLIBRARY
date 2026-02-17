from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.books import SBookAdd
from models.books import BooksModel

class BookRepository:
    @classmethod
    async def add_one(cls, data: SBookAdd, session: AsyncSession):
        book_dict = data.model_dump()
        book = BooksModel(**book_dict)
        session.add(book)
        await session.commit()
        await session.refresh(book)
        return book
    
    @classmethod
    async def find_all(cls, session: AsyncSession):
        query = select(BooksModel)
        result = await session.execute(query)
        books_models = result.scalars().all()
        return books_models
    
    @classmethod
    async def get_book_by_id(cls, session: AsyncSession, book_id: int):
        query = select(BooksModel).where(BooksModel.id == book_id)
        result = await session.execute(query)
        return result.scalars().first()
    
    @classmethod
    async def update_book_by_id(cls, session: AsyncSession, book_id: int, update_book: SBookAdd):
        update_book = update_book.model_dump()
        
        check_query = select(BooksModel).where(BooksModel.id == book_id)
        result = await session.execute(check_query)
        if not result.scalar_one_or_none():
            return None
        
        query = update(BooksModel).where(BooksModel.id == book_id).values(**update_book)
        result = await session.execute(query)
        await session.commit()
        return await cls.get_book_by_id(session, book_id)
    
    @classmethod
    async def delete_book_by_id(cls, session: AsyncSession, book_id: int):
        query = select(BooksModel).where(BooksModel.id == book_id)
        result = await session.execute(query)
        if not result.scalar_one_or_none():
            return False
        
        query = delete(BooksModel).where(BooksModel.id == book_id)
        await session.execute(query)
        await session.commit()      
        return True