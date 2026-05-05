import csv
import json
from pathlib import Path
from pydantic import BaseModel


def ensure_dir(p):
    p = Path(p)
    p.mkdir(parents=True, exist_ok=True)
    return p


def dump_json(path, obj):
    if isinstance(obj, BaseModel):
        payload = obj.model_dump(mode='json')
    elif isinstance(obj, list):
        payload = [x.model_dump(mode='json') if isinstance(x, BaseModel) else x for x in obj]
    else:
        payload = obj
    Path(path).write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')


def load_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def dump_csv(path, rows):
    payload = [x.model_dump(mode='json') if isinstance(x, BaseModel) else x for x in rows]
    with Path(path).open('w', newline='', encoding='utf-8') as f:
        if not payload:
            return
        wr = csv.DictWriter(f, fieldnames=list(payload[0].keys()))
        wr.writeheader()
        wr.writerows(payload)
