import jwt
from datetime import datetime, timedelta, timezone

# Cấu hình JWT (JSON Web Token)
SECRET_KEY = "your-super-secret-key-for-jwt-do-not-share" # Khóa bí mật dùng để ký token
ALGORITHM = "HS256" # Thuật toán mã hóa
# ACCESS_TOKEN_EXPIRE_MINUTES = 60 # Thời gian sống của token (ví dụ: 60 phút)

def create_access_token(data: dict, expires_minutes: int) -> str:
    """
    Tạo Access Token (JWT) dựa trên thông tin payload (data) được truyền vào.
    """
    to_encode = data.copy()
    
    # Tính toán thời gian hết hạn (expiration time)
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)    
    to_encode.update({"exp": expire})
    
    # Ký và tạo token chuỗi token bằng thư viện PyJWT
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt


def decode_access_token(token: str) -> dict | None:
    """
    Giải mã JWT Token và kiểm tra tính hợp lệ.
    """
    try:
        # PyJWT tự động xác thực chữ ký và kiểm tra thời gian hết hạn ('exp')
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        print("Lỗi: Token đã hết hạn (Expired).")
        return None
    except jwt.InvalidTokenError:
        print("Lỗi: Token không hợp lệ hoặc đã bị chỉnh sửa.")
        return None


token = create_access_token(
    data={
        "sub": "student01@gmail.com",
        "user_id": 1,
        "role": "student"
    },
    expires_minutes=30
)

print(token)
print(decode_access_token(token))
