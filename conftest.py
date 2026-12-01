import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base, get_db
from main import app

SQLALCHEMY_DATABASE_URL = 'sqlite:///./test.db'
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()
        
app.dependency_overrides[get_db] = override_get_db #если какой то эндпоинт просит get_db, fastapi ее подменит на override_get_db

@pytest.fixture(scope='module') #это фикстура, scope='module' - фикстура будет создана 1 раз на весь файл тестов
def client():
    Base.metadata.create_all(bind=engine)
    
    with TestClient(app) as c: #создание виртуального swagger
        yield c
        
    Base.metadata.drop_all(bind=engine) #удаляет все таблитцы