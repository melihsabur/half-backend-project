from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from project.core.security import decode_access_token

router = APIRouter()
oauth2_scheme =OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Token")
    return payload


@router.post("/admin/add-user")
def add_user(user_data: dict, current_user: dict = Depends(get_current_user)):
    return{"message": "user added", "by": current_user["sub"]}
