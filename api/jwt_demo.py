import jwt
import datetime

SECRET_KEY = "my_super_secrt_key"

def create_token(user_id):
    payload = {
        "user_id": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def verify_token(token):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return "Token expired!"
    except jwt.InvalidTokenError:
        return "Invalid token!"

if __name__ == "__main__":
    token = create_token(42)
    print(f"Token: {token}\n")
    
    result = verify_token(token)
    print(f"Verified: {result}")