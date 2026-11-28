# E-mail do domínio (SPF, DKIM, DMARC)

Autenticação de e-mail é exigência dos grandes provedores e proteção contra golpe com o nome da empresa.

Arquivo gerado a partir de `data/checklists/11-email-do-dominio.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Provedor

- [ ] **EML-01 · Recomendado.** Escolher o provedor de e-mail sem depender só da hospedagem compartilhada.\
  Por quê: E-mail da hospedagem cai junto com o site.\
  Fonte: boa prática, sem documentação oficial específica.

## DNS

- [ ] **EML-02 · Obrigatório.** Configurar e testar os registros MX.\
  Por quê: É o que faz o e-mail chegar.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **EML-03 · Obrigatório.** Publicar um único registro SPF por domínio, com até 10 consultas de DNS.\
  Por quê: Dois SPF ou mais de 10 consultas fazem o SPF falhar.\
  Fonte: [RFC 7208, SPF](https://www.rfc-editor.org/info/rfc7208)

- [ ] **EML-04 · Obrigatório.** Ativar DKIM no provedor, com chave de 2048 bits quando suportado.\
  Por quê: Assina a mensagem e prova a origem.\
  Fonte: [RFC 6376, DKIM](https://www.rfc-editor.org/info/rfc6376) · [Google Workspace, configurar DKIM](https://support.google.com/a/answer/180504)

- [ ] **EML-05 · Obrigatório.** Publicar DMARC começando em p=none com relatório e subir para quarantine ou reject.\
  Por quê: Dá visibilidade antes de bloquear.\
  Fonte: [RFC 9989, DMARC (substitui a RFC 7489)](https://www.rfc-editor.org/info/rfc9989) · [Google Workspace, configurar DMARC](https://support.google.com/a/answer/10032169)

- [ ] **EML-06 · Obrigatório.** Incluir no SPF e no DKIM todo serviço que envia em nome do domínio (site, CRM, newsletter).\
  Por quê: Envio esquecido falha na autenticação.\
  Fonte: [Google, diretrizes para remetentes de e-mail](https://support.google.com/a/answer/81126)

## Site

- [ ] **EML-07 · Recomendado.** Enviar e-mails do site por SMTP autenticado, não pela função mail() do servidor.\
  Por quê: E-mail sem autenticação vai para o spam.\
  Fonte: boa prática, sem documentação oficial específica.

## DNS

- [ ] **EML-08 · Recomendado.** Em domínios que não enviam e-mail, publicar SPF v=spf1 -all e DMARC p=reject.\
  Por quê: Impede falsificação do domínio parado.\
  Fonte: [RFC 7208, SPF](https://www.rfc-editor.org/info/rfc7208) · [RFC 9989, DMARC (substitui a RFC 7489)](https://www.rfc-editor.org/info/rfc9989)

- [ ] **EML-09 · Opcional.** Publicar MTA-STS e TLS-RPT.\
  Por quê: Exige TLS na entrega.\
  Fonte: [RFC 8461, MTA-STS](https://www.rfc-editor.org/info/rfc8461)

## Teste

- [ ] **EML-10 · Obrigatório.** Enviar para Gmail e Outlook e conferir no cabeçalho spf=pass, dkim=pass e dmarc=pass.\
  Por quê: A única prova é o cabeçalho.\
  Fonte: [Google, diretrizes para remetentes de e-mail](https://support.google.com/a/answer/81126)

## Envio em volume

- [ ] **EML-11 · Recomendado.** Seguir as exigências para envio em volume (descadastro em um clique, taxa de spam baixa).\
  Por quê: Sem isso o Gmail recusa a mensagem.\
  Fonte: [Google, diretrizes para remetentes de e-mail](https://support.google.com/a/answer/81126)

## Monitorar

- [ ] **EML-12 · Recomendado.** Ler os relatórios de DMARC.\
  Por quê: Mostra quem envia em nome do domínio.\
  Fonte: [RFC 9989, DMARC (substitui a RFC 7489)](https://www.rfc-editor.org/info/rfc9989)

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
