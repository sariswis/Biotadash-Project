from datetime import timedelta
from fastapi import APIRouter, HTTPException, status, Response, Request
from .auth.jwt_handler import create_access_token, verify_token
from .auth.models import LoginRequest, LoginResponse, UserCreate
from services import user_service, env_variables_service

router = APIRouter(
    prefix="/users",
    tags=["users"],
)

@router.get("/roles", response_model=list[str])
def get_all_available_roles() -> list[str]:
    """
    Get all available user roles.
    """
    return user_service.get_all_available_roles()

@router.post("/sign-up")
def sign_up(data: UserCreate):
    """
    Endpoint for user registration.
    This endpoint allows new users to create an account.
    It requires a username, password, and role.
    """
    try:
        user_service.create_user(
            username=data.username,
            role=data.role,
            password=data.password
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    return {"message": "User created successfully"}

@router.post("/login", response_model=LoginResponse)
def log_in(data: LoginRequest, response: Response):
    """
    Endpoint for user login.
    This endpoint authenticates the user and returns a JWT token.
    The token is set as an HTTP-only cookie for security.
    """
    user = user_service.authenticate_user(data.username, data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create JWT
    expire_minutes = env_variables_service.get_access_token_expire_minutes()
    expires_delta = timedelta(minutes=expire_minutes)
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=expires_delta
    )

    # Set HTTP-only cookie
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=True,
        samesite="none",         
        max_age=expire_minutes * 60, # in seconds
    )

    return LoginResponse(
        username=user.username,
        access_token=access_token,
        token_type="bearer"
    )

@router.post("/logout")
def log_out(response: Response):
    """
    Endpoint for user logout.
    Deletes the access cookie.
    """
    response.delete_cookie("access_token")
    return {"message": "Successfully logged out"}

@router.post("/refresh-token", response_model=LoginResponse)
def refresh_token(request: Request, response: Response):
    """
    Reads the JWT from the cookie, verifies it and issues a new one.
    """
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No token cookie found"
        )

    # Verify and extract user
    try:
        payload = verify_token(token)
    except HTTPException as e:
        # Token expired or invalid
        raise

    username = payload.get("sub")
    if username is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Malformed token payload"
        )

    user = user_service.find_by_username(username)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    # Create new JWT
    expire_minutes = env_variables_service.get_access_token_expire_minutes()
    expires_delta = timedelta(minutes=expire_minutes)
    new_token = create_access_token(
        data={"sub": user.username},
        expires_delta=expires_delta
    )

    # Overwrite cookie
    response.set_cookie(
        key="access_token",
        value=new_token,
        httponly=True,
        secure=True,
        samesite="none",
        max_age=expire_minutes * 60, # in seconds
    )

    return LoginResponse(
        username=user.username,
        access_token=new_token,
        token_type="bearer"
    )