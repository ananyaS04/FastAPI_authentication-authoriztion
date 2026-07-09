from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# -------------------------
# Password Functions
# -------------------------

def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
):
    return pwd_context.verify(
        plain_password,
        hashed_password
    )


# -------------------------
# Refresh Token Functions
# -------------------------

def hash_refresh_token(token: str):
    return pwd_context.hash(token)


def verify_refresh_token(
    plain_token: str,
    hashed_token: str
):
    return pwd_context.verify(
        plain_token,
        hashed_token
    )