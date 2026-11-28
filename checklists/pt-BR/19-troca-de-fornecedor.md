# Troca de fornecedor ou encerramento do site

É na troca de fornecedor que o dono costuma descobrir que o domínio, o GA4 ou o Perfil da Empresa estão no nome de outra pessoa.

Arquivo gerado a partir de `data/checklists/19-troca-de-fornecedor.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Propriedade

- [ ] **FOR-01 · Obrigatório.** Confirmar domínio no nome do dono e senha do registrador com o dono.\
  Por quê: É o ativo mais difícil de recuperar.\
  Fonte: [Registro.br, regras do domínio .br](https://registro.br/dominio/regras/) · [ICANN, lembretes de renovação (ERRP)](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)

- [ ] **FOR-02 · Obrigatório.** Listar todos os acessos (hospedagem, CMS, Cloudflare, Search Console, GA4, Perfil da Empresa, e-mail, redes) e transferir a propriedade.\
  Por quê: Acesso de administrador não é propriedade.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **FOR-03 · Recomendado.** Conferir em nome de quem estão as licenças de tema e plugins.\
  Por quê: Licença do fornecedor pode ser cancelada.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **FOR-04 · Recomendado.** Conferir em nome de quem estão contas de anúncio e pixels.\
  Por quê: Histórico de campanha é do dono.\
  Fonte: boa prática, sem documentação oficial específica.

## Saída

- [ ] **FOR-05 · Obrigatório.** Exportar backup completo e conteúdo antes do fim do contrato.\
  Por quê: Depois do fim, o fornecedor pode apagar.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **FOR-06 · Obrigatório.** Remover os usuários do fornecedor anterior e trocar as senhas.\
  Por quê: Fecha o acesso antigo.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **FOR-07 · Obrigatório.** Revogar chaves de API e integrações.\
  Por quê: Integração esquecida continua com acesso.\
  Fonte: boa prática, sem documentação oficial específica.

## Encerramento

- [ ] **FOR-08 · Recomendado.** Ao fechar o site, manter o domínio registrado e redirecionar ou responder 410.\
  Por quê: Domínio solto pode ser comprado e usado por outro.\
  Fonte: [Google, como os códigos HTTP afetam o rastreamento](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
