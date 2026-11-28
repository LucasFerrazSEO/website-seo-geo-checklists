# Performance e Core Web Vitals

A parte de velocidade do site, medida com os limites publicados para Core Web Vitals.

Arquivo gerado a partir de `data/checklists/15-performance-core-web-vitals.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Medir

- [ ] **PER-01 · Obrigatório.** Ler os dados de campo (relatório de Core Web Vitals, CrUX) e os de laboratório (PageSpeed Insights).\
  Por quê: Campo é o que o usuário vive; laboratório explica.\
  Fonte: [web.dev, Web Vitals](https://web.dev/articles/vitals) · [Chrome UX Report](https://developer.chrome.com/docs/crux) · [PageSpeed Insights](https://pagespeed.web.dev/)

## Metas

- [ ] **PER-02 · Obrigatório.** Atingir LCP, INP e CLS na faixa boa no percentil 75.\
  Por quê: São os limites publicados pelo Google.\
  Fonte: [web.dev, Web Vitals](https://web.dev/articles/vitals)

## Imagem

- [ ] **PER-03 · Recomendado.** Não usar lazy-load na imagem do LCP e dar prioridade alta a ela.\
  Por quê: A maior imagem precisa chegar primeiro.\
  Fonte: [web.dev, otimizar LCP](https://web.dev/articles/optimize-lcp)

- [ ] **PER-04 · Obrigatório.** Definir largura e altura em toda imagem e embed.\
  Por quê: Evita pulo de layout (CLS).\
  Fonte: [web.dev, Web Vitals](https://web.dev/articles/vitals)

- [ ] **PER-05 · Recomendado.** Servir WebP ou AVIF com srcset.\
  Por quê: Arquivo menor no celular.\
  Fonte: [Google, SEO para imagens](https://developers.google.com/search/docs/appearance/google-images)

## Entrega

- [ ] **PER-06 · Recomendado.** Usar cache de página, cache de navegador e CDN.\
  Por quê: Reduz o tempo de resposta.\
  Fonte: boa prática, sem documentação oficial específica.

## Scripts

- [ ] **PER-07 · Recomendado.** Auditar scripts de terceiros e adiar o que não é crítico.\
  Por quê: Script de terceiro ocupa o navegador e piora o INP.\
  Fonte: boa prática, sem documentação oficial específica.

## Fontes

- [ ] **PER-08 · Recomendado.** Usar font-display e pré-carregar só a fonte principal.\
  Por quê: Evita texto invisível.\
  Fonte: boa prática, sem documentação oficial específica.

## Servidor

- [ ] **PER-09 · Recomendado.** Medir o TTFB e corrigir servidor ou cache.\
  Por quê: Sem resposta rápida nada mais adianta.\
  Fonte: boa prática, sem documentação oficial específica.

## Rotina

- [ ] **PER-10 · Recomendado.** Medir de novo a cada troca de tema ou plugin.\
  Por quê: Mudança pequena pesa.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
