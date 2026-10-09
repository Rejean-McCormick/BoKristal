"""Portable offline BoKristal demo: deterministic JSONL, immutable bundles, integrity.

This module defines a BoKristal *distribution projection* for demonstrating a product.
It does NOT implement Kristal v6/v9 canonical commitments or KQP conformance.
"""
from __future__ import annotations
import hashlib
import json
import os
import re
import sqlite3
import tempfile
import zipfile
from pathlib import Path
from typing import Any

PROFILE = "bokristal.exchange/demo-1"
MAX_BUNDLE_ENTRY = 256 * 1024 * 1024
MAX_BUNDLE_TOTAL = 1 * 1024 * 1024 * 1024
MAX_FILES = 50
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ID = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9_.:/-]{0,199}$")

class PackError(ValueError):
    pass


def canonical(value: Any) -> bytes:
    # Deterministic demo serialization; NOT JCS nor a Kristal logical commitment.
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _validated_record(r: dict[str, Any]) -> None:
    if not isinstance(r, dict): raise PackError("Record must be an object")
    if not isinstance(r.get("id"), str) or not ID.fullmatch(r["id"]): raise PackError("Invalid record id")
    if not isinstance(r.get("subject"), str) or not ID.fullmatch(r["subject"]): raise PackError("Invalid subject")
    if not isinstance(r.get("predicate"), str) or not ID.fullmatch(r["predicate"]): raise PackError("Invalid predicate")
    if not isinstance(r.get("text"), str) or not r["text"].strip(): raise PackError("Missing readable text")
    if not isinstance(r.get("sources"), list) or not all(isinstance(x, str) and x for x in r["sources"]): raise PackError("Sources must be list of strings")
    if not isinstance(r.get("review"), dict) or r["review"].get("status") not in ("unreviewed", "automated", "human_reviewed", "expert_reviewed"): raise PackError("Explicit review status required")
    if r.get("uncertainty") not in ("unknown", "low", "medium", "high", "not_applicable"): raise PackError("Explicit uncertainty required")
    if r.get("object") is not None and (not isinstance(r["object"], str) or not ID.fullmatch(r["object"])): raise PackError("Bad object id")
    if not isinstance(r.get("license"), str) or not r["license"]: raise PackError("Content license required")


def build(source: Path, destination: Path) -> dict:
    """Build directory or zip from a local JSON input with {metadata, records}.

    Source input is editorial input, not a Kristal canonical export.
    """
    doc = json.loads(source.read_text("utf-8"))
    meta = doc["metadata"]
    records = doc["records"]
    if not isinstance(meta, dict) or not isinstance(records, list): raise PackError("Bad input document")
    for key in ("id", "title", "edition", "publisher", "license", "description"):
        if not isinstance(meta.get(key), str) or not meta[key].strip(): raise PackError(f"Missing metadata {key}")
    if not ID.fullmatch(meta["id"]): raise PackError("Bad pack identifier")
    seen = set()
    for r in records:
        _validated_record(r)
        if r["id"] in seen: raise PackError(f"Duplicate id: {r['id']}")
        seen.add(r["id"])
    rows = sorted(records, key=lambda r: r["id"])
    data = b"".join(canonical(row) for row in rows)
    manifest = {
        "format": PROFILE,
        "id": meta["id"], "title": meta["title"], "edition": meta["edition"],
        "publisher": meta["publisher"], "license": meta["license"],
        "description": meta["description"], "distribution_mode": meta.get("distribution_mode", "public"),
        "record_count": len(rows), "records_sha256": sha256(data),
        "review_notice": "Review labels are publisher assertions, not independent certification.",
        "logical_commitment": None,
        "kristal_reference": meta.get("kristal_reference"),
    }
    manbytes = canonical(manifest)
    # Rebuild index on install: never trust shipped SQLite files.
    if destination.suffix == ".bkz":
        destination.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
            for name, payload in (("manifest.json", manbytes), ("records.jsonl", data)):
                zi = zipfile.ZipInfo(name, date_time=(1980,1,1,0,0,0))
                zi.compress_type = zipfile.ZIP_DEFLATED
                zi.external_attr = 0o644 << 16
                z.writestr(zi, payload)
    else:
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "manifest.json").write_bytes(manbytes)
        (destination / "records.jsonl").write_bytes(data)
    return manifest


