**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Corrections, new sources and reports of outdated items are welcome through
[GitHub Issues](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/issues)
or pull requests.

## Rules for items

1. **One verifiable action per item.** Someone has to be able to say "done"
   or "not done". "Improve security" is not an item; "Turn on two-factor
   authentication in the registrar account" is.
2. **A primary source when documentation exists**: the vendor, the standard
   body or the law (Google, Cloudflare, OWASP, NIST, ICANN, Registro.br,
   CERT.br, W3C, WordPress, planalto.gov.br). Blog posts and vendor marketing
   pages are not sources. An item with no official documentation stays as
   good practice, with an empty `fontes` list.
3. **The reason fits in one line** and states a consequence, not an opinion.
4. **No numbers without a source.** No promise of rankings, AI citations or
   results.
5. **No names of SEO agencies or consultants**, and no paid tool as a
   requirement. Open source tools belong in
   [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools).
6. **Portuguese text uses the full forms** ("para", "em um"), never
   colloquial contractions ("pra", "num"). The validator checks this.

## How to change a checklist

1. Edit only `data/checklists/*.yml` and, if needed, `data/sources.yml`
   (with the date you checked the source in `conferida_em`).
2. New items go at the end of their stage. Never renumber existing IDs:
   if you insert an item in the middle, the validator will ask you to keep
   the sequence, so open an issue first to discuss.
3. Run:

   ```bash
   python scripts/validate.py
   python scripts/build.py
   ```

4. Commit the YAML and the generated files together.
