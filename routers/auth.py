from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from models import User as UserDB
from schemas import UserCreate, UserResponse, Token
from security import get_password_hash, verify_password, create_access_token

router = APIRouter(prefix='/auth', tags=['Authentication'])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login') #tokenUrl='/auth/login' - указывает адрес куда клиент должен отправить запрос для получения токена
#oauth2_scheme - объект который используется в Depends(oauth2_scheme), когда fastapi видит его, он проверяет заголовок Authorization в запросе, ожидает Bearer токен, если заголовка нет или он неправильный - вернет 401, если все ок - извлекает токен и передает в функцию (token)

#registration endpoint
@router.post('/register', response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
     db_user = db.query(UserDB).filter(UserDB.username == user.username).first()
     if db_user:
         raise HTTPException(status_code=400, detail='username занят')
     
     hashed_pw = get_password_hash(user.password)
     new_user = UserDB(username=user.username, hashed_password=hashed_pw)
     
     db.add(new_user)
     db.commit()
     db.refresh(new_user)
     
     return new_user
 
@router.post('/login', response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = db.query(UserDB).filter(UserDB.username == form_data.username).first()
    
    if not db_user or not verify_password(form_data.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='неверный логин или пароль',
            headers={'WWW-Authenticate': 'Bearer'}
        )
    
    access_token = create_access_token(data={'sub': db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}