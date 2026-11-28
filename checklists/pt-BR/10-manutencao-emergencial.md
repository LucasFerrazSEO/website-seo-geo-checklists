# Manutenção emergencial

Preparar antes, fazer a triagem por camada nos primeiros minutos e resolver pelo sintoma.

Arquivo gerado a partir de `data/checklists/10-manutencao-emergencial.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Preparação

- [ ] **MEM-01 · Obrigatório.** Manter um documento de emergência com acessos (no cofre) e contatos de suporte de registrador, hospedagem, Cloudflare e desenvolvedor.\
  Por quê: Na emergência ninguém acha senha.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MEM-02 · Obrigatório.** Manter backup recente fora do servidor com restauração testada.\
  Por quê: É a saída de quase toda emergência.\
  Fonte: [CISA, Back Up Business Data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

- [ ] **MEM-03 · Recomendado.** Configurar monitor de disponibilidade avisando por dois canais.\
  Por quê: Um canal falha justo na hora.\
  Fonte: boa prática, sem documentação oficial específica.

## Triagem

- [ ] **MEM-04 · Obrigatório.** Confirmar o problema de fora (outra rede, outro aparelho) e anotar a hora.\
  Por quê: Evita perseguir problema local.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MEM-05 · Obrigatório.** Achar a camada: domínio vencido, DNS, Cloudflare, servidor ou aplicação.\
  Por quê: Cada camada tem um dono e uma correção.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MEM-06 · Recomendado.** Conferir as páginas de status da Cloudflare e da hospedagem.\
  Por quê: A falha pode ser do fornecedor.\
  Fonte: [Cloudflare Status](https://www.cloudflarestatus.com/)

- [ ] **MEM-07 · Obrigatório.** Conferir a última mudança (publicação, atualização de plugin) e desfazer.\
  Por quê: A causa costuma ser a última coisa que mudou.\
  Fonte: boa prática, sem documentação oficial específica.

## Por sintoma

- [ ] **MEM-08 · Recomendado.** Site fora com erro 5xx: ler o log de erro, conferir recursos e desativar o último plugin (no WordPress, renomear a pasta ou usar o modo de recuperação).\
  Por quê: Isola a causa sem apagar nada.\
  Fonte: [WordPress, modo de recuperação (5.2)](https://make.wordpress.org/core/2019/04/16/fatal-error-recovery-mode-in-5-2/)

- [ ] **MEM-09 · Recomendado.** Erro de certificado: conferir validade e o modo SSL da Cloudflare.\
  Por quê: Certificado vencido ou modo errado são as causas comuns.\
  Fonte: [Cloudflare, modos de criptografia SSL/TLS](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)

- [ ] **MEM-10 · Obrigatório.** Domínio parou de resolver: conferir vencimento, congelamento e nameservers.\
  Por quê: É a queda que leva tudo junto, inclusive e-mail.\
  Fonte: [Registro.br, regras do domínio .br](https://registro.br/dominio/regras/)

- [ ] **MEM-11 · Recomendado.** Site lento ou fora por excesso de acesso: ligar o modo I'm Under Attack ou regra de limite de taxa.\
  Por quê: Segura ataque enquanto se investiga.\
  Fonte: [Cloudflare, Under Attack mode](https://developers.cloudflare.com/fundamentals/reference/under-attack-mode/) · [Cloudflare, rate limiting rules](https://developers.cloudflare.com/waf/rate-limiting-rules/)

- [ ] **MEM-12 · Obrigatório.** Site invadido: seguir o checklist de site hackeado.\
  Por quê: Tem ordem própria.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **MEM-13 · Recomendado.** Queda brusca no Google: conferir ações manuais, problemas de segurança e noindex ou robots.txt acidental.\
  Por quê: São as causas que dependem só de você.\
  Fonte: [Google, queda de tráfego na Busca](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) · [Search Console, relatório de ações manuais](https://support.google.com/webmasters/answer/9044175)

- [ ] **MEM-14 · Recomendado.** E-mail parou: conferir MX, SPF e DKIM.\
  Por quê: E-mail depende do DNS tanto quanto o site.\
  Fonte: [RFC 7208, SPF](https://www.rfc-editor.org/info/rfc7208)

## Durante

- [ ] **MEM-15 · Recomendado.** Se o site precisar ficar fora, responder 503 com Retry-After, nunca página de erro com status 200.\
  Por quê: O Google trata 503 como temporário; a orientação vale para 1 a 2 dias, poucos dias no máximo.\
  Fonte: [Google, pausar ou desativar o site](https://developers.google.com/search/docs/crawling-indexing/pause-online-business)

- [ ] **MEM-16 · Recomendado.** Avisar clientes e equipe por outro canal.\
  Por quê: Silêncio na queda custa mais que a queda.\
  Fonte: boa prática, sem documentação oficial específica.

## Depois

- [ ] **MEM-17 · Obrigatório.** Escrever o registro do incidente (causa, correção, prevenção).\
  Por quê: Sem registro, o mesmo erro volta.\
  Fonte: [NIST SP 800-61 Rev. 3 (abril de 2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

- [ ] **MEM-18 · Recomendado.** Acompanhar o Search Console nos dias seguintes.\
  Por quê: Queda longa gera erro de rastreamento.\
  Fonte: [Google, como os códigos HTTP afetam o rastreamento](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
