from typing import Protocol


class RefreshTokenGenerator(Protocol):
    def generate(self) -> str: ...


class RefreshTokenHasher(Protocol):
    def hash(self, raw_token: str) -> str: ...
