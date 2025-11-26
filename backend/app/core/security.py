from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer(auto_error=False)


async def verify_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    if not credentials:
        return None
    
    # Basic token verification - extend for production
    token = credentials.credentials
    if not token:
        raise HTTPException(status_code=401, detail="Invalid authentication")
    
    return {"user_id": "default_user"}

