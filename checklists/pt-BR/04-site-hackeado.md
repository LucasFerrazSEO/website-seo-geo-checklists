# Recuperar site hackeado

Conter, diagnosticar, limpar e recuperar a presença no Google, nessa ordem.

Arquivo gerado a partir de `data/checklists/04-site-hackeado.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Conter

- [ ] **HCK-01 · Obrigatório.** Copiar arquivos, banco e logs antes de mexer em qualquer coisa.\
  Por quê: É a evidência para achar a porta de entrada.\
  Fonte: [NIST SP 800-61 Rev. 3 (abril de 2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [CERT.br, recomendações para notificação de incidentes](https://cert.br/docs/notificacoes/)

- [ ] **HCK-02 · Obrigatório.** Colocar o site em manutenção (503) ou tirar do ar se estiver servindo malware ou phishing.\
  Por quê: Protege visitantes e reduz dano à reputação.\
  Fonte: [Google, Prevent abuse on your site](https://developers.google.com/search/docs/monitor-debug/security) · [Google, pausar ou desativar o site](https://developers.google.com/search/docs/crawling-indexing/pause-online-business)

- [ ] **HCK-03 · Obrigatório.** Trocar, de um dispositivo limpo, as senhas de registrador, hospedagem, CMS, SFTP ou SSH, banco e e-mail.\
  Por quê: Com senha vazada, o invasor volta pela mesma porta.\
  Fonte: [Google, Prevent abuse on your site](https://developers.google.com/search/docs/monitor-debug/security)

- [ ] **HCK-04 · Obrigatório.** Encerrar sessões ativas e revogar chaves de API e tokens.\
  Por quê: Sessão aberta continua valendo depois da troca de senha.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HCK-05 · Recomendado.** Avisar a hospedagem.\
  Por quê: Ela tem logs e às vezes ferramenta de limpeza.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HCK-06 · Obrigatório.** Conferir se o registrador e o DNS não foram alterados.\
  Por quê: Invasão no DNS desvia o site inteiro.\
  Fonte: boa prática, sem documentação oficial específica.

## Diagnosticar

- [ ] **HCK-07 · Obrigatório.** Ler o relatório Problemas de segurança no Search Console e o status no Navegação segura.\
  Por quê: Mostra o que o Google viu e quais URLs foram marcadas.\
  Fonte: [Search Console, relatório Problemas de segurança](https://support.google.com/webmasters/answer/9044101) · [Google Transparency Report, Navegação segura](https://transparencyreport.google.com/safe-browsing/search)

- [ ] **HCK-08 · Recomendado.** Identificar o tipo: spam de SEO, redirecionamento, phishing, malware ou desfiguração.\
  Por quê: Cada tipo tem limpeza própria.\
  Fonte: [Google, Prevent abuse on your site](https://developers.google.com/search/docs/monitor-debug/security)

- [ ] **HCK-09 · Obrigatório.** Procurar administradores desconhecidos no CMS, no servidor e no Search Console.\
  Por quê: O invasor costuma deixar um acesso de volta.\
  Fonte: [Google, Prevent abuse on your site](https://developers.google.com/search/docs/monitor-debug/security)

- [ ] **HCK-10 · Recomendado.** Comparar os arquivos do núcleo com a versão oficial (no WordPress, wp core verify-checksums).\
  Por quê: Acha arquivo alterado sem olhar um por um.\
  Fonte: [WP-CLI, core verify-checksums](https://developer.wordpress.org/cli/commands/core/verify-checksums/)

- [ ] **HCK-11 · Recomendado.** Procurar arquivos alterados recentemente, PHP na pasta de uploads, .htaccess modificado e tarefas agendadas estranhas.\
  Por quê: São os esconderijos mais comuns.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HCK-12 · Recomendado.** Ler os logs de acesso para achar a porta de entrada (plugin vulnerável, senha vazada, formulário).\
  Por quê: Sem fechar a porta, a invasão volta.\
  Fonte: [NIST SP 800-61 Rev. 3 (abril de 2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

## Limpar

- [ ] **HCK-13 · Obrigatório.** Restaurar um backup limpo anterior à invasão ou reinstalar núcleo, tema e plugins de fonte oficial.\
  Por quê: Arquivo limpo da fonte oficial é mais seguro que limpeza manual.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **HCK-14 · Obrigatório.** Remover plugins e temas abandonados ou piratas.\
  Por quê: Código pirata costuma vir com porta dos fundos.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **HCK-15 · Obrigatório.** Fechar a porta de entrada (atualizar, remover ou trocar o que foi explorado).\
  Por quê: É a diferença entre limpar e resolver.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HCK-16 · Obrigatório.** Limpar o banco (usuários, opções e conteúdo com script injetado).\
  Por quê: A injeção costuma ficar no banco, não só nos arquivos.\
  Fonte: [WordPress, Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/)

- [ ] **HCK-17 · Obrigatório.** Trocar as chaves e salts do WordPress no wp-config.php.\
  Por quê: Derruba qualquer sessão que tenha sobrado.\
  Fonte: [WordPress, wp-config.php](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/)

## Recuperar presença

- [ ] **HCK-18 · Recomendado.** Fazer as URLs de spam devolverem 404 ou 410 e, se preciso, pedir remoção temporária.\
  Por quê: Tira o lixo do resultado mais rápido.\
  Fonte: [Search Console, ferramenta de remoções](https://support.google.com/webmasters/answer/9689846) · [Google, como os códigos HTTP afetam o rastreamento](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

- [ ] **HCK-19 · Obrigatório.** Pedir revisão no relatório Problemas de segurança depois da limpeza.\
  Por quê: O aviso só sai depois da revisão.\
  Fonte: [Search Console, relatório Problemas de segurança](https://support.google.com/webmasters/answer/9044101)

- [ ] **HCK-20 · Obrigatório.** Conferir sitemaps e usuários extras no Search Console.\
  Por quê: Invasor adiciona sitemap de spam e propriedade própria.\
  Fonte: [Google, Prevent abuse on your site](https://developers.google.com/search/docs/monitor-debug/security)

- [ ] **HCK-21 · Recomendado.** Se o e-mail do domínio mandou spam, conferir listas de bloqueio e o DMARC.\
  Por quê: Reputação do e-mail cai junto com o site.\
  Fonte: [RFC 9989, DMARC (substitui a RFC 7489)](https://www.rfc-editor.org/info/rfc9989)

## Depois

- [ ] **HCK-22 · Recomendado.** Avaliar a comunicação à ANPD e aos titulares se houve dado pessoal exposto.\
  Por quê: A LGPD obriga a comunicar incidente com risco relevante.\
  Fonte: [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) · [ANPD, comunicado de incidente de segurança (Resolução CD/ANPD nº 15/2024)](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis)

- [ ] **HCK-23 · Opcional.** Notificar o CERT.br se o site atacou terceiros.\
  Por quê: Ajuda a conter a origem do ataque.\
  Fonte: [CERT.br, recomendações para notificação de incidentes](https://cert.br/docs/notificacoes/)

- [ ] **HCK-24 · Recomendado.** Registrar a linha do tempo, a causa e a correção.\
  Por quê: O registro evita repetir o erro.\
  Fonte: [NIST SP 800-61 Rev. 3 (abril de 2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

- [ ] **HCK-25 · Recomendado.** Fazer uma varredura de conferência 30 dias depois.\
  Por quê: Reinfecção costuma aparecer em semanas.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
