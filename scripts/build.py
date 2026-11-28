"""Generate every published format from data/checklists/*.yml and data/sources.yml.

Outputs: checklists/pt-BR/*.md, checklists/pt-BR/README.md, csv/pt-BR/*.csv,
json/checklists.pt-BR.json, .github/ISSUE_TEMPLATE/*.yml and docs/index.html.

Usage:
    python scripts/build.py           write the files
    python scripts/build.py --check   exit 1 if any generated file is out of date
"""
import csv
import io
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PRIO = {"obrigatorio": "Obrigatório", "recomendado": "Recomendado", "opcional": "Opcional"}
REPO_URL = "https://github.com/LucasFerrazSEO/website-seo-geo-checklists"


def load():
    sources = yaml.safe_load((DATA / "sources.yml").read_text(encoding="utf-8"))
    lists = [yaml.safe_load(p.read_text(encoding="utf-8"))
             for p in sorted((DATA / "checklists").glob("*.yml"))]
    return lists, sources


def sentence(text):
    text = text.strip()
    return text if text.endswith((".", "?", "!")) else text + "."


def cap(text):
    return text[:1].upper() + text[1:]


def markdown(cl, sources):
    out = [f"# {cl['titulo']}", "",
           f"{cl['introducao']}", "",
           f"Arquivo gerado a partir de `data/checklists/{cl['slug']}.yml`. "
           "Corrija o YAML, não este arquivo.", "",
           "Prioridades: **Obrigatório** (sem ele o site corre risco direto), "
           "**Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).", ""]
    stage = None
    for it in cl["itens"]:
        if it["etapa"] != stage:
            stage = it["etapa"]
            out += [f"## {stage}", ""]
        out.append(f"- [ ] **{it['id']} · {PRIO[it['prioridade']]}.** {sentence(it['item'])}\\")
        out.append(f"  Por quê: {sentence(cap(it['porque']))}\\")
        if it["fontes"]:
            links = " · ".join(f"[{sources[k]['titulo']}]({sources[k]['url']})" for k in it["fontes"])
            out.append(f"  Fonte: {links}")
        else:
            out.append("  Fonte: boa prática, sem documentação oficial específica.")
        out.append("")
    out += ["---", "",
            f"Parte de [website-seo-geo-checklists]({REPO_URL}). "
            "Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).", ""]
    return "\n".join(out)


def index_md(lists):
    out = ["# Checklists (pt-BR)", "",
           "| # | Checklist | Itens | Obrigatórios |", "|---|---|---:|---:|"]
    for n, cl in enumerate(lists, 1):
        ob = sum(1 for i in cl["itens"] if i["prioridade"] == "obrigatorio")
        out.append(f"| {n:02d} | [{cl['titulo']}]({cl['slug']}.md) | {len(cl['itens'])} | {ob} |")
    total = sum(len(c["itens"]) for c in lists)
    out += ["", f"{len(lists)} checklists, {total} itens.", ""]
    return "\n".join(out)


def csv_text(cl, sources):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "etapa", "item", "prioridade", "porque", "fontes", "status"])
    for it in cl["itens"]:
        urls = " ".join(sources[k]["url"] for k in it["fontes"])
        w.writerow([it["id"], it["etapa"], sentence(it["item"]), it["prioridade"],
                    sentence(cap(it["porque"])), urls, "Não iniciada"])
    return buf.getvalue()


def json_text(lists, sources):
    doc = {"versao": (ROOT / "VERSION").read_text(encoding="utf-8").strip(), "idioma": "pt-BR",
           "licenca": "CC-BY-4.0", "fontes": sources, "checklists": lists}
    return json.dumps(doc, ensure_ascii=False, indent=1) + "\n"


def issue_form(n, cl):
    body = [{"type": "markdown", "attributes": {"value": (
        f"{cl['introducao']}\n\nMarque cada item quando estiver feito. O porquê e a fonte de cada "
        f"item estão em [checklists/pt-BR/{cl['slug']}.md]({REPO_URL}/blob/main/checklists/pt-BR/{cl['slug']}.md).")}},
        {"type": "input", "id": "site", "attributes": {"label": "Site", "placeholder": "https://exemplo.com.br"}}]
    stages = []
    for it in cl["itens"]:
        if not stages or stages[-1][0] != it["etapa"]:
            stages.append((it["etapa"], []))
        stages[-1][1].append(it)
    for k, (stage, items) in enumerate(stages, 1):
        body.append({"type": "checkboxes", "id": f"etapa-{k}", "attributes": {
            "label": stage,
            "options": [{"label": f"{i['id']} · {PRIO[i['prioridade']]}. {sentence(i['item'])}"} for i in items]}})
    form = {"name": f"{n:02d} · {cl['titulo']}", "description": cl["introducao"][:200],
            "title": f"[{cl['id']}] {cl['titulo']}: ", "labels": ["checklist"], "body": body}
    return yaml.safe_dump(form, allow_unicode=True, sort_keys=False, width=120)


def docs_html(lists, sources):
    tpl = (ROOT / "scripts" / "page-template.html").read_text(encoding="utf-8")
    payload = json.dumps({"fontes": sources, "checklists": lists}, ensure_ascii=False)
    payload = payload.replace("</", "<\\/")
    return tpl.replace("/*DATA*/null", payload)


def outputs():
    lists, sources = load()
    files = {}
    for n, cl in enumerate(lists, 1):
        files[f"checklists/pt-BR/{cl['slug']}.md"] = markdown(cl, sources)
        files[f"csv/pt-BR/{cl['slug']}.csv"] = csv_text(cl, sources)
        files[f".github/ISSUE_TEMPLATE/{cl['slug']}.yml"] = issue_form(n, cl)
    files["checklists/pt-BR/README.md"] = index_md(lists)
    files["json/checklists.pt-BR.json"] = json_text(lists, sources)
    files["docs/index.html"] = docs_html(lists, sources)
    return files


def main():
    check = "--check" in sys.argv
    stale = []
    for rel, text in outputs().items():
        path = ROOT / rel
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(rel)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    if check:
        if stale:
            print("Out of date, run python scripts/build.py:\n  " + "\n  ".join(stale))
            sys.exit(1)
        print("Generated files are up to date.")
    else:
        print("Files written.")


if __name__ == "__main__":
    main()
