# Search Console e Analytics

Marketing, lançamento e manutenção dependem de medição montada direito desde o primeiro dia.

Arquivo gerado a partir de `data/checklists/14-search-console-e-analytics.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Search Console

- [ ] **MED-01 · Obrigatório.** Criar propriedade de domínio com verificação por DNS.\
  Por quê: Cobre todos os subdomínios e protocolos.\
  Fonte: [Search Console, verificar propriedade](https://support.google.com/webmasters/answer/9008080)

- [ ] **MED-02 · Obrigatório.** Enviar o sitemap.\
  Por quê: Acelera a descoberta.\
  Fonte: [Google, criar e enviar sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

- [ ] **MED-03 · Recomendado.** Revisar os usuários com acesso.\
  Por quê: Acesso que sobrou é risco.\
  Fonte: [Search Console, verificar propriedade](https://support.google.com/webmasters/answer/9008080)

## Bing

- [ ] **MED-04 · Recomendado.** Criar o Bing Webmaster Tools (dá para importar do Search Console).\
  Por quê: O Bing alimenta outros buscadores e assistentes.\
  Fonte: [Bing Webmaster Tools](https://www.bing.com/webmasters/about)

## GA4

- [ ] **MED-05 · Recomendado.** Criar a propriedade com filtro de tráfego interno e retenção de dados no máximo disponível.\
  Por quê: Dado interno distorce; retenção curta limita comparação.\
  Fonte: [GA4, retenção de dados](https://support.google.com/analytics/answer/7667196)

- [ ] **MED-06 · Obrigatório.** Marcar eventos-chave (formulário, WhatsApp, telefone).\
  Por quê: É o que mede orçamento.\
  Fonte: [GA4, eventos-chave](https://support.google.com/analytics/answer/9267568)

- [ ] **MED-07 · Recomendado.** Vincular o GA4 ao Search Console.\
  Por quê: Junta busca e comportamento.\
  Fonte: [GA4, integração com Search Console](https://support.google.com/analytics/answer/10737381)

## Consentimento

- [ ] **MED-08 · Obrigatório.** Carregar as tags só depois do consentimento.\
  Por quê: LGPD e o guia de cookies da ANPD.\
  Fonte: [ANPD, guia orientativo de cookies (v1.0, out. 2022)](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf)

## Rotina

- [ ] **MED-09 · Recomendado.** Padronizar UTMs.\
  Por quê: Origem coerente entre campanhas.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MED-10 · Recomendado.** Anotar publicações e atualizações para ler as quedas.\
  Por quê: Sem anotação, queda vira mistério.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
