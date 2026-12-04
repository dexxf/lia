from tin.auth.domain.entity.refresh_token import RefreshToken
from tin.auth.infrastructure.persistence.entity.refresh_token_entity import RefreshTokenEntity


class RefreshTokenMapper:
    @staticmethod
    def to_entity(token: RefreshToken) -> RefreshTokenEntity:
        return RefreshTokenEntity(
            id=token.id, auth_id=token.auth_id, token_hash=token.token_hash,
            expires_at=token.expires_at, device_id=token.device_id,
            user_agent=token.user_agent, ip_address=token.ip_address,
            revoked_at=token.revoked_at, last_used_at=token.last_used_at,
        )

    @staticmethod
    def to_domain(entity: RefreshTokenEntity) -> RefreshToken:
        return RefreshToken(
            id=entity.id, auth_id=entity.auth_id, token_hash=entity.token_hash,
            expires_at=entity.expires_at, device_id=entity.device_id,
            user_agent=entity.user_agent, ip_address=entity.ip_address,
            revoked_at=entity.revoked_at, last_used_at=entity.last_used_at,
        )
