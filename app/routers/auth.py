from urllib.parse import parse_qs

from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import TokenResponse, UserResponse
from ..security import verify_password, create_access_token, get_current_user

router = APIRouter(tags=["Autenticación"])


@router.post("/login", response_model=TokenResponse)
async def login(request: Request, db: Session = Depends(get_db)):
    content_type = request.headers.get("content-type", "")

    if "application/x-www-form-urlencoded" in content_type:
        form_data = parse_qs((await request.body()).decode())
        username = form_data.get("username", [None])[0]
        password = form_data.get("password", [None])[0]
    else:
        try:
            data = await request.json()
            username = data.get("username")
            password = data.get("password")
        except Exception:
            username = password = None

    if not username or not password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Debes proporcionar usuario y contraseña",
        )

    user = db.query(User).filter(User.username == username).first()

    if user is None or not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
        )

    return TokenResponse(access_token=create_access_token(user.id))


@router.get("/credenciales", response_model=UserResponse)
def user_info(current_user: User = Depends(get_current_user)):
    return current_user