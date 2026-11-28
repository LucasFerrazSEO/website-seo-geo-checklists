# Segurança do servidor e do site

Acesso, software, configuração e monitoramento, com régua externa (OWASP, NIST, documentação do WordPress).

Arquivo gerado a partir de `data/checklists/06-seguranca.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Acesso

- [ ] **SEG-01 · Obrigatório.** Ativar dois fatores em registrador, hospedagem, CMS, Cloudflare, e-mail e Search Console.\
  Por quê: Senha sozinha não basta.\
  Fonte: [OWASP, Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

- [ ] **SEG-02 · Obrigatório.** Usar senhas longas e únicas em gerenciador de senhas, sem troca periódica forçada sem motivo.\
  Por quê: O NIST pede ao menos 15 caracteres quando a senha é o único fator e proíbe troca periódica sem indício de vazamento.\
  Fonte: [NIST SP 800-63B Rev. 4](https://pages.nist.gov/800-63-4/sp800-63b.html)

- [ ] **SEG-03 · Obrigatório.** Dar a cada pessoa um usuário próprio com o mínimo de permissão.\
  Por quê: Limita o estrago de uma conta vazada.\
  Fonte: [OWASP, Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

- [ ] **SEG-04 · Obrigatório.** Remover acessos de ex-funcionários e ex-fornecedores.\
  Por quê: Acesso esquecido é porta aberta.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SEG-05 · Recomendado.** Usar SSH com chave e sem login de root por senha.\
  Por quê: Fecha a força bruta no servidor.\
  Fonte: boa prática, sem documentação oficial específica.

## Software

- [ ] **SEG-06 · Obrigatório.** Manter CMS, plugins, temas e PHP em versão com suporte, com atualização automática de segurança.\
  Por quê: Falha já corrigida pelo fabricante continua aberta em quem não atualiza.\
  Fonte: [WordPress, gerenciar plugins (atualização automática)](https://wordpress.org/documentation/article/manage-plugins/) · [PHP, versões com suporte](https://www.php.net/supported-versions.php)

- [ ] **SEG-07 · Obrigatório.** Remover plugins e temas sem uso; nunca usar pirata.\
  Por quê: Código parado também é explorado.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **SEG-08 · Recomendado.** Acompanhar avisos de vulnerabilidade dos plugins instalados.\
  Por quê: Dá para agir antes do ataque.\
  Fonte: boa prática, sem documentação oficial específica.

## Configuração

- [ ] **SEG-09 · Obrigatório.** Ligar HTTPS com HSTS.\
  Por quê: Impede o rebaixamento para HTTP.\
  Fonte: [MDN, Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security)

- [ ] **SEG-10 · Recomendado.** Configurar CSP, X-Content-Type-Options, Referrer-Policy, frame-ancestors e Permissions-Policy.\
  Por quê: Reduzem XSS, clickjacking e vazamento de dados.\
  Fonte: [OWASP, HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) · [MDN, Content-Security-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)

- [ ] **SEG-11 · Recomendado.** Desligar a edição de arquivos pelo painel do WordPress (DISALLOW_FILE_EDIT).\
  Por quê: Invasor no painel não edita PHP.\
  Fonte: [WordPress, wp-config.php](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/) · [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **SEG-12 · Obrigatório.** Deixar wp-config.php e .env fora da pasta pública ou bloqueados.\
  Por quê: Guardam senha do banco e chaves.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **SEG-13 · Recomendado.** Desligar o XML-RPC se não for usado.\
  Por quê: É alvo frequente de força bruta.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **SEG-14 · Recomendado.** Limitar tentativas de login (no WAF ou no servidor).\
  Por quê: Corta força bruta.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SEG-15 · Obrigatório.** Validar formulários no servidor e bloquear upload de arquivo executável.\
  Por quê: É a base contra injeção.\
  Fonte: [OWASP Top 10:2025](https://owasp.org/Top10/2025/0x00_2025-Introduction/)

- [ ] **SEG-16 · Recomendado.** Impedir execução de PHP na pasta de uploads.\
  Por quê: Arquivo enviado não vira código rodando.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

## Monitorar

- [ ] **SEG-17 · Recomendado.** Configurar monitor de disponibilidade com alerta.\
  Por quê: Você sabe da queda antes do cliente.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SEG-18 · Recomendado.** Usar verificação de integridade de arquivos ou scanner de malware.\
  Por quê: Acha alteração silenciosa.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SEG-19 · Obrigatório.** Deixar os alertas do Search Console chegando a um e-mail lido.\
  Por quê: O Google avisa invasão e problema de indexação.\
  Fonte: [Search Console, verificar propriedade](https://support.google.com/webmasters/answer/9008080)

- [ ] **SEG-20 · Recomendado.** Manter logs com retenção suficiente para investigar (sugestão: 90 dias).\
  Por quê: Invasão costuma ser descoberta semanas depois.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **SEG-21 · Obrigatório.** Manter backup 3-2-1 testado, pelo checklist de backup.\
  Por quê: É o seguro de todos os outros itens.\
  Fonte: [CISA, Back Up Business Data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

## Revisão

- [ ] **SEG-22 · Opcional.** Fazer uma revisão anual usando o OWASP ASVS nível 1 como régua.\
  Por quê: Régua pública e completa.\
  Fonte: [OWASP ASVS 5.0.0](https://owasp.org/www-project-application-security-verification-standard/)

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
