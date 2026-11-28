# Migração de site, domínio ou hospedagem sem perder SEO

A operação que mais derruba tráfego orgânico. Leitura técnica complementar: checklist técnico de migração em lucasferraz.com.

Arquivo gerado a partir de `data/checklists/13-migracao.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Antes

- [ ] **MIG-01 · Obrigatório.** Fazer inventário de URLs (sitemap, páginas com cliques no Search Console, links externos, logs).\
  Por quê: URL fora do inventário fica sem redirect.\
  Fonte: [Google, Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

- [ ] **MIG-02 · Obrigatório.** Montar o mapa de redirect 1 para 1 (URL antiga para a nova equivalente).\
  Por quê: Redirect para a Home vira soft 404.\
  Fonte: [Google, Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

- [ ] **MIG-03 · Recomendado.** Registrar o ponto de partida (posições, cliques, páginas principais).\
  Por quê: Sem base não se mede o impacto.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MIG-04 · Obrigatório.** Montar a homologação com noindex ou senha.\
  Por quê: Evita indexar a cópia.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MIG-05 · Recomendado.** Manter título, conteúdo e dados estruturados das páginas que ranqueiam.\
  Por quê: Mudar tudo junto dificulta achar a causa da queda.\
  Fonte: boa prática, sem documentação oficial específica.

## Virada

- [ ] **MIG-06 · Obrigatório.** Usar redirect 301 sem cadeias.\
  Por quê: Sinal de mudança permanente.\
  Fonte: [Google, Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

- [ ] **MIG-07 · Obrigatório.** Usar a ferramenta Mudança de endereço no Search Console (troca de domínio).\
  Por quê: Avisa o Google da troca.\
  Fonte: [Search Console, ferramenta Mudança de endereço](https://support.google.com/webmasters/answer/9370220)

- [ ] **MIG-08 · Obrigatório.** Atualizar links internos, canonical, hreflang e sitemap para as URLs novas.\
  Por quê: Sinal coerente acelera a troca.\
  Fonte: [Google, Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

- [ ] **MIG-09 · Obrigatório.** Manter os redirects por pelo menos 1 ano, como pede o guia de migração (a ferramenta Mudança de endereço exige no mínimo 180 dias), e o domínio antigo registrado.\
  Por quê: Tirar cedo perde o sinal acumulado.\
  Fonte: [Google, Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · [Search Console, ferramenta Mudança de endereço](https://support.google.com/webmasters/answer/9370220)

- [ ] **MIG-10 · Recomendado.** Trocar só de hospedagem: baixar o TTL, copiar, testar pelo arquivo hosts, virar o DNS e manter o servidor antigo alguns dias.\
  Por quê: Troca sem queda.\
  Fonte: boa prática, sem documentação oficial específica.

## Depois

- [ ] **MIG-11 · Obrigatório.** Acompanhar as duas propriedades no Search Console, 404 e rastreamento.\
  Por quê: Pega redirect que faltou.\
  Fonte: [Google, Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

- [ ] **MIG-12 · Recomendado.** Atualizar Perfil da Empresa, redes e os principais links externos.\
  Por quê: Reduz dependência do redirect.\
  Fonte: [Google, diretrizes do Perfil da Empresa](https://support.google.com/business/answer/3038177)

- [ ] **MIG-13 · Recomendado.** Comparar com o ponto de partida em 30, 60 e 90 dias.\
  Por quê: A migração se mede em meses.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
