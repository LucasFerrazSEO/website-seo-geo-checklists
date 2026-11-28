# Criar um site

Da estratégia ao site pronto para lançar, com SEO, acessibilidade e medição embutidos.

Arquivo gerado a partir de `data/checklists/03-criar-site.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Estratégia

- [ ] **SIT-01 · Obrigatório.** Definir o objetivo do site e a conversão principal (formulário, WhatsApp, ligação, venda).\
  Por quê: Sem conversão definida não há como medir se o site funciona.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SIT-02 · Recomendado.** Definir o público e a intenção de busca de cada página principal.\
  Por quê: Cada página responde a uma pergunta de quem procura.\
  Fonte: [Google, SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)

- [ ] **SIT-03 · Recomendado.** Fazer a pesquisa de palavras-chave e atribuir uma intenção por URL.\
  Por quê: Duas páginas para a mesma busca disputam entre si.\
  Fonte: [Google, SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)

- [ ] **SIT-04 · Obrigatório.** Desenhar a arquitetura de páginas e as URLs legíveis antes do layout.\
  Por quê: Mudar URL depois custa redirect e posição.\
  Fonte: [Google, estrutura de URL](https://developers.google.com/search/docs/crawling-indexing/url-structure)

- [ ] **SIT-05 · Opcional.** Definir tom de voz e identidade da marca.\
  Por quê: Texto e visual coerentes reforçam a marca.\
  Fonte: boa prática, sem documentação oficial específica.

## Conteúdo

- [ ] **SIT-06 · Obrigatório.** Criar as páginas base (Home, Sobre, Serviços ou Produtos, Contato, Política de privacidade, Termos).\
  Por quê: São as páginas que todo visitante e todo robô procura.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SIT-07 · Recomendado.** Mostrar os dados da empresa (razão social, CNPJ, endereço, contato) no rodapé ou no Sobre.\
  Por quê: Obrigatório em comércio eletrônico e sinal de confiança nos demais.\
  Fonte: [Decreto 7.962/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm)

- [ ] **SIT-08 · Obrigatório.** Escrever título e meta description únicos por página.\
  Por quê: É o que aparece no resultado do Google.\
  Fonte: [Google, links de título](https://developers.google.com/search/docs/appearance/title-link)

- [ ] **SIT-09 · Recomendado.** Organizar o texto com headings que descrevem cada seção.\
  Por quê: Ajuda leitor, leitor de tela e buscador.\
  Fonte: [Google, SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) · [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/)

- [ ] **SIT-10 · Recomendado.** Usar imagens com alt descritivo, largura e altura definidas e formato moderno.\
  Por quê: Acessibilidade, Google Imagens e estabilidade de layout.\
  Fonte: [Google, SEO para imagens](https://developers.google.com/search/docs/appearance/google-images)

- [ ] **SIT-11 · Obrigatório.** Escrever conteúdo útil para pessoas, com autor e fonte quando houver dado.\
  Por quê: É o critério que o Google declara para ranquear conteúdo.\
  Fonte: [Google, conteúdo útil e feito para pessoas](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)

## Técnico

- [ ] **SIT-12 · Obrigatório.** Servir tudo em HTTPS com uma versão canônica (com ou sem www) e 301 para ela.\
  Por quê: Evita conteúdo duplicado e aviso de site inseguro.\
  Fonte: [Google, HTTPS como sinal de ranqueamento (blog, 2014)](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)

- [ ] **SIT-13 · Obrigatório.** Testar o site no celular como primeira versão.\
  Por quê: O Google indexa pela versão de celular.\
  Fonte: [Google, indexação mobile-first](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)

- [ ] **SIT-14 · Recomendado.** Publicar dados estruturados (Organization ou LocalBusiness) e validar no Teste de pesquisa aprimorada.\
  Por quê: Deixa explícito quem é a empresa.\
  Fonte: [schema.org, Organization](https://schema.org/Organization) · [Google, Teste de pesquisa aprimorada](https://search.google.com/test/rich-results)

- [ ] **SIT-15 · Obrigatório.** Publicar sitemap.xml com lastmod real e robots.txt sem bloquear CSS e JS.\
  Por quê: O robô precisa achar e renderizar as páginas.\
  Fonte: [Google, criar e enviar sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Google, introdução ao robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

- [ ] **SIT-16 · Recomendado.** Configurar os cabeçalhos de segurança pelo checklist de segurança.\
  Por quê: HSTS, CSP e afins fecham ataques comuns no navegador.\
  Fonte: [OWASP, HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)

- [ ] **SIT-17 · Recomendado.** Atingir a faixa boa de Core Web Vitals nas páginas principais.\
  Por quê: Experiência de página medida pelo Google.\
  Fonte: [web.dev, Web Vitals](https://web.dev/articles/vitals)

- [ ] **SIT-18 · Recomendado.** Configurar cache de página e otimização de imagem (no WordPress, por plugin ou tema).\
  Por quê: É o ganho de velocidade mais barato.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SIT-19 · Recomendado.** Seguir WCAG 2.2 nível AA nas páginas principais.\
  Por quê: A lei brasileira exige acessibilidade em sites de empresas.\
  Fonte: [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [Lei 13.146/2015, art. 63](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm)

- [ ] **SIT-20 · Obrigatório.** Proteger formulários contra spam e testar a entrega de cada um.\
  Por quê: Formulário que não entrega é venda perdida.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SIT-21 · Recomendado.** Criar página 404 útil que devolve status 404 de verdade.\
  Por quê: Status errado vira soft 404 no Search Console.\
  Fonte: [Google, como os códigos HTTP afetam o rastreamento](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

## Medição

- [ ] **SIT-22 · Obrigatório.** Instalar GA4 com eventos-chave de conversão e verificar o Search Console, tudo depois do consentimento.\
  Por quê: Sem medição não há decisão; sem consentimento, risco de LGPD.\
  Fonte: [GA4, eventos-chave](https://support.google.com/analytics/answer/9267568) · [Search Console, verificar propriedade](https://support.google.com/webmasters/answer/9008080) · [ANPD, guia orientativo de cookies (v1.0, out. 2022)](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf)

- [ ] **SIT-23 · Opcional.** Instalar mapa de calor ou gravação de sessão.\
  Por quê: Mostra onde o visitante trava.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
