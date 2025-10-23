from fastapi import Request, HTTPException
import jwt
from utils.jwt_utils import JWT_SECRET_KEY, ALGORITHM
from utils.jwt_utils import verify_access_token

async def jwt_auth_middleware(request: Request, call_next):
    if request.url.path.startswith("/auth"):
        return await call_next(request)
    
    token = request.headers.get("Authorization")
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid token")
    
    try:
        # payload = jwt.decode(token.split(" ")[1], str(JWT_SECRET_KEY), algorithms=[ALGORITHM])
        payload = verify_access_token(token=token.split(" ")[1])
        request.state.user_id = payload
        print(payload)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    response = await call_next(request)
    return response