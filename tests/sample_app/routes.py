from auth import AuthService

def handle_me(token: str):
    return AuthService().verify_token(token)
