# Configurar a Cloudflare

DNS, SSL, segurança e cache na ordem que não derruba o site, com o cuidado de não bloquear robôs de busca e de IA sem querer.

Arquivo gerado a partir de `data/checklists/05-cloudflare.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Conta e DNS

- [ ] **CFL-01 · Obrigatório.** Criar a conta no nome do dono, com dois fatores e membros com papel próprio.\
  Por quê: A Cloudflare passa a controlar o tráfego do site.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **CFL-02 · Obrigatório.** Conferir a zona importada registro a registro antes de trocar os nameservers (MX, TXT de verificação, subdomínios).\
  Por quê: Registro esquecido derruba e-mail ou verificação.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **CFL-03 · Obrigatório.** Trocar os nameservers no registrador e esperar a zona ficar ativa.\
  Por quê: É o que liga a Cloudflare ao domínio.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **CFL-04 · Obrigatório.** Decidir o que passa pelo proxy e o que fica só no DNS (MX e serviços que não são web ficam fora do proxy).\
  Por quê: Proxy em registro errado quebra o serviço.\
  Fonte: [Cloudflare, proxy status](https://developers.cloudflare.com/dns/proxy-status/)

- [ ] **CFL-05 · Recomendado.** Ativar o DNSSEC na Cloudflare e cadastrar o DS no registrador.\
  Por quê: A ativação só vale com o DS no registro.\
  Fonte: [Cloudflare, DNSSEC](https://developers.cloudflare.com/dns/dnssec/)

## SSL/TLS

- [ ] **CFL-06 · Obrigatório.** Usar o modo Full (strict) com certificado válido na origem; nunca Flexible.\
  Por quê: Flexible deixa o trecho até o servidor sem criptografia.\
  Fonte: [Cloudflare, modos de criptografia SSL/TLS](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)

- [ ] **CFL-07 · Obrigatório.** Ligar Always Use HTTPS.\
  Por quê: Manda todo acesso para HTTPS.\
  Fonte: [Cloudflare, Always Use HTTPS](https://developers.cloudflare.com/ssl/edge-certificates/additional-options/always-use-https/)

- [ ] **CFL-08 · Recomendado.** Ligar Automatic HTTPS Rewrites.\
  Por quê: Corrige recursos misturados em HTTP.\
  Fonte: [Cloudflare, Automatic HTTPS Rewrites](https://developers.cloudflare.com/ssl/edge-certificates/additional-options/automatic-https-rewrites/)

- [ ] **CFL-09 · Recomendado.** Ligar HSTS só com o site todo em HTTPS, começando com max-age curto.\
  Por quê: HSTS errado tranca visitantes fora do site.\
  Fonte: [Cloudflare, HSTS](https://developers.cloudflare.com/ssl/edge-certificates/additional-options/http-strict-transport-security/) · [HSTS Preload List](https://hstspreload.org/)

- [ ] **CFL-10 · Recomendado.** Definir a versão mínima de TLS em 1.2.\
  Por quê: Versões antigas têm falhas conhecidas.\
  Fonte: [Cloudflare, Minimum TLS Version](https://developers.cloudflare.com/ssl/edge-certificates/additional-options/minimum-tls/)

## Segurança

- [ ] **CFL-11 · Recomendado.** Criar regra personalizada do WAF para login e admin (desafio ou bloqueio por país ou IP).\
  Por quê: Corta força bruta antes do servidor.\
  Fonte: [Cloudflare, WAF custom rules](https://developers.cloudflare.com/waf/custom-rules/)

- [ ] **CFL-12 · Opcional.** Restringir áreas administrativas a IPs conhecidos com regra personalizada (no lugar do antigo Zone Lockdown).\
  Por quê: Só quem precisa enxerga o painel.\
  Fonte: [Cloudflare, WAF custom rules](https://developers.cloudflare.com/waf/custom-rules/) · [Cloudflare, Zone Lockdown](https://developers.cloudflare.com/waf/tools/zone-lockdown/)

- [ ] **CFL-13 · Opcional.** Avaliar o Bot Fight Mode antes de ligar.\
  Por quê: Pode afetar integrações e robôs legítimos.\
  Fonte: [Cloudflare, Bot Fight Mode](https://developers.cloudflare.com/bots/get-started/bot-fight-mode/)

- [ ] **CFL-14 · Obrigatório.** Conferir a configuração de bloqueio de robôs de IA e decidir quais liberar (busca) e quais bloquear (treino).\
  Por quê: Bloqueio padrão pode tirar o site das respostas de IA sem ninguém perceber.\
  Fonte: [Cloudflare, bloqueio de robôs de IA (AI Crawl Control)](https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/)

- [ ] **CFL-15 · Opcional.** Criar regra de limite de taxa para login e formulários.\
  Por quê: Reduz abuso e spam.\
  Fonte: [Cloudflare, rate limiting rules](https://developers.cloudflare.com/waf/rate-limiting-rules/)

## Velocidade e cache

- [ ] **CFL-16 · Obrigatório.** Criar Cache Rules: estáticos em cache, admin, carrinho e área logada fora.\
  Por quê: Cache em página logada mostra dado de um usuário para outro.\
  Fonte: [Cloudflare, Cache Rules](https://developers.cloudflare.com/cache/how-to/cache-rules/)

- [ ] **CFL-17 · Opcional.** Ligar Early Hints.\
  Por quê: O navegador começa a baixar recursos antes.\
  Fonte: [Cloudflare, Early Hints](https://developers.cloudflare.com/cache/advanced-configuration/early-hints/)

- [ ] **CFL-18 · Opcional.** Ligar Cloudflare Fonts se o site usa Google Fonts.\
  Por quê: Serve as fontes pelo próprio domínio.\
  Fonte: [Cloudflare Fonts](https://developers.cloudflare.com/speed/optimization/content/fonts/)

- [ ] **CFL-19 · Opcional.** Testar o Rocket Loader antes de deixar ligado.\
  Por quê: Pode quebrar scripts do site.\
  Fonte: [Cloudflare, Rocket Loader](https://developers.cloudflare.com/speed/optimization/content/rocket-loader/)

- [ ] **CFL-20 · Opcional.** Ligar Crawler Hints.\
  Por quê: Avisa buscadores quando o conteúdo muda.\
  Fonte: [Cloudflare, Crawler Hints](https://developers.cloudflare.com/cache/advanced-configuration/crawler-hints/)

- [ ] **CFL-21 · Opcional.** Avaliar o Always Online.\
  Por quê: Mostra uma cópia quando a origem cai, com limitações.\
  Fonte: [Cloudflare, Always Online](https://developers.cloudflare.com/cache/how-to/always-online/)

- [ ] **CFL-22 · Recomendado.** Limpar o cache a cada publicação ou automatizar a limpeza.\
  Por quê: Evita servir versão velha.\
  Fonte: boa prática, sem documentação oficial específica.

## Scrape Shield

- [ ] **CFL-23 · Opcional.** Conferir o Email Address Obfuscation, que vem ligado no cadastro, e desligar se quebrar algum script.\
  Por quê: Esconde e-mails de robôs coletores.\
  Fonte: [Cloudflare, Email Address Obfuscation](https://developers.cloudflare.com/waf/tools/scrape-shield/email-address-obfuscation/)

- [ ] **CFL-24 · Opcional.** Ligar Hotlink Protection.\
  Por quê: Impede outros sites de usar suas imagens e sua banda.\
  Fonte: [Cloudflare, Hotlink Protection](https://developers.cloudflare.com/waf/tools/scrape-shield/hotlink-protection/)

## Conferência

- [ ] **CFL-25 · Recomendado.** Conferir cabeçalhos (cf-cache-status) e testar login, formulário e carrinho depois de cada regra.\
  Por quê: Regra nova quebra fluxo sem dar erro visível.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
