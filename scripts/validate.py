"""Validate data/checklists/*.yml against data/sources.yml.

Checks: required fields, unique and sequential item IDs, valid priority, every
source key exists, no unused source, no colloquial Portuguese contractions.
Optional: --links checks that every source URL answers (HTTP status < 400).

Usage:
    python scripts/validate.py
    python scripts/validate.py --links
"""
import re
import sys
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PRIOS = {"obrigatorio", "recomendado", "opcional"}
FIELDS = ("id", "etapa", "item", "prioridade", "porque", "fontes")
CONTRACTIONS = re.compile(r"\b(pra|pras|pro|pros|num|numa|nuns|numas|dum|duma)\b", re.I)


def main():
    errors = []
    sources = yaml.safe_load((DATA / "sources.yml").read_text(encoding="utf-8"))
    for key, s in sources.items():
        for f in ("titulo", "url", "conferida_em"):
            if not s.get(f):
                errors.append(f"sources.yml: {key} sem {f}")
    used, list_ids = set(), set()
    for path in sorted((DATA / "checklists").glob("*.yml")):
        cl = yaml.safe_load(path.read_text(encoding="utf-8"))
        name = path.name
        for f in ("id", "slug", "titulo", "introducao", "itens"):
            if not cl.get(f):
                errors.append(f"{name}: falta {f}")
        if cl.get("slug") != path.stem:
            errors.append(f"{name}: slug diferente do nome do arquivo")
        if cl.get("id") in list_ids:
            errors.append(f"{name}: id de checklist repetido {cl.get('id')}")
        list_ids.add(cl.get("id"))
        for n, it in enumerate(cl.get("itens", []), 1):
            expected = f"{cl['id']}-{n:02d}"
            for f in FIELDS:
                if f not in it:
                    errors.append(f"{name}: item {n} sem {f}")
            if it.get("id") != expected:
                errors.append(f"{name}: item {n} com id {it.get('id')}, esperado {expected}")
            if it.get("prioridade") not in PRIOS:
                errors.append(f"{it.get('id')}: prioridade inválida {it.get('prioridade')}")
            for k in it.get("fontes", []):
                used.add(k)
                if k not in sources:
                    errors.append(f"{it.get('id')}: fonte {k} não existe em sources.yml")
            for f in ("etapa", "item", "porque"):
                m = CONTRACTIONS.search(str(it.get(f, "")))
                if m:
                    errors.append(f"{it.get('id')}: contração coloquial '{m.group(0)}' em {f}")
    for k in sorted(set(sources) - used):
        errors.append(f"sources.yml: fonte {k} não é usada por nenhum item")
    if "--links" in sys.argv:
        for key, s in sources.items():
            req = urllib.request.Request(s["url"], method="GET",
                                         headers={"User-Agent": "website-seo-geo-checklists link check"})
            try:
                with urllib.request.urlopen(req, timeout=20) as r:
                    if r.status >= 400:
                        errors.append(f"link {key}: HTTP {r.status}")
            except Exception as e:  # noqa: BLE001
                errors.append(f"link {key}: {e}")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print(f"OK: {len(list_ids)} checklists, {len(used)} sources.")


if __name__ == "__main__":
    main()
