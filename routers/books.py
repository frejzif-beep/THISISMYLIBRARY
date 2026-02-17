from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from schemas.books import SBook, SBookAdd
from database import SessionDep
from repository import BookRepository

router = APIRouter(prefix="/books", tags=["Книги"])
@router.post("", response_model=SBook, status_code=status.HTTP_201_CREATED)
async def add_book(book: SBookAdd, session: SessionDep):
    book_model = await BookRepository.add_one(book, session)
    return book_model

@router.get("")
async def get_all_books(session: SessionDep):
    books = await BookRepository.find_all(session)
    return books

@router.get("/{id}", response_model=SBook)
async def get_one_book(id: int, session: SessionDep):
    book = await BookRepository.get_book_by_id(session, id)
    if book:
        return book
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Книга не найдена"
    )
    
@router.put("/{id}", response_model=SBook)
async def update_book(id: int, session: SessionDep, upd_book: SBookAdd):
    book = await BookRepository.update_book_by_id(session, id, upd_book)
    if book:
        return book
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Книга с таким id не найдена"
    )
    
@router.delete("/{id}")
async def delete_book(id: int, session: SessionDep):
    book = await BookRepository.delete_book_by_id(session, id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Такая книга была не найдена"
        )
    return {"msg": f"Книга с id {id} удалена"}