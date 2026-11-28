# Contratar hospedagem

Escolher pelo que o site precisa, contratar no nome do dono e deixar o acesso seguro desde o primeiro dia.

Arquivo gerado a partir de `data/checklists/02-hospedagem.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Requisitos

- [ ] **HOS-01 · Obrigatório.** Definir o tipo (compartilhada, VPS, gerenciada ou estática) pelo tráfego e pela tecnologia do site.\
  Por quê: O tipo errado vira lentidão ou custo sem uso.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-02 · Obrigatório.** Conferir se o plano roda as versões de PHP e banco que o CMS pede.\
  Por quê: Versão antiga deixa o CMS sem atualização de segurança.\
  Fonte: [WordPress, requisitos](https://wordpress.org/about/requirements/) · [PHP, versões com suporte](https://www.php.net/supported-versions.php)

- [ ] **HOS-03 · Recomendado.** Conferir a localização do servidor e a latência para onde está o público.\
  Por quê: Distância pesa no tempo de resposta.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-04 · Obrigatório.** Conferir certificado TLS gratuito com renovação automática.\
  Por quê: Certificado vencido derruba o acesso e a confiança.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-05 · Obrigatório.** Conferir o backup do plano: frequência, retenção, onde fica e se o cliente restaura sozinho.\
  Por quê: Backup que só o suporte restaura atrasa toda emergência.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-06 · Recomendado.** Conferir acesso por SFTP ou SSH (não FTP sem criptografia).\
  Por quê: FTP sem TLS manda a senha em texto aberto.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-07 · Recomendado.** Ler os limites do contrato (CPU, memória, inodes, e-mails por hora).\
  Por quê: Limite estourado tira o site do ar sem aviso.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-08 · Recomendado.** Conferir canais e horário do suporte e se há garantia de disponibilidade por escrito.\
  Por quê: A emergência não espera o horário comercial.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-09 · Recomendado.** Conferir proteção contra DDoS ou compatibilidade com proxy na frente (ex.: Cloudflare).\
  Por quê: Ataque de volume derruba servidor sem proteção.\
  Fonte: [Cloudflare, proxy status](https://developers.cloudflare.com/dns/proxy-status/)

- [ ] **HOS-10 · Recomendado.** Ler a política de cancelamento e de exportação dos arquivos.\
  Por quê: Sair do fornecedor sem perder o site.\
  Fonte: boa prática, sem documentação oficial específica.

## Contratação

- [ ] **HOS-11 · Obrigatório.** Contratar no nome e no e-mail do dono do negócio.\
  Por quê: O dono precisa controlar o servidor.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-12 · Obrigatório.** Ativar autenticação em dois fatores no painel.\
  Por quê: O painel dá acesso a arquivos, banco e e-mail.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-13 · Recomendado.** Criar um usuário para cada pessoa ou fornecedor, sem dividir a senha principal.\
  Por quê: Dá para tirar o acesso de um sem trocar o de todos.\
  Fonte: [OWASP, Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

## Configuração

- [ ] **HOS-14 · Recomendado.** Desligar FTP sem TLS e usar SFTP ou SSH com chave.\
  Por quê: Fecha uma porta de vazamento de senha.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-15 · Obrigatório.** Instalar o certificado e testar HTTPS com e sem www.\
  Por quê: Base de segurança e requisito de navegador.\
  Fonte: [Google, HTTPS como sinal de ranqueamento (blog, 2014)](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)

- [ ] **HOS-16 · Obrigatório.** Selecionar uma versão de PHP com suporte ativo.\
  Por quê: Versão sem suporte não recebe correção de segurança.\
  Fonte: [PHP, versões com suporte](https://www.php.net/supported-versions.php)

- [ ] **HOS-17 · Recomendado.** Desligar a listagem de diretórios.\
  Por quê: Evita expor arquivos que não deveriam ser públicos.\
  Fonte: [OWASP, HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)

- [ ] **HOS-18 · Recomendado.** Ligar logs de acesso e de erro com retenção.\
  Por quê: Sem log não se descobre como alguém entrou.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **HOS-19 · Obrigatório.** Ativar um backup fora do servidor, pelo checklist de backup.\
  Por quê: O backup no mesmo servidor some junto com ele.\
  Fonte: [CISA, Back Up Business Data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
