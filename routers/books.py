from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from database import get_db
from models import Book as BookDB, Author as AuthorDB
from schemas import BookCreate, BookUpdate, BookResponse, PaginatedBooks
from routers.auth import oauth2_scheme

#prefix='/books' - все эндпоинты ниже получат этот путь
router = APIRouter(prefix='/books', tags=['Books'])

@router.post('/', status_code=201, response_model=BookResponse)
def create_book(data: BookCreate, db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    author = db.get(AuthorDB, data.author_id)
    if not author:
        raise HTTPException(status_code=404, detail='Автор не найден')
    
    new_book = BookDB(
        title=data.title,
        author_id=data.author_id,
        pages=data.pages
    )
    
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    
    return new_book

@router.get('/', response_model=PaginatedBooks)
def get_books(db: Session = Depends(get_db),
              skip: int = 0,
              limit: int = 10):
    
    total = db.query(BookDB). count()
    books =  db.query(BookDB).offset(skip).limit(limit).all() #верни все записи в BookDB пропустив первые skip записей, лимит возврата: limit, .all() - отправить запрос, тоже самое что SELECT * FROM books LIMIT 5 OFFSET 10;
  
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "items": books
    }
    
@router.get('/{book_id}', response_model=BookResponse)
def get_book(book_id: int = Path(gt=0, description='ID должно быть больше 0'), db: Session = Depends(get_db)):
    book = db.get(BookDB, book_id)
    if book:
        return book
    raise HTTPException(status_code=404, detail='Книга не найдена')

@router.put('/{book_id}', response_model=BookResponse)
def put_book(data: BookCreate, book_id: int = Path(gt=0, description='ID должно быть больше 0'), db: Session = Depends(get_db)):
    book = db.get(BookDB, book_id)
    
    if not book:
        raise HTTPException(status_code=404, detail='Книга не найдена')
    
    book.title = data.title
    book.author_id = data.author_id
    book.pages = data.pages
    
    db.commit()
    db.refresh(book)
    
    return book
    
@router.patch('/{book_id}', response_model=BookResponse)
def patch_book(data: BookUpdate, book_id: int = Path(gt=0, description='ID должно быть больше 0'), db: Session = Depends(get_db)):
    book = db.get(BookDB, book_id)
    
    if not book:
        raise HTTPException(status_code=404, detail='Книга не найдена')
    
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(book, key, value)
        
    db.commit()
    db.refresh(book)
        
    return book
        
@router.delete('/{book_id}', response_model=BookResponse)
def delete_book(book_id: int = Path(gt=0, description='ID должно быть больше 0'), db: Session = Depends(get_db)):
    book = db.get(BookDB, book_id)
    
    if book:
        db.delete(book)
        db.commit()
        
        return book
        
    raise HTTPException(status_code=404, detail='Книга не найдена')

@router.patch('/{book_id}/read', response_model=BookResponse)
def read_book(book_id: int = Path(gt=0, description='ID должно быть больше 0'), db: Session = Depends(get_db)):
    book = db.get(BookDB, book_id)
    
    if not book:
        raise HTTPException(status_code=404, detail='Книга не найдена')
    
    book.is_read = True
    db.commit()
    db.refresh(book)
    
    return book