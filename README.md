**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# website-seo-geo-checklists

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/actions/workflows/validate.yml)

Free, verifiable checklists for people who build and run websites, from
buying the domain to emergency maintenance. There are 20 checklists and 307
items. Every item can be marked as done or not done, has a priority
(required, recommended or optional), a one-line reason, and a link to the
primary documentation it relies on (Google Search Central, Cloudflare Docs,
OWASP, NIST, ICANN, CERT.br, W3C, WordPress, Brazilian law). An item with no
official documentation behind it is labeled as good practice.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

The checklists are written in **Brazilian Portuguese**, because several items
depend on Brazilian rules (Registro.br, INPI, LGPD, the consumer code). An
English version is planned.

## At a glance

| | |
|---|---|
| What it is | Verifiable website, SEO and GEO checklists |
| Who it is for | People who build and run websites |
| Problem it solves | Knowing what to check from buying the domain to emergency maintenance, with each item backed by primary documentation or labeled as good practice |
| What it includes | 20 checklists and 307 items with priority, one-line reason and primary source, in Markdown, CSV, JSON, GitHub issue forms and an interactive page |
| Requirements | None to use, Python with PyYAML only to build and validate |
| Content language | Brazilian Portuguese (English version planned) |
| Related surfaces | Google Search, Google Search Console, Google Analytics, AI assistants (GEO checklist) |
| Limitations | General checklists that do not replace an audit of a specific site, legal advice on the LGPD or incident response |
| License | Content CC BY 4.0, code MIT |
| Version | v1.0.0 |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable item IDs such as `DOM-07` |

## Contents

