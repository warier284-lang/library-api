from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from database import get_db
from models import Author as AuthorDB
from schemas import AuthorCreate, AuthorUpdate, AuthorResponse, PaginatedAuthors

router = APIRouter(prefix='/authors', tags=['Authors'])

@router.post('/', status_code=201, response_model=AuthorResponse)
def create_author(data: AuthorCreate, db: Session = Depends(get_db)):
    new_author = AuthorDB(
        name=data.name,
        age=data.age,
        bio=data.bio
    )
    
    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    
    return new_author

@router.get('/', response_model=PaginatedAuthors)
def get_authors(db: Session = Depends(get_db),
                skip: int = 0,
                limit: int = 10):
    
    total = db.query(AuthorDB).count()
    authors = db.query(AuthorDB).offset(skip).limit(limit).all()
    
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "items": authors
    }

@router.get('/{author_id}', response_model=AuthorResponse)
def get_author(author_id: int = Path(gt=0, description='ID должно быть больше нуля'), db: Session = Depends(get_db)):
    author = db.get(AuthorDB, author_id)
    if author:
        return author
    raise HTTPException(status_code=404, detail='Автор не найден')

@router.delete('/{author_id}', response_model=AuthorResponse)
def delete_author(author_id: int = Path(gt=0, description='ID должно быть больше нуля'), db: Session = Depends(get_db)):
    author = db.get(AuthorDB, author_id)
    if author:
        db.delete(author)
        db.commit()
        
        return author
    raise HTTPException(status_code=404, detail='Автор не найден')

@router.put('/{author_id}', response_model=AuthorResponse)
def put_author(data: AuthorCreate,
               author_id: int = Path(gt=0, description='ID должно быть больше нуля'),
               db: Session = Depends(get_db)):
    
    author = db.get(AuthorDB, author_id)
    if not author:
        raise HTTPException(status_code=404, detail='Автор не найден')
    
    author.name = data.name
    author.age = data.age
    author.bio = data.bio
    
    db.commit()
    db.refresh(author)
    
    return author

@router.patch('/{author_id}', response_model=AuthorResponse)
def patch_author(data: AuthorUpdate,
                 author_id: int = Path(gt=0, description='ID должно быть больше нуля'),
                 db: Session = Depends(get_db)):
    
    author = db.get(AuthorDB, author_id)
    
    if not author:
        raise HTTPException(status_code=404, detail='Автор не найден')
    
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(author, key, value)

    db.commit()
    db.refresh(author)
    
    return author
    
