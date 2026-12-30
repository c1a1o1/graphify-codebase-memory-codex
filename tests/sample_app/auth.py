from models import UserRecord

class AuthService:
    def verify_token(self, token: str) -> UserRecord:
        return UserRecord("u1", "dev@example.com")
