[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# website-seo-geo-checklists

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/actions/workflows/validate.yml)

Checklists gratuitos y verificables para quienes crean y mantienen sitios
web, desde la compra del dominio hasta el mantenimiento de emergencia. Son
20 checklists y 307 ítems. Cada ítem puede marcarse como hecho o no hecho,
tiene una prioridad (obligatorio, recomendado u opcional), el motivo en una
línea y el enlace a la documentación primaria en la que se apoya (Google
Search Central, Cloudflare Docs, OWASP, NIST, ICANN, CERT.br, W3C,
WordPress, legislación brasileña). Un ítem sin documentación oficial detrás
aparece como buena práctica.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, usa **Cite this repository** en GitHub (`CITATION.cff`).

Los checklists están escritos en **portugués de Brasil**, porque varios
ítems dependen de normas brasileñas (Registro.br, INPI, LGPD, el código de
defensa del consumidor). Hay una versión en inglés planificada.

## De un vistazo

| | |
|---|---|
| Qué es | Checklists verificables de sitio web, SEO y GEO |
| Para quién es | Quienes crean y mantienen sitios web |
| Problema que resuelve | Saber qué revisar desde la compra del dominio hasta el mantenimiento de emergencia, con cada ítem respaldado por documentación primaria o marcado como buena práctica |
| Qué incluye | 20 checklists y 307 ítems con prioridad, motivo en una línea y fuente primaria, en Markdown, CSV, JSON, formularios de issue de GitHub y una página interactiva |
| Requisitos | Ninguno para usarlos, Python con PyYAML solo para generar y validar |
| Idioma del contenido | Portugués de Brasil (versión en inglés planificada) |
| Superficies relacionadas | Búsqueda de Google, Google Search Console, Google Analytics, asistentes de IA (checklist de GEO) |
| Limitaciones | Checklists generales que no sustituyen la auditoría de un sitio concreto, la asesoría legal sobre la LGPD ni la respuesta a incidentes |
| Licencia | Contenido CC BY 4.0, código MIT |
| Versión | v1.0.0 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ID estables de ítem como `DOM-07` |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Checklists](#checklists)
- [Cómo usarlos](#cómo-usarlos)
- [Prioridades](#prioridades)
- [Formatos de archivo](#formatos-de-archivo)
- [Generar y validar](#generar-y-validar)
- [Repositorios relacionados](#repositorios-relacionados)
- [Limitaciones](#limitaciones)
- [Más información](#más-información)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Checklists

| # | Checklist (archivo en pt-BR) | Tema | Ítems | Obligatorios |
|---|---|---|---:|---:|
| 01 | [Comprar domínio](checklists/pt-BR/01-dominio.md) | Comprar un dominio | 18 | 9 |
| 02 | [Contratar hospedagem](checklists/pt-BR/02-hospedagem.md) | Elegir el hosting | 19 | 9 |
| 03 | [Criar um site](checklists/pt-BR/03-criar-site.md) | Crear un sitio web | 23 | 10 |
| 04 | [Recuperar site hackeado](checklists/pt-BR/04-site-hackeado.md) | Recuperar un sitio hackeado | 25 | 14 |
| 05 | [Configurar a Cloudflare](checklists/pt-BR/05-cloudflare.md) | Configurar Cloudflare | 25 | 8 |
| 06 | [Segurança do servidor e do site](checklists/pt-BR/06-seguranca.md) | Seguridad del servidor y del sitio | 22 | 11 |
| 07 | [Lançamento do site](checklists/pt-BR/07-lancamento.md) | Lanzamiento | 20 | 12 |
| 08 | [Marketing do site](checklists/pt-BR/08-marketing.md) | Marketing | 15 | 3 |
| 09 | [Manutenção periódica](checklists/pt-BR/09-manutencao-periodica.md) | Mantenimiento periódico | 21 | 6 |
| 10 | [Manutenção emergencial](checklists/pt-BR/10-manutencao-emergencial.md) | Mantenimiento de emergencia | 18 | 8 |
| 11 | [E-mail do domínio](checklists/pt-BR/11-email-do-dominio.md) | Correo del dominio (SPF, DKIM, DMARC) | 12 | 6 |
| 12 | [Backup e restauração](checklists/pt-BR/12-backup-e-restauracao.md) | Copia de seguridad y restauración | 11 | 4 |
| 13 | [Migração sem perder SEO](checklists/pt-BR/13-migracao.md) | Migración de sitio, dominio o hosting | 13 | 8 |
| 14 | [Search Console e Analytics](checklists/pt-BR/14-search-console-e-analytics.md) | Medición | 10 | 4 |
| 15 | [Performance e Core Web Vitals](checklists/pt-BR/15-performance-core-web-vitals.md) | Rendimiento | 10 | 3 |
| 16 | [LGPD e cookies](checklists/pt-BR/16-lgpd-e-cookies.md) | Privacidad y cookies (Brasil) | 9 | 3 |
| 17 | [Acessibilidade](checklists/pt-BR/17-acessibilidade.md) | Accesibilidad (WCAG 2.2) | 11 | 5 |
| 18 | [GEO e visibilidade em IA](checklists/pt-BR/18-geo-visibilidade-em-ia.md) | Generative Engine Optimization, capa técnica | 10 | 3 |
| 19 | [Troca de fornecedor](checklists/pt-BR/19-troca-de-fornecedor.md) | Cambio de proveedor o cierre de un sitio | 8 | 5 |
| 20 | [Loja virtual](checklists/pt-BR/20-loja-virtual.md) | Extras para tiendas en línea | 7 | 4 |

## Cómo usarlos

- **Lee o copia el Markdown.** Cada archivo de `checklists/pt-BR/` usa las
  casillas de lista de tareas de GitHub (`- [ ]`). Pégalo en un issue, un
  pull request o cualquier editor de Markdown.
- **Úsalo como issue de GitHub.** Haz un fork del repositorio, abre
  **Issues → New issue** y elige un checklist. Los formularios de issue de
  `.github/ISSUE_TEMPLATE/` convierten cada etapa en un grupo de casillas.
- **Usa una hoja de cálculo.** Importa cualquier archivo de `csv/pt-BR/` en
  Google Sheets o Excel. La columna `status` empieza como "Não iniciada".
- **Marca ítems en el navegador.** La página de `docs/` funciona en GitHub
  Pages: elige un checklist, filtra por prioridad, marca ítems (guardados
  solo en tu navegador) e imprime.

## Prioridades

| Prioridad | Significado |
|---|---|
| Obrigatório (obligatorio) | Sin él, el sitio corre un riesgo directo: caída, pérdida de datos, toma de control o exclusión de la búsqueda. |
| Recomendado (recomendado) | Buena práctica con una ganancia clara. |
| Opcional (opcional) | Depende del sitio, de la tecnología o del presupuesto. |

Las prioridades suponen un sitio institucional o de servicios. Una tienda o
un portal pueden subir algunos ítems un nivel.

## Formatos de archivo

```text
data/checklists/*.yml        source of truth, one file per checklist
data/sources.yml             every source: title, URL, note, date checked
checklists/pt-BR/*.md        generated Markdown with checkboxes
csv/pt-BR/*.csv              generated: id, etapa, item, prioridade, porque, fontes, status
json/checklists.pt-BR.json   generated: all checklists and sources
.github/ISSUE_TEMPLATE/*.yml generated issue forms
docs/index.html              generated interactive page
```

Los ID de ítem (`DOM-07`, `HCK-12`) son estables entre versiones, para que
un ítem pueda citarse. Un cambio de ID es una versión mayor.

## Generar y validar

```bash
pip install -r requirements.txt
python scripts/validate.py          # fields, IDs, priorities, sources
python scripts/validate.py --links  # also checks that every source URL answers
python scripts/build.py             # regenerates every format from the YAML
python scripts/build.py --check     # fails if a generated file is out of date
```

El workflow de GitHub Actions ejecuta la validación y el `--check` en cada
push y pull request, y la verificación de enlaces una vez por semana.

## Repositorios relacionados

- [wordpress-security-tips](https://github.com/LucasFerrazSEO/wordpress-security-tips): reglas de `.htaccess`, `functions.php` y WAF de Cloudflare que ejecutan varios ítems de los checklists de seguridad y de Cloudflare.
- [wordpress-functions](https://github.com/LucasFerrazSEO/wordpress-functions): fragmentos de código para limpieza, imágenes y protección del inicio de sesión.
- [privacy-policy-disclaimer-without-wordpress-plugin](https://github.com/LucasFerrazSEO/privacy-policy-disclaimer-without-wordpress-plugin): consentimiento de cookies para el checklist de LGPD.
- [a-empresa-que-a-ia-recomenda](https://github.com/LucasFerrazSEO/a-empresa-que-a-ia-recomenda): checklists de entidad y prueba social, que el checklist de GEO enlaza en lugar de repetir.
- [ai-readiness-check](https://github.com/LucasFerrazSEO/ai-readiness-check), [ai-bots-list](https://github.com/LucasFerrazSEO/ai-bots-list), [anti-citation-directives-check](https://github.com/LucasFerrazSEO/anti-citation-directives-check) y [page-to-ai-markdown](https://github.com/LucasFerrazSEO/page-to-ai-markdown): herramientas para el checklist de GEO.
- [sitemap-lastmod-audit](https://github.com/LucasFerrazSEO/sitemap-lastmod-audit), [internal-link-audit](https://github.com/LucasFerrazSEO/internal-link-audit) y [jsonld-graph-check](https://github.com/LucasFerrazSEO/jsonld-graph-check): herramientas para la creación, el lanzamiento y el mantenimiento periódico.
- [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools): herramientas de código abierto por tarea. Los checklists no nombran ninguna herramienta de pago y remiten aquí.
- Lectura técnica sobre migraciones: [checklist técnico de migração](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/) (pt-BR).

## Limitaciones

- Los checklists son generales. No reemplazan la auditoría de un sitio
  concreto, el asesoramiento jurídico sobre la LGPD ni un servicio de
  respuesta a incidentes de seguridad.
- Ningún ítem garantiza una posición en Google ni una citación por un
  asistente de IA.
- Las fuentes se verificaron el 2026-11-28. La documentación cambia; la
  verificación semanal de enlaces detecta enlaces caídos, no contenido
  modificado. Algunas notas de `data/sources.yml` registran lo que no pudo
  leerse completo (por ejemplo, páginas de Registro.br generadas con
  JavaScript).
- La versión en inglés de los checklists todavía no está escrita.

## Más información

Estas páginas explican el tema con más detalle. Están escritas en portugués de Brasil.

- [O que é auditoria de SEO?](https://lucasferrazseo.com/glossario/auditoria-de-seo/) (entrada del glosario de Lucas Ferraz SEO): qué cubre una auditoría de SEO en los pilares técnico, on-page y off-page, y cuándo hacerla.
- [Como fazer uma auditoria de SEO para aumentar vendas](https://lucasferrazseo.com/blog/seo-estrategico/como-fazer-uma-auditoria-de-seo/) (artículo del blog de Lucas Ferraz SEO): el paso a paso de una auditoría de SEO con pruebas gratuitas.
- [Checklist de migração de site SEO segundo o Google](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/) (artículo en lucasferraz.com): mapa de 301, canonical, sitemap, Cambio de dirección y monitoreo posterior a la migración, en el orden que pide la documentación de Google.

## Cómo contribuir

Las correcciones, las fuentes nuevas y los avisos de ítems desactualizados
son bienvenidos. Lee primero [CONTRIBUTING.md](CONTRIBUTING.md).

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

Contenido: CC BY 4.0, ver [LICENSE](LICENSE). Scripts: MIT, ver [LICENSE-CODE](LICENSE-CODE). Cómo citar: [CITATION.cff](CITATION.cff).
