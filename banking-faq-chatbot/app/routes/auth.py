from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

@router.post('/token', response_model=TokenResponse)
async def create_token(username: str, password: str):
    if username != 'admin' or password != 'admin':
        raise HTTPException(status_code=401, detail='Invalid credentials')
    return {'access_token': 'fake-jwt-token', 'token_type': 'bearer'}
