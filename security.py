from datetime import datetime, timedelta, timezone
from jose import jwt
from passlib.context import CryptContext

SECRET_KEY = "my-mega-secret-key" #ключ
ALGORITHM = "HS256" #алгоритм
ACCESS_TOKEN_EXPIRE_MINUTES = 30 #время длительности токена


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") #контекст для хэширования паролей, использует bcrypt и может автоматически пересобать хэш при смене schemes

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password) #превращает пароль в хэш

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password) #берёт хэш пароля из бд, и пароль пользователя и сравнивает пароль + соль с хэшем из бд

def create_access_token(data: dict) -> str:
    #создаёт JWT токен с данными юзера
    to_encode = data.copy() #копия данных
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES) #вычисляет сколько живет токен, берет время пр UTC и добавляет ACCESS_TOKEN_EXPIRE_MINUTES (30 минут)
    to_encode.update({"exp": expire}) #добавляет в словарь строку exp, в ней записано то до скольки живет токен
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM) #кодирует данные пользователя + ключ + алгоритм и превращает все в строку
    return encoded_jwt