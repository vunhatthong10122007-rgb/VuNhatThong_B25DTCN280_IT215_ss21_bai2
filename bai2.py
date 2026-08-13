from datetime import datetime, timedelta

import jwt

# khai báo cấu hình
SECRET_KEY = "qưertyuiopasdfgjklzxcvbnm"
ALGORITHM = "HS256"


def create_access_token(data: dict, expires_minutes: int) -> str:
    # có thể copy dữ liệu gốc để ko ảnh hưởng đến db
    payload = data.copy()

    # tính thời gian hết hạn (time + h hết hạn )
    expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
    payload.update({"exp": expire})

    # ký và tạo token
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise Exception("Token đã hết hạn")
    except jwt.InvalidTokenError:
        raise Exception("Token không hợp lệ")


token = create_access_token(
    data={"sub": "student01@gmail.com", "user_id": 1, "role": "student"},
    expires_minutes=30,
)

print(token)
print(decode_access_token(token))


# ba phần của jwt là header+payload+signature
# payload jwt ko được mã hoá để che  giấu dữ liệu
# signature có vai trò đảm bảo tính toàn vẹn và tính xác thực của dữ liệu
# người dùng tự sửa trường role trong payload thì sever sẽ thông báo lỗi và từ chối token
