# Manutenção periódica

Organizada por frequência, para virar rotina com dono e data.

Arquivo gerado a partir de `data/checklists/09-manutencao-periodica.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Semanal

- [ ] **MPE-01 · Obrigatório.** Aplicar atualizações de segurança de CMS e plugins, com backup antes.\
  Por quê: Janela entre a correção publicada e o ataque é curta.\
  Fonte: [WordPress, gerenciar plugins (atualização automática)](https://wordpress.org/documentation/article/manage-plugins/)

- [ ] **MPE-02 · Obrigatório.** Conferir que o backup rodou.\
  Por quê: Backup que falha em silêncio não existe.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MPE-03 · Obrigatório.** Olhar alertas do Search Console e do monitor de disponibilidade.\
  Por quê: Problema pego cedo custa menos.\
  Fonte: [Search Console, verificar propriedade](https://support.google.com/webmasters/answer/9008080)

- [ ] **MPE-04 · Recomendado.** Testar o formulário principal.\
  Por quê: Formulário quebra depois de atualização.\
  Fonte: boa prática, sem documentação oficial específica.

## Mensal

- [ ] **MPE-05 · Recomendado.** Aplicar as demais atualizações, primeiro em homologação.\
  Por quê: Atualização grande quebra layout ou função.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MPE-06 · Recomendado.** Ler Search Console e GA4: cliques, conversões e páginas que caíram.\
  Por quê: Queda pequena vira queda grande.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MPE-07 · Recomendado.** Procurar links quebrados e redirects em cadeia.\
  Por quê: Link quebrado desperdiça visita e rastreamento.\
  Fonte: [Google, como os códigos HTTP afetam o rastreamento](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

- [ ] **MPE-08 · Recomendado.** Conferir erros 404 e 5xx no Search Console ou nos logs.\
  Por quê: Erro de servidor tira página do índice.\
  Fonte: [Google, como os códigos HTTP afetam o rastreamento](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

- [ ] **MPE-09 · Recomendado.** Revisar usuários e acessos.\
  Por quê: Acesso que sobrou é risco.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MPE-10 · Opcional.** Limpar spam de comentários e formulários, revisões e dados temporários.\
  Por quê: Banco menor responde mais rápido.\
  Fonte: boa prática, sem documentação oficial específica.

## Trimestral

- [ ] **MPE-11 · Obrigatório.** Testar a restauração do backup em ambiente separado.\
  Por quê: Só o teste prova que o backup serve.\
  Fonte: [CISA, Back Up Business Data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

- [ ] **MPE-12 · Recomendado.** Ler o relatório de Core Web Vitals.\
  Por quê: Tema e plugin novos pioram a velocidade.\
  Fonte: [web.dev, Web Vitals](https://web.dev/articles/vitals)

- [ ] **MPE-13 · Recomendado.** Revisar conteúdo antigo (datas, preços, fatos).\
  Por quê: Informação velha perde confiança.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MPE-14 · Recomendado.** Trocar plugins abandonados pelo autor.\
  Por quê: Plugin sem manutenção não recebe correção.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **MPE-15 · Recomendado.** Conferir dados estruturados no Teste de pesquisa aprimorada.\
  Por quê: Tema novo quebra schema em silêncio.\
  Fonte: [Google, Teste de pesquisa aprimorada](https://search.google.com/test/rich-results)

- [ ] **MPE-16 · Recomendado.** Conferir robots.txt e regras de robôs de IA na Cloudflare.\
  Por quê: Configuração muda com atualização de serviço.\
  Fonte: [Cloudflare, bloqueio de robôs de IA (AI Crawl Control)](https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/) · [Google, introdução ao robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

## Anual

- [ ] **MPE-17 · Obrigatório.** Conferir renovação de domínio, hospedagem e certificado e os dados do titular.\
  Por quê: Domínio ou certificado vencido derruba o site inteiro.\
  Fonte: [ICANN, lembretes de renovação (ERRP)](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)

- [ ] **MPE-18 · Recomendado.** Revisar política de privacidade e cookies.\
  Por quê: Ferramentas e tags mudam.\
  Fonte: [ANPD, guia orientativo de cookies (v1.0, out. 2022)](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf)

- [ ] **MPE-19 · Obrigatório.** Conferir a versão do PHP e o fim do suporte.\
  Por quê: Versão sem suporte não recebe correção.\
  Fonte: [PHP, versões com suporte](https://www.php.net/supported-versions.php)

- [ ] **MPE-20 · Recomendado.** Fazer a auditoria de segurança completa.\
  Por quê: Olhar de fora acha o que a rotina não vê.\
  Fonte: [OWASP ASVS 5.0.0](https://owasp.org/www-project-application-security-verification-standard/)

- [ ] **MPE-21 · Opcional.** Revisar a acessibilidade das páginas principais.\
  Por quê: Conteúdo novo traz problema novo.\
  Fonte: [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/)

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