def read_pack(path: Path) -> tuple[dict, list[dict]]:
    """Fail closed on malformed paths, zip bombs, duplicate entries, mismatched hashes."""
    if path.is_dir():
        manfile = path / "manifest.json"
        datafile = path / "records.jsonl"
        if manfile.is_symlink() or datafile.is_symlink(): raise PackError("Symlinked pack data not accepted")
        if not manfile.is_file() or not datafile.is_file(): raise PackError("Incomplete directory")
        if datafile.stat().st_size > MAX_BUNDLE_ENTRY: raise PackError("Pack too large")
        mb = manfile.read_bytes(); db = datafile.read_bytes()
    else:
        with zipfile.ZipFile(path) as z:
            entries = z.infolist()
            if len(entries) > MAX_FILES: raise PackError("Too many zip entries")
            names = [i.filename for i in entries]
            if sorted(names) != ["manifest.json", "records.jsonl"]: raise PackError("Only exact manifest and records entries allowed")
            if sum(i.file_size for i in entries) > MAX_BUNDLE_TOTAL or any(i.file_size > MAX_BUNDLE_ENTRY for i in entries): raise PackError("Oversized zip")
            if any(i.compress_size and i.file_size / max(i.compress_size, 1) > 150 for i in entries): raise PackError("Suspicious compression ratio")
            mb = z.read("manifest.json"); db = z.read("records.jsonl")
    try:
        manifest = json.loads(mb)
        records = [json.loads(line) for line in db.splitlines() if line]
    except (json.JSONDecodeError, UnicodeDecodeError) as e: raise PackError("Malformed JSON") from e
    if manifest.get("format") != PROFILE: raise PackError("Unsupported format")
    if not HEX64.fullmatch(str(manifest.get("records_sha256", ""))): raise PackError("Invalid checksum")
    if sha256(db) != manifest["records_sha256"]: raise PackError("Content checksum mismatch")
    if manifest.get("record_count") != len(records): raise PackError("Record count mismatch")
    for r in records: _validated_record(r)
    if [r["id"] for r in records] != sorted(set(r["id"] for r in records)): raise PackError("Records not unique and sorted")
    if db != b"".join(canonical(row) for row in records): raise PackError("Records are not deterministically serialized")
    if mb != canonical(manifest): raise PackError("Manifest is not deterministically serialized")
    return manifest, records


def index_pack(path: Path, db_path: Path) -> None:
    manifest, records = read_pack(path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists(): db_path.unlink()
    con = sqlite3.connect(str(db_path))
    try:
        con.execute("PRAGMA journal_mode=DELETE")
        con.execute("CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
        con.execute("CREATE TABLE assertions (id TEXT PRIMARY KEY, subject TEXT NOT NULL, predicate TEXT NOT NULL, object TEXT, text TEXT NOT NULL, json TEXT NOT NULL)")
        con.execute("CREATE INDEX by_subject ON assertions(subject)")
        con.execute("CREATE INDEX by_predicate ON assertions(predicate)")
        con.execute("CREATE INDEX by_object ON assertions(object)")
        con.execute("CREATE VIRTUAL TABLE search USING fts5(id UNINDEXED, text, tokenize='unicode61')")
        con.execute("INSERT INTO meta VALUES (?,?)", ("records_sha256", manifest["records_sha256"]))
        for r in records:
            con.execute("INSERT INTO assertions VALUES (?,?,?,?,?,?)", (r["id"], r["subject"], r["predicate"], r.get("object"), r["text"], canonical(r).decode()))
            con.execute("INSERT INTO search (id,text) VALUES (?,?)", (r["id"],r["text"]))
        con.commit()
    finally: con.close()


def query(packs: list[Path], *, term: str = "", subject: str = "", predicate: str = "", limit: int = 20) -> dict:
    """Explicit partial status for unavailable packs, offline exact/lexical search.

    NO semantic graph joins, confidence aggregation or KQP conformance implied.
    """
    if not 1 <= limit <= 1000: raise PackError("Limit out of bounds")
    if len(term) > 200 or len(subject) > 200 or len(predicate) > 200: raise PackError("Query too long")
    out, missing, sources = [], [], []
    for p in packs:
        try: man, rows = read_pack(p)
        except (OSError, zipfile.BadZipFile, PackError, ValueError) as e:
            missing.append({"path":str(p), "error":type(e).__name__}); continue
        sources.append({"pack_id":man["id"],"records_sha256":man["records_sha256"]})
        for r in rows:
            if subject and r["subject"] != subject: continue
            if predicate and r["predicate"] != predicate: continue
            if term and term.casefold() not in r["text"].casefold(): continue
            out.append({"pack":man["id"], "record":r})
    out.sort(key=lambda x: (x["pack"], x["record"]["id"]))
    more = len(out) > limit
    return {
        "protocol": "bokristal.demo-query/1", "status": "partial" if missing or more else "complete",
        "coverage": {"available":sources,"missing":missing},
        "results":out[:limit], "truncated":more,
        "limits": {"max_items":limit}, "notice": "Demo lexical match only; no inference or exhaustive source coverage claim."
    }
