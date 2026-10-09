import json
from pathlib import Path
from bokristal.core import build, read_pack, query

ROOT=Path(__file__).resolve().parents[1]

def test_demo_schema(tmp_path):
    import jsonschema
    data=json.loads((ROOT/"examples/education/primary-plants.json").read_text())
    sch=json.loads((ROOT/"schemas/demo-editorial-input.schema.json").read_text())
    jsonschema.validate(data,sch)
    book=tmp_path/"book.bkz"; build(ROOT/"examples/education/primary-plants.json",book)
    man,_=read_pack(book)
    jsonschema.validate(man,json.loads((ROOT/"schemas/demo-manifest.schema.json").read_text()))
    ans=query([book],term="eau")
    jsonschema.validate(ans,json.loads((ROOT/"schemas/demo-query-response.schema.json").read_text()))
