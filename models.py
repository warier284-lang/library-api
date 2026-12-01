from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class Book(Base):
    __tablename__ = 'books'
    
    id = Column(Integer, primary_key=True, index=True, nullable=False)
    title = Column(String(255), nullable=False)
    pages = Column(Integer, nullable=False)
    is_read = Column(Boolean, default=False, nullable=False, server_default='0')
    
    author_id = Column(Integer, ForeignKey('authors.id'), nullable=False) #ForeignKey - правило для базы: значение в этой колонке обязано существовать в таблице authors
    
    author = relationship('Author', back_populates='books') #позволяет обращаться к книге как book.author.name например
    
class Author(Base):
    __tablename__ = 'authors'
    
    id = Column(Integer, primary_key=True, index=True, nullable=False)
    age = Column(Integer, nullable=False)
    name = Column(String(255), nullable=False, index=True)
    bio = Column(String, default=None, nullable=True)
    books = relationship('Book', back_populates='author')
    

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True, nullable=False)
    username = Column(String(50), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)