- [At a glance](#at-a-glance)
- [Checklists](#checklists)
- [How to use](#how-to-use)
- [Priorities](#priorities)
- [File formats](#file-formats)
- [Building and validating](#building-and-validating)
- [Related repositories](#related-repositories)
- [Limitations](#limitations)
- [Learn more](#learn-more)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Checklists

| # | Checklist (pt-BR file) | Topic | Items | Required |
|---|---|---|---:|---:|
| 01 | [Comprar domínio](checklists/pt-BR/01-dominio.md) | Buying a domain | 18 | 9 |
| 02 | [Contratar hospedagem](checklists/pt-BR/02-hospedagem.md) | Choosing hosting | 19 | 9 |
| 03 | [Criar um site](checklists/pt-BR/03-criar-site.md) | Building a website | 23 | 10 |
| 04 | [Recuperar site hackeado](checklists/pt-BR/04-site-hackeado.md) | Recovering a hacked site | 25 | 14 |
| 05 | [Configurar a Cloudflare](checklists/pt-BR/05-cloudflare.md) | Setting up Cloudflare | 25 | 8 |
| 06 | [Segurança do servidor e do site](checklists/pt-BR/06-seguranca.md) | Server and site security | 22 | 11 |
| 07 | [Lançamento do site](checklists/pt-BR/07-lancamento.md) | Launch | 20 | 12 |
| 08 | [Marketing do site](checklists/pt-BR/08-marketing.md) | Marketing | 15 | 3 |
| 09 | [Manutenção periódica](checklists/pt-BR/09-manutencao-periodica.md) | Routine maintenance | 21 | 6 |
| 10 | [Manutenção emergencial](checklists/pt-BR/10-manutencao-emergencial.md) | Emergency maintenance | 18 | 8 |
| 11 | [E-mail do domínio](checklists/pt-BR/11-email-do-dominio.md) | Domain email (SPF, DKIM, DMARC) | 12 | 6 |
| 12 | [Backup e restauração](checklists/pt-BR/12-backup-e-restauracao.md) | Backup and restore | 11 | 4 |
| 13 | [Migração sem perder SEO](checklists/pt-BR/13-migracao.md) | Site, domain or hosting migration | 13 | 8 |
| 14 | [Search Console e Analytics](checklists/pt-BR/14-search-console-e-analytics.md) | Measurement | 10 | 4 |
| 15 | [Performance e Core Web Vitals](checklists/pt-BR/15-performance-core-web-vitals.md) | Performance | 10 | 3 |
| 16 | [LGPD e cookies](checklists/pt-BR/16-lgpd-e-cookies.md) | Privacy and cookies (Brazil) | 9 | 3 |
| 17 | [Acessibilidade](checklists/pt-BR/17-acessibilidade.md) | Accessibility (WCAG 2.2) | 11 | 5 |
| 18 | [GEO e visibilidade em IA](checklists/pt-BR/18-geo-visibilidade-em-ia.md) | Generative Engine Optimization, technical layer | 10 | 3 |
| 19 | [Troca de fornecedor](checklists/pt-BR/19-troca-de-fornecedor.md) | Switching vendors or closing a site | 8 | 5 |
| 20 | [Loja virtual](checklists/pt-BR/20-loja-virtual.md) | Online store extras | 7 | 4 |

## How to use

- **Read or copy the Markdown.** Each file in `checklists/pt-BR/` uses
  GitHub task list checkboxes (`- [ ]`). Paste it into an issue, a pull
  request or any Markdown editor.
- **Run it as a GitHub issue.** Fork the repository, open **Issues → New
  issue** and pick a checklist. The issue forms in `.github/ISSUE_TEMPLATE/`
  turn each stage into a group of checkboxes.
- **Use a spreadsheet.** Import any file in `csv/pt-BR/` into Google Sheets
  or Excel. The `status` column starts as "Não iniciada".
- **Tick items in the browser.** The page in `docs/` works on GitHub Pages:
  choose a checklist, filter by priority, tick items (saved only in your
  browser) and print.

## Priorities

| Priority | Meaning |
|---|---|
| Obrigatório (required) | Without it, the site is directly at risk: downtime, data loss, takeover or exclusion from search. |
| Recomendado (recommended) | Good practice with a clear gain. |
| Opcional (optional) | Depends on the site, the stack or the budget. |

Priorities assume an institutional or service website. A store or a portal
may move items up a level.

## File formats

```text
data/checklists/*.yml        source of truth, one file per checklist
data/sources.yml             every source: title, URL, note, date checked
checklists/pt-BR/*.md        generated Markdown with checkboxes
csv/pt-BR/*.csv              generated: id, etapa, item, prioridade, porque, fontes, status
json/checklists.pt-BR.json   generated: all checklists and sources
.github/ISSUE_TEMPLATE/*.yml generated issue forms
docs/index.html              generated interactive page
```

Item IDs (`DOM-07`, `HCK-12`) are stable across versions, so an item can be
cited. A change of ID is a major version.

## Building and validating

```bash
pip install -r requirements.txt
python scripts/validate.py          # fields, IDs, priorities, sources
python scripts/validate.py --links  # also checks that every source URL answers
python scripts/build.py             # regenerates every format from the YAML
python scripts/build.py --check     # fails if a generated file is out of date
```

The GitHub Actions workflow runs the validation and the `--check` on every
push and pull request, and the link check once a week.

## Related repositories

- [wordpress-security-tips](https://github.com/LucasFerrazSEO/wordpress-security-tips): `.htaccess`, `functions.php` and Cloudflare WAF rules that carry out several items of the security and Cloudflare checklists.
- [wordpress-functions](https://github.com/LucasFerrazSEO/wordpress-functions): snippets for cleanup, images and login protection.
- [privacy-policy-disclaimer-without-wordpress-plugin](https://github.com/LucasFerrazSEO/privacy-policy-disclaimer-without-wordpress-plugin): cookie consent for the LGPD checklist.
- [a-empresa-que-a-ia-recomenda](https://github.com/LucasFerrazSEO/a-empresa-que-a-ia-recomenda): entity and social proof checklists, which the GEO checklist links to instead of repeating.
- [ai-readiness-check](https://github.com/LucasFerrazSEO/ai-readiness-check), [ai-bots-list](https://github.com/LucasFerrazSEO/ai-bots-list), [anti-citation-directives-check](https://github.com/LucasFerrazSEO/anti-citation-directives-check) and [page-to-ai-markdown](https://github.com/LucasFerrazSEO/page-to-ai-markdown): tools for the GEO checklist.
- [sitemap-lastmod-audit](https://github.com/LucasFerrazSEO/sitemap-lastmod-audit), [internal-link-audit](https://github.com/LucasFerrazSEO/internal-link-audit) and [jsonld-graph-check](https://github.com/LucasFerrazSEO/jsonld-graph-check): tools for building, launch and routine maintenance.
- [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools): open source tools by task. The checklists name no paid tool and point here instead.
- Technical reading on migrations: [checklist técnico de migração](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/) (pt-BR).

## Limitations

- The checklists are general. They do not replace an audit of a specific
  site, legal advice on the LGPD or a security incident response service.
- No item guarantees a position on Google or a citation by an AI assistant.
- Sources were checked on 2026-11-28. Documentation changes; the weekly link
  check catches dead links, not changed content. Some notes in
  `data/sources.yml` record what could not be read in full (for example,
  Registro.br pages rendered by JavaScript).
- The English version of the checklists is not written yet.

## Learn more

These pages explain the subject in more depth. They are written in Brazilian Portuguese.

- [O que é auditoria de SEO?](https://lucasferrazseo.com/glossario/auditoria-de-seo/) (glossary entry, Lucas Ferraz SEO): what an SEO audit covers across technical, on-page and off-page, and when to run one.
- [Como fazer uma auditoria de SEO para aumentar vendas](https://lucasferrazseo.com/blog/seo-estrategico/como-fazer-uma-auditoria-de-seo/) (article on the Lucas Ferraz SEO blog): a step-by-step SEO audit with free tests.
- [Checklist de migração de site SEO segundo o Google](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/) (article on lucasferraz.com): 301 map, canonical, sitemap, Change of Address and post-migration monitoring, in the order Google's documentation asks for.

## Contributing

Corrections, new sources and reports of outdated items are welcome. Read
[CONTRIBUTING.md](CONTRIBUTING.md) first.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

Content: CC BY 4.0, see [LICENSE](LICENSE). Scripts: MIT, see [LICENSE-CODE](LICENSE-CODE). How to cite: [CITATION.cff](CITATION.cff).
