[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# website-seo-geo-checklists

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/actions/workflows/validate.yml)

Checklists gratuitos e verificáveis para quem cria e mantém sites, da compra
do domínio à manutenção de emergência. São 20 checklists e 307 itens. Cada
item pode ser marcado como feito ou não feito, tem prioridade (obrigatório,
recomendado ou opcional), o porquê em uma linha e o link para a documentação
primária em que se apoia (Google Search Central, Cloudflare Docs, OWASP,
NIST, ICANN, CERT.br, W3C, WordPress, legislação brasileira). Item sem
documentação oficial por trás aparece como boa prática.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resumo rápido

| | |
|---|---|
| O que é | Checklists verificáveis de site, SEO e GEO |
| Para quem é | Quem cria e mantém sites |
| Problema que resolve | Saber o que conferir da compra do domínio à manutenção de emergência, com cada item apoiado em documentação primária ou marcado como boa prática |
| O que inclui | 20 checklists e 307 itens com prioridade, porquê em uma linha e fonte primária, em Markdown, CSV, JSON, formulários de issue do GitHub e uma página interativa |
| Requisitos | Nenhum para usar, Python com PyYAML só para gerar e validar |
| Idioma do conteúdo | Português do Brasil (versão em inglês planejada) |
| Superfícies relacionadas | Busca do Google, Google Search Console, Google Analytics, assistentes de IA (checklist de GEO) |
| Limitações | Checklists gerais que não substituem a auditoria de um site específico, a orientação jurídica sobre a LGPD nem a resposta a incidente |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Versão | v1.0.0 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO de Belo Horizonte que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), IDs estáveis de item como `DOM-07` |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Checklists](#checklists)
- [Como usar](#como-usar)
- [Prioridades](#prioridades)
- [Formatos](#formatos)
- [Gerar e validar](#gerar-e-validar)
- [Repositórios relacionados](#repositórios-relacionados)
- [Limitações](#limitações)
- [Saiba mais](#saiba-mais)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Checklists

| # | Checklist | Itens | Obrigatórios |
|---|---|---:|---:|
| 01 | [Comprar domínio](checklists/pt-BR/01-dominio.md) | 18 | 9 |
| 02 | [Contratar hospedagem](checklists/pt-BR/02-hospedagem.md) | 19 | 9 |
| 03 | [Criar um site](checklists/pt-BR/03-criar-site.md) | 23 | 10 |
| 04 | [Recuperar site hackeado](checklists/pt-BR/04-site-hackeado.md) | 25 | 14 |
| 05 | [Configurar a Cloudflare](checklists/pt-BR/05-cloudflare.md) | 25 | 8 |
| 06 | [Segurança do servidor e do site](checklists/pt-BR/06-seguranca.md) | 22 | 11 |
| 07 | [Lançamento do site](checklists/pt-BR/07-lancamento.md) | 20 | 12 |
| 08 | [Marketing do site](checklists/pt-BR/08-marketing.md) | 15 | 3 |
| 09 | [Manutenção periódica](checklists/pt-BR/09-manutencao-periodica.md) | 21 | 6 |
| 10 | [Manutenção emergencial](checklists/pt-BR/10-manutencao-emergencial.md) | 18 | 8 |
| 11 | [E-mail do domínio (SPF, DKIM, DMARC)](checklists/pt-BR/11-email-do-dominio.md) | 12 | 6 |
| 12 | [Backup e restauração](checklists/pt-BR/12-backup-e-restauracao.md) | 11 | 4 |
| 13 | [Migração de site, domínio ou hospedagem sem perder SEO](checklists/pt-BR/13-migracao.md) | 13 | 8 |
| 14 | [Search Console e Analytics](checklists/pt-BR/14-search-console-e-analytics.md) | 10 | 4 |
| 15 | [Performance e Core Web Vitals](checklists/pt-BR/15-performance-core-web-vitals.md) | 10 | 3 |
| 16 | [LGPD e cookies](checklists/pt-BR/16-lgpd-e-cookies.md) | 9 | 3 |
| 17 | [Acessibilidade](checklists/pt-BR/17-acessibilidade.md) | 11 | 5 |
| 18 | [GEO e visibilidade em IA (técnico)](checklists/pt-BR/18-geo-visibilidade-em-ia.md) | 10 | 3 |
| 19 | [Troca de fornecedor ou encerramento do site](checklists/pt-BR/19-troca-de-fornecedor.md) | 8 | 5 |
| 20 | [Loja virtual (itens extras)](checklists/pt-BR/20-loja-virtual.md) | 7 | 4 |

## Como usar

- **Ler ou copiar o Markdown.** Cada arquivo de `checklists/pt-BR/` usa as
  caixas de tarefa do GitHub (`- [ ]`). Cole em uma issue, em um pull request
  ou em qualquer editor de Markdown.
- **Rodar como issue do GitHub.** Faça um fork, abra **Issues → New issue** e
  escolha o checklist. Os formulários de `.github/ISSUE_TEMPLATE/` transformam
  cada etapa em um grupo de caixas.
- **Usar em planilha.** Importe qualquer arquivo de `csv/pt-BR/` no Google
  Planilhas ou no Excel. A coluna `status` começa como "Não iniciada".
- **Marcar no navegador.** A página de `docs/` funciona no GitHub Pages:
  escolha o checklist, filtre por prioridade, marque os itens (salvos só no
  seu navegador) e imprima.

## Prioridades

| Prioridade | Significado |
|---|---|
| Obrigatório | Sem ele, o site corre risco direto: queda, perda de dados, invasão ou exclusão da busca. |
| Recomendado | Boa prática com ganho claro. |
| Opcional | Depende do site, da tecnologia ou do orçamento. |

As prioridades partem de um site institucional ou de serviço. Loja e portal
podem subir itens de nível.

## Formatos

```text
data/checklists/*.yml        fonte única, um arquivo por checklist
data/sources.yml             todas as fontes: título, URL, nota, data da conferência
checklists/pt-BR/*.md        Markdown gerado, com caixas
csv/pt-BR/*.csv              gerado: id, etapa, item, prioridade, porque, fontes, status
json/checklists.pt-BR.json   gerado: todos os checklists e fontes
.github/ISSUE_TEMPLATE/*.yml formulários de issue gerados
docs/index.html              página interativa gerada
```

Os IDs dos itens (`DOM-07`, `HCK-12`) ficam estáveis entre versões, para que
um item possa ser citado. Mudança de ID é versão major.

## Gerar e validar

```bash
pip install -r requirements.txt
python scripts/validate.py          # campos, IDs, prioridades, fontes
python scripts/validate.py --links  # também confere se cada URL de fonte responde
python scripts/build.py             # gera todos os formatos a partir do YAML
python scripts/build.py --check     # falha se algum arquivo gerado estiver desatualizado
```

O workflow do GitHub Actions roda a validação e o `--check` a cada push e
pull request, e a conferência de links uma vez por semana.

## Repositórios relacionados

- [wordpress-security-tips](https://github.com/LucasFerrazSEO/wordpress-security-tips): regras de `.htaccess`, `functions.php` e WAF da Cloudflare que executam vários itens dos checklists de segurança e de Cloudflare.
- [wordpress-functions](https://github.com/LucasFerrazSEO/wordpress-functions): snippets de limpeza, imagens e proteção do login.
- [privacy-policy-disclaimer-without-wordpress-plugin](https://github.com/LucasFerrazSEO/privacy-policy-disclaimer-without-wordpress-plugin): consentimento de cookies para o checklist de LGPD.
- [a-empresa-que-a-ia-recomenda](https://github.com/LucasFerrazSEO/a-empresa-que-a-ia-recomenda): checklists de entidade e prova social, que o checklist de GEO linka em vez de repetir.
- [ai-readiness-check](https://github.com/LucasFerrazSEO/ai-readiness-check), [ai-bots-list](https://github.com/LucasFerrazSEO/ai-bots-list), [anti-citation-directives-check](https://github.com/LucasFerrazSEO/anti-citation-directives-check) e [page-to-ai-markdown](https://github.com/LucasFerrazSEO/page-to-ai-markdown): ferramentas do checklist de GEO.
- [sitemap-lastmod-audit](https://github.com/LucasFerrazSEO/sitemap-lastmod-audit), [internal-link-audit](https://github.com/LucasFerrazSEO/internal-link-audit) e [jsonld-graph-check](https://github.com/LucasFerrazSEO/jsonld-graph-check): ferramentas para criação, lançamento e manutenção.
- [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools): ferramentas abertas por tarefa. Os checklists não citam ferramenta paga e apontam para lá.
- Leitura técnica sobre migração: [checklist técnico de migração](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/).

## Limitações

- Os checklists são gerais. Não substituem a auditoria de um site
  específico, a orientação jurídica sobre LGPD nem um serviço de resposta a
  incidente.
- Nenhum item garante posição no Google nem citação por assistente de IA.
- As fontes foram conferidas em 28/11/2026. Documentação muda; a conferência
  semanal acha link morto, não conteúdo alterado. Algumas notas em
  `data/sources.yml` registram o que não pôde ser lido por inteiro (por
  exemplo, páginas do Registro.br montadas por JavaScript).
- A versão em inglês dos checklists ainda não foi escrita.

## Saiba mais

Estas páginas explicam o assunto com mais profundidade.

- [O que é auditoria de SEO?](https://lucasferrazseo.com/glossario/auditoria-de-seo/) (verbete do glossário da Lucas Ferraz SEO): o que a auditoria de SEO cobre nos pilares técnico, on-page e off-page, e quando fazer.
- [Como fazer uma auditoria de SEO para aumentar vendas](https://lucasferrazseo.com/blog/seo-estrategico/como-fazer-uma-auditoria-de-seo/) (artigo do blog da Lucas Ferraz SEO): o passo a passo da auditoria de SEO com testes grátis.
- [Checklist de migração de site SEO segundo o Google](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/) (artigo no lucasferraz.com): mapa de 301, canonical, sitemap, Alteração de endereço e monitoramento pós-migração, na ordem da documentação do Google.

## Como contribuir

Correções, fontes novas e avisos de item desatualizado são bem-vindos. Leia
antes o [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md).

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

Conteúdo: CC BY 4.0, veja [LICENSE](LICENSE). Scripts: MIT, veja [LICENSE-CODE](LICENSE-CODE). Como citar: [CITATION.cff](CITATION.cff).
