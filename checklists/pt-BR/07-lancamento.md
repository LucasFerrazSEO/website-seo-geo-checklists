# Lançamento do site

Antes, na virada e nos 30 dias seguintes. Os erros mais caros de lançamento são noindex esquecido e redirect que falta.

Arquivo gerado a partir de `data/checklists/07-lancamento.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Antes (D-7)

- [ ] **LAN-01 · Obrigatório.** Revisar todo o texto (ortografia, preço, telefone, endereço, links).\
  Por quê: Erro no ar custa confiança.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **LAN-02 · Obrigatório.** Testar cada formulário e botão de WhatsApp de ponta a ponta, até chegar no e-mail ou no CRM.\
  Por quê: Conversão que não chega é perda invisível.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **LAN-03 · Obrigatório.** Testar em celular, tablet e computador nos navegadores principais.\
  Por quê: O visitante não usa só o seu navegador.\
  Fonte: [Google, indexação mobile-first](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)

- [ ] **LAN-04 · Obrigatório.** Conferir que todas as páginas estão publicadas, sem texto provisório.\
  Por quê: Página vazia passa impressão de abandono.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **LAN-05 · Obrigatório.** Conferir a política de privacidade e o banner de consentimento.\
  Por quê: Tag antes do consentimento é risco de LGPD.\
  Fonte: [ANPD, guia orientativo de cookies (v1.0, out. 2022)](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf)

- [ ] **LAN-06 · Recomendado.** Medir a velocidade das páginas principais.\
  Por quê: Lançar lento é começar atrás.\
  Fonte: [PageSpeed Insights](https://pagespeed.web.dev/)

- [ ] **LAN-07 · Obrigatório.** Mapear os redirects 301 do site antigo, se houver, pelo checklist de migração.\
  Por quê: URL antiga sem redirect perde posição e link.\
  Fonte: [Google, Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

- [ ] **LAN-08 · Obrigatório.** Fazer backup completo antes da virada.\
  Por quê: Permite voltar atrás.\
  Fonte: boa prática, sem documentação oficial específica.

## Virada (D0)

- [ ] **LAN-09 · Obrigatório.** Tirar o noindex e a senha do ambiente de testes e conferir o robots.txt sem Disallow: /.\
  Por quê: Com noindex ou Disallow esquecido, o site novo não entra no Google.\
  Fonte: [Google, introdução ao robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

- [ ] **LAN-10 · Obrigatório.** Conferir canonical, sitemap e links apontando para o domínio final, não para o de testes.\
  Por quê: Canonical errado manda o Google para o lugar errado.\
  Fonte: [Google, criar e enviar sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

- [ ] **LAN-11 · Recomendado.** Baixar o TTL do DNS um ou dois dias antes e fazer a virada.\
  Por quê: A troca propaga mais rápido.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **LAN-12 · Obrigatório.** Conferir HTTPS no domínio final, com e sem www.\
  Por quê: Certificado faltando bloqueia o acesso.\
  Fonte: [Google, HTTPS como sinal de ranqueamento (blog, 2014)](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)

- [ ] **LAN-13 · Recomendado.** Enviar o sitemap no Search Console e no Bing Webmaster Tools (IndexNow opcional).\
  Por quê: Acelera a descoberta.\
  Fonte: [Google, criar e enviar sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Bing Webmaster Tools](https://www.bing.com/webmasters/about) · [IndexNow, documentação](https://www.indexnow.org/documentation)

- [ ] **LAN-14 · Recomendado.** Inspecionar a URL da Home no Search Console.\
  Por quê: Confirma que o Google consegue ler a página.\
  Fonte: [Search Console, verificar propriedade](https://support.google.com/webmasters/answer/9008080)

- [ ] **LAN-15 · Obrigatório.** Conferir que o GA4 recebe dados e que os eventos-chave disparam.\
  Por quê: Sem dado desde o dia 1 não há comparação.\
  Fonte: [GA4, eventos-chave](https://support.google.com/analytics/answer/9267568)

## Depois (D+1 a D+30)

- [ ] **LAN-16 · Obrigatório.** Acompanhar o relatório de páginas e os erros 404 e 5xx no Search Console.\
  Por quê: Pega problema de indexação cedo.\
  Fonte: [Google, como os códigos HTTP afetam o rastreamento](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

- [ ] **LAN-17 · Recomendado.** Conferir a indexação das páginas principais.\
  Por quê: Página fora do índice não aparece.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **LAN-18 · Opcional.** Fazer um lançamento restrito para um grupo antes do anúncio.\
  Por quê: Gente real acha erro que teste não acha.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **LAN-19 · Recomendado.** Atualizar o Perfil da Empresa, as redes e as assinaturas de e-mail com o site.\
  Por quê: Todo canal passa a levar para o site.\
  Fonte: [Google, diretrizes do Perfil da Empresa](https://support.google.com/business/answer/3038177)

- [ ] **LAN-20 · Recomendado.** Fazer a revisão de 30 dias com os dados de busca e de conversão.\
  Por quê: Corrige rota com dado, não com impressão.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
