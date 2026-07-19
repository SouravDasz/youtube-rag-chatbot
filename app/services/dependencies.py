from fastapi import Cookie, HTTPException
from app.utils.jwt_token import verify_token

def get_current_user(access_token: str | None = Cookie(default=None)):

    if access_token is None:
        raise HTTPException(
            status_code=303,
            headers={"Location": "/account/signin"}
        )

    payload = verify_token(access_token)

    if payload is None:
        raise HTTPException(
            status_code=303,
            headers={"Location": "/account/signin"}
        )

    return payload