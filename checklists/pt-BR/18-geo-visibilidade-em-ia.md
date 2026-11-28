# GEO e visibilidade em IA (técnico)

A camada técnica para o site poder ser lido e citado por buscadores com IA. Entidade e prova social estão nos checklists do repositório a-empresa-que-a-ia-recomenda. Nenhum item garante citação.

Arquivo gerado a partir de `data/checklists/18-geo-visibilidade-em-ia.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Acesso

- [ ] **GEO-01 · Obrigatório.** Decidir no robots.txt quais robôs de IA liberar, separando busca (OAI-SearchBot, Claude-SearchBot, PerplexityBot) de treino.\
  Por quê: Bloquear robô de busca tira o site das respostas.\
  Fonte: [OpenAI, crawlers](https://platform.openai.com/docs/bots) · [Anthropic, crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [Perplexity, crawlers](https://docs.perplexity.ai/guides/bots)

- [ ] **GEO-02 · Obrigatório.** Conferir que a Cloudflare ou o WAF não bloqueiam esses robôs sem querer.\
  Por quê: Bloqueio na borda não aparece no robots.txt.\
  Fonte: [Cloudflare, bloqueio de robôs de IA (AI Crawl Control)](https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/)

- [ ] **GEO-03 · Recomendado.** Entregar o conteúdo principal no HTML, sem depender de JavaScript.\
  Por quê: Vários robôs de IA não executam JavaScript.\
  Fonte: boa prática, sem documentação oficial específica.

## Google

- [ ] **GEO-04 · Obrigatório.** Garantir que a página é indexável e pode ter snippet (não há requisito extra para AI Overviews e AI Mode).\
  Por quê: É a regra publicada pelo Google.\
  Fonte: [Google, AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)

- [ ] **GEO-05 · Recomendado.** Evitar nosnippet e max-snippet:0 nas páginas que devem ser citadas.\
  Por quê: Essas diretivas também limitam os recursos de IA.\
  Fonte: [Google, AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)

## Entidade

- [ ] **GEO-06 · Recomendado.** Publicar Organization ou Person com sameAs coerentes.\
  Por quê: Ajuda a desambiguar a empresa.\
  Fonte: [schema.org, Organization](https://schema.org/Organization)

## Bing

- [ ] **GEO-07 · Recomendado.** Manter o site no Bing Webmaster Tools.\
  Por quê: O índice do Bing alimenta assistentes.\
  Fonte: [Bing Webmaster Tools](https://www.bing.com/webmasters/about)

## Arquivos

- [ ] **GEO-08 · Opcional.** Avaliar o llms.txt como opcional (proposta sem adoção declarada pelos buscadores).\
  Por quê: Custo baixo, efeito não comprovado.\
  Fonte: boa prática, sem documentação oficial específica.

## Medição

- [ ] **GEO-09 · Recomendado.** Medir citação com protocolo repetível e datado.\
  Por quê: Sem protocolo, a medição é anedota.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **GEO-10 · Opcional.** Ler os logs para ver quais robôs de IA visitam o site.\
  Por quê: Mostra o acesso real.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
