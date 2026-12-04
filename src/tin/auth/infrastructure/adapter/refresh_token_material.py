import hashlib
import hmac
import secrets

class SecureRefreshTokenGenerator:
    def generate(self) -> str:
        return secrets.token_urlsafe(64)



class HmacRefreshTokenHasher:
    def __init__(self, key: str) -> None:
        self._key = key.encode("utf-8")

    def hash(self, raw_token: str) -> str:
        return hmac.new(self._key, raw_token.encode("utf-8"), hashlib.sha256).hexdigest()
