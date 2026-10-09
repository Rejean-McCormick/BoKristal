"""Detached Ed25519 demo signing, subject to *external* publisher-key trust.

IMPORTANT: Ed25519 authenticates distribution bytes, not scientific truth.
Production signing and revocation need a reviewed publisher PKI and threshold controls.
"""
from __future__ import annotations
import base64
import hashlib
import json
from pathlib import Path


def _deps():
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
        from cryptography.hazmat.primitives import serialization
        return Ed25519PrivateKey, Ed25519PublicKey, serialization
    except ImportError as e:
        raise RuntimeError("Install optional package: pip install '.[security]'") from e


def keygen(private: Path, public: Path) -> None:
    Ed25519PrivateKey, _, serialization = _deps()
    if private.exists() or public.exists(): raise FileExistsError("Refusing to overwrite a signing key")
    key = Ed25519PrivateKey.generate()
    private.parent.mkdir(parents=True, exist_ok=True)
    with private.open("xb") as f:
        f.write(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    private.chmod(0o600)
    with public.open("xb") as f:
        f.write(key.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo))


def sign(bundle: Path, private: Path, signature_file: Path) -> None:
    Ed25519PrivateKey, _, serialization = _deps()
    if not bundle.is_file(): raise ValueError("Sign only sealed .bkz bundles")
    key = serialization.load_pem_private_key(private.read_bytes(), password=None)
    if not isinstance(key, Ed25519PrivateKey): raise ValueError("Expected Ed25519 key")
    digest = hashlib.sha256(bundle.read_bytes()).digest()
    signed = b"bokristal/bundle/1\x00" + digest
    record = {"profile":"bokristal.signature/ed25519/1", "bundle_sha256":digest.hex(),
              "signature":base64.b64encode(key.sign(signed)).decode("ascii")}
    signature_file.write_text(json.dumps(record, sort_keys=True, indent=2)+"\n", encoding="utf-8")


def verify(bundle: Path, signature_file: Path, trusted_public: Path) -> bool:
    _, Ed25519PublicKey, serialization = _deps()
    try:
        record = json.loads(signature_file.read_text("utf-8"))
        if record.get("profile") != "bokristal.signature/ed25519/1": return False
        digest = hashlib.sha256(bundle.read_bytes()).digest()
        if record.get("bundle_sha256") != digest.hex(): return False
        key = serialization.load_pem_public_key(trusted_public.read_bytes())
        if not isinstance(key, Ed25519PublicKey): return False
        key.verify(base64.b64decode(record["signature"], validate=True), b"bokristal/bundle/1\x00"+digest)
        return True
    except (ValueError, KeyError, OSError, TypeError, Exception):
        # False includes invalid signature and corrupt signature data.
        return False
