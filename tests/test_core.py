import json
import zipfile
from pathlib import Path
import pytest
from bokristal.core import build, read_pack, query, index_pack, PackError

ROOT = Path(__file__).resolve().parents[1]


def make(tmp_path, source="education/primary-plants.json"):
    f = tmp_path / "test.bkz"
    build(ROOT/"examples"/source,f)
    return f


def test_bundle_roundtrip_and_determinism(tmp_path):
    a=make(tmp_path)
    b=tmp_path/"same.bkz"
    build(ROOT/"examples/education/primary-plants.json",b)
    assert a.read_bytes()==b.read_bytes()
    man,records=read_pack(a)
    assert man["record_count"] == len(records) == 2
    assert man["logical_commitment"] is None


def test_search_cross_packs_and_partial(tmp_path):
    a=make(tmp_path)
    b=tmp_path/"science.bkz"
    build(ROOT/"examples/science/molecules.json",b)
    answer=query([a,b],subject="concept:photosynthesis")
    assert answer["status"]=="complete"
    assert len(answer["results"])==2
    missing=query([a,tmp_path/"missing.bkz"],term="not present")
    assert missing["status"]=="partial"
    assert len(missing["coverage"]["missing"])==1


def test_reject_corrupt_pack(tmp_path):
    a=make(tmp_path)
    with zipfile.ZipFile(a) as z:
        m=z.read("manifest.json")
    wrong=tmp_path/"wrong.bkz"
    with zipfile.ZipFile(wrong,"w") as z:
        z.writestr("manifest.json",m)
        z.writestr("records.jsonl",b"{}\n")
    with pytest.raises(PackError): read_pack(wrong)


def test_reject_traversal(tmp_path):
    a=tmp_path/"bad.bkz"
    with zipfile.ZipFile(a,"w") as z:
        z.writestr("../x",b"oops")
        z.writestr("manifest.json",b"{}")
        z.writestr("records.jsonl",b"{}")
    with pytest.raises(PackError): read_pack(a)


def test_index_rebuilt(tmp_path):
    a=make(tmp_path)
    db=tmp_path/"index.sqlite"
    index_pack(a,db)
    import sqlite3
    con=sqlite3.connect(db)
    assert con.execute("SELECT count(*) FROM assertions").fetchone()[0]==2
    assert con.execute("SELECT count(*) FROM search WHERE search MATCH 'photosynthèse'").fetchone()[0]==1
    con.close()


def test_duplicate_identity_rejected(tmp_path):
    doc=json.loads((ROOT/"examples/education/primary-plants.json").read_text())
    doc["records"].append(doc["records"][0]);path=tmp_path/"duplicate.json"
    path.write_text(json.dumps(doc))
    with pytest.raises(PackError): build(path,tmp_path/"out.bkz")
