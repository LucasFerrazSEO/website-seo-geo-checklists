# Comprar domínio

Do nome livre ao domínio protegido, registrado no nome do dono e com DNS anotado.

Arquivo gerado a partir de `data/checklists/01-dominio.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Antes de escolher

- [ ] **DOM-01 · Obrigatório.** Conferir se o nome está livre no registro do domínio (Registro.br para .br, registrador para .com e outros).\
  Por quê: Sem isso não há o que registrar.\
  Fonte: [Registro.br, regras do domínio .br](https://registro.br/dominio/regras/)

- [ ] **DOM-02 · Obrigatório.** Pesquisar o nome na base de marcas do INPI, na classe da atividade.\
  Por quê: Marca registrada por outro pode levar à disputa e à perda do domínio.\
  Fonte: [INPI, marcas (busca e guia básico)](https://www.gov.br/inpi/pt-br/servicos/marcas)

- [ ] **DOM-03 · Recomendado.** Conferir o nome empresarial e o nome fantasia já usados no CNPJ.\
  Por quê: Evita usar um nome que já identifica outra empresa.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **DOM-04 · Recomendado.** Conferir se o mesmo @ está livre nas redes que o negócio vai usar.\
  Por quê: Nome igual em todo lugar facilita achar e citar a marca.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **DOM-05 · Recomendado.** Escolher a extensão (.com.br, .com ou outra) pelo público e pelas regras de quem pode registrar.\
  Por quê: O .br tem regras próprias de titularidade.\
  Fonte: [Registro.br, regras do domínio .br](https://registro.br/dominio/regras/)

- [ ] **DOM-06 · Opcional.** Evitar hífen, número e grafia difícil de ditar.\
  Por quê: O domínio é falado em telefone, rádio e conversa.\
  Fonte: boa prática, sem documentação oficial específica.

## Registro

- [ ] **DOM-07 · Obrigatório.** Registrar no CPF ou CNPJ do dono do negócio, nunca no do desenvolvedor ou da agência.\
  Por quê: Quem consta como titular é quem controla o domínio.\
  Fonte: [Registro.br, regras do domínio .br](https://registro.br/dominio/regras/) · [ICANN, lembretes de renovação (ERRP)](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)

- [ ] **DOM-08 · Obrigatório.** Usar e-mail de contato que não dependa do próprio domínio, e um segundo contato.\
  Por quê: Avisos de vencimento chegam a esse e-mail; se o domínio cair, o e-mail cai junto.\
  Fonte: [ICANN, lembretes de renovação (ERRP)](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)

- [ ] **DOM-09 · Obrigatório.** Ativar autenticação em dois fatores na conta do registrador.\
  Por quê: A conta do registrador controla o DNS de tudo.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **DOM-10 · Obrigatório.** Escolher o prazo do registro e ligar a renovação automática com cartão válido.\
  Por quê: Prazo longo e renovação automática reduzem o risco de vencer; não é atalho de SEO.\
  Fonte: [ICANN, lembretes de renovação (ERRP)](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)

- [ ] **DOM-11 · Recomendado.** Ativar a privacidade dos dados do titular quando o registrador oferecer (no .br, conferir o que o Registro.br publica).\
  Por quê: Reduz spam e golpe com os dados do titular.\
  Fonte: [Registro.br, política de privacidade](https://registro.br/politica-de-privacidade/) · [ICANN, RDAP](https://www.icann.org/rdap)

- [ ] **DOM-12 · Recomendado.** Manter o bloqueio de transferência ligado.\
  Por quê: Dificulta a transferência do domínio sem autorização.\
  Fonte: [ICANN, Transfer Policy](https://www.icann.org/en/contracted-parties/accredited-registrars/resources/domain-name-transfers/policy)

- [ ] **DOM-13 · Recomendado.** Guardar acesso, data de vencimento e comprovante em um cofre de senhas da empresa.\
  Por quê: A informação não pode morar só na cabeça de uma pessoa.\
  Fonte: boa prática, sem documentação oficial específica.

## DNS

- [ ] **DOM-14 · Obrigatório.** Decidir onde o DNS vai ficar (registrador, hospedagem ou Cloudflare) e anotar.\
  Por quê: Quem não sabe onde está o DNS não resolve uma queda.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **DOM-15 · Obrigatório.** Apontar os registros A, AAAA ou CNAME para a hospedagem e testar.\
  Por quê: É o que liga o domínio ao site.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **DOM-16 · Obrigatório.** Criar os registros de e-mail (MX, SPF, DKIM, DMARC) pelo checklist de e-mail do domínio.\
  Por quê: E-mail sem autenticação cai no spam ou é falsificado.\
  Fonte: [Google, diretrizes para remetentes de e-mail](https://support.google.com/a/answer/81126)

- [ ] **DOM-17 · Recomendado.** Ativar o DNSSEC no provedor de DNS e conferir o registro DS no registro do domínio.\
  Por quê: Protege contra respostas de DNS falsificadas.\
  Fonte: [Registro.br, regras do domínio .br](https://registro.br/dominio/regras/) · [Cloudflare, DNSSEC](https://developers.cloudflare.com/dns/dnssec/)

- [ ] **DOM-18 · Recomendado.** Criar lembrete próprio 60 e 30 dias antes do vencimento.\
  Por quê: O lembrete do registrador pode ir para um e-mail que ninguém lê.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
