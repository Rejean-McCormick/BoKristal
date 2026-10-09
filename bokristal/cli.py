"""BoKristal demo CLI. Use --help for exact available commands."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .core import build, read_pack, query, index_pack, PackError
from .security import keygen, sign, verify
from .server import serve


def main(argv=None):
    parser = argparse.ArgumentParser(prog="bok",description="BoKristal experimental distribution toolkit")
    sub = parser.add_subparsers(dest="action",required=True)
    b = sub.add_parser("build",help="build immutable bundle from editorial JSON")
    b.add_argument("source",type=Path); b.add_argument("output",type=Path)
    i = sub.add_parser("inspect",help="verify hashes and show manifest")
    i.add_argument("pack",type=Path)
    v = sub.add_parser("verify",help="validate bundle integrity [NOT publisher authenticity]")
    v.add_argument("pack",type=Path)
    s = sub.add_parser("search",help="search multiple packs without merging their authorities")
    s.add_argument("packs",nargs="+",type=Path); s.add_argument("--term",default="")
    s.add_argument("--subject",default=""); s.add_argument("--predicate",default="")
    s.add_argument("--limit",type=int,default=20)
    x = sub.add_parser("index",help="rebuild optional local SQLite FTS index")
    x.add_argument("pack",type=Path);x.add_argument("database",type=Path)
    k = sub.add_parser("keygen",help="generate demo Ed25519 publisher keys")
    k.add_argument("private",type=Path);k.add_argument("public",type=Path)
    sg = sub.add_parser("sign",help="create detached signed bundle digest")
    sg.add_argument("bundle",type=Path); sg.add_argument("private",type=Path); sg.add_argument("signature",type=Path)
    sv = sub.add_parser("verify-signature",help="check signature using out-of-band TRUSTED public key")
    sv.add_argument("bundle",type=Path);sv.add_argument("signature",type=Path);sv.add_argument("trusted_public",type=Path)
    se = sub.add_parser("serve",help="run LOCAL ONLY read-only unauthenticated demo endpoint")
    se.add_argument("packs",nargs="+",type=Path);se.add_argument("--port",type=int,default=8765)
    args = parser.parse_args(argv)
    try:
        if args.action == "build": result=build(args.source,args.output)
        elif args.action == "inspect": result=read_pack(args.pack)[0]
        elif args.action == "verify":
            man,records=read_pack(args.pack)
            result={"integrity":"ok","record_count":len(records),"pack_id":man["id"],"publisher_authenticity":"not_checked"}
        elif args.action == "search": result=query(args.packs,term=args.term,subject=args.subject,predicate=args.predicate,limit=args.limit)
        elif args.action == "index": index_pack(args.pack,args.database);result={"index":"rebuilt","database":str(args.database)}
        elif args.action == "keygen": keygen(args.private,args.public);result={"key_pair":"generated","private":"SECRET: protect and never commit"}
        elif args.action == "sign": sign(args.bundle,args.private,args.signature);result={"signature_file":str(args.signature)}
        elif args.action == "verify-signature":
            ok=verify(args.bundle,args.signature,args.trusted_public)
            result={"signature": "valid_using_supplied_trusted_key" if ok else "invalid"}
            if not ok: print(json.dumps(result),file=sys.stderr);return 2
        elif args.action == "serve": serve(args.packs,port=args.port);return 0
        print(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True));return 0
    except (OSError, ValueError, KeyError, PackError, RuntimeError) as e:
        print(f"bok error: {e}",file=sys.stderr);return 2

if __name__ == "__main__": raise SystemExit(main())
