from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4


@dataclass
class RefreshToken:
    id: UUID
    auth_id: UUID
    token_hash: str
    expires_at: datetime
    device_id: str
    user_agent: str | None
    ip_address: str | None
    revoked_at: datetime | None = None
    last_used_at: datetime | None = None

    @classmethod
    def create_new(
        cls, auth_id: UUID, token_hash: str, expires_at: datetime, device_id: str,
        user_agent: str | None, ip_address: str | None,
    ) -> RefreshToken:
        return cls(uuid4(), auth_id, token_hash, expires_at, device_id, user_agent, ip_address)

    @property
    def is_revoked(self) -> bool:
        return self.revoked_at is not None

    def is_active(self, now: datetime) -> bool:
        return not self.is_revoked and now < self.expires_at

    def revoke(self, now: datetime) -> None:
        if self.revoked_at is None:
            self.revoked_at = now

    def mark_used(self, now: datetime) -> None:
        self.last_used_at = now
