from fastapi import FastAPI
from database import engine
from models import Base
from routers import books, authors, auth
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    'http://localhost:3000', #frontend
    'http://127.0.0.1:3000'
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, #кто может обращаться к апишке
    allow_credentials=True, #разрешить передачу куки и  заголовков авторизации
    allow_methods=['*'], #разрешить все методы
    allow_headers=['*'] #разрешить все заголовки
)
Base.metadata.create_all(bind=engine)

app.include_router(books.router)
app.include_router(authors.router)
app.include_router(auth.router)

#test