import pytest
from pathlib import Path
from bokristal.core import build
from bokristal.security import keygen,sign,verify
ROOT=Path(__file__).resolve().parents[1]


def test_detached_authentication(tmp_path):
    pytest.importorskip("cryptography")
    pack=tmp_path/"book.bkz"
    build(ROOT/"examples/education/primary-plants.json",pack)
    priv=tmp_path/"private.pem";pub=tmp_path/"trusted.pub.pem"
    keygen(priv,pub)
    sig=tmp_path/"book.sig.json";sign(pack,priv,sig)
    assert verify(pack,sig,pub)
    pack.write_bytes(pack.read_bytes()+b"\n")
    assert not verify(pack,sig,pub)
