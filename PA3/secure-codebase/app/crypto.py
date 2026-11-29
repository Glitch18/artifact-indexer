# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class Vault:
    """One versioned AES-256-GCM envelope; new random nonce per encryption."""
    def __init__(self, key_path):
        key = key_path.read_bytes()
        if len(key) != 32:
            raise ValueError("Encryption key must be exactly 32 random bytes")
        self.aead = AESGCM(key)

    def seal(self, data: bytes, context: str) -> bytes:
        nonce = os.urandom(12)
        return b"PA3\x01" + nonce + self.aead.encrypt(nonce, data, context.encode())

    def open(self, envelope: bytes, context: str) -> bytes:
        if len(envelope) < 32 or envelope[:4] != b"PA3\x01":
            raise ValueError("Invalid encrypted envelope")
        return self.aead.decrypt(envelope[4:16], envelope[16:], context.encode())
