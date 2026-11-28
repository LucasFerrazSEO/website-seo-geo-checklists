# Backup e restauração

Base dos checklists de segurança, site hackeado e manutenção emergencial. Backup só conta depois do teste de restauração.

Arquivo gerado a partir de `data/checklists/12-backup-e-restauracao.yml`. Corrija o YAML, não este arquivo.

Prioridades: **Obrigatório** (sem ele o site corre risco direto), **Recomendado** (boa prática com ganho claro) e **Opcional** (depende do caso).

## Escopo

- [ ] **BKP-01 · Obrigatório.** Listar o que entra: arquivos, banco, configurações, zona de DNS, regras da Cloudflare e e-mails.\
  Por quê: Backup só do site não restaura o resto.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **BKP-02 · Recomendado.** Seguir a regra 3-2-1 (três cópias, duas mídias, uma fora do local).\
  Por quê: Régua simples e conhecida.\
  Fonte: [CISA, Back Up Business Data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

## Frequência

- [ ] **BKP-03 · Recomendado.** Definir a frequência pelo ritmo de mudança (diária para loja ou blog ativo).\
  Por quê: O que mudou depois do último backup se perde.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **BKP-04 · Recomendado.** Manter retenção de pelo menos 30 dias.\
  Por quê: Invasão silenciosa só aparece depois.\
  Fonte: boa prática, sem documentação oficial específica.

## Onde

- [ ] **BKP-05 · Obrigatório.** Guardar uma cópia fora do servidor e fora da conta da hospedagem.\
  Por quê: Conta suspensa ou invadida leva o backup junto.\
  Fonte: [CISA, Back Up Business Data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

- [ ] **BKP-06 · Recomendado.** Criptografar a cópia externa.\
  Por quê: Backup tem dado pessoal e senha.\
  Fonte: boa prática, sem documentação oficial específica.

## Rotina

- [ ] **BKP-07 · Obrigatório.** Fazer backup antes de toda atualização.\
  Por quê: Permite desfazer em minutos.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **BKP-08 · Recomendado.** Configurar alerta de falha de backup.\
  Por quê: Falha sem aviso só aparece no dia em que o backup faz falta.\
  Fonte: boa prática, sem documentação oficial específica.

## Restauração

- [ ] **BKP-09 · Obrigatório.** Testar a restauração a cada trimestre em ambiente separado e cronometrar.\
  Por quê: Só o teste prova que funciona.\
  Fonte: [CISA, Back Up Business Data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

- [ ] **BKP-10 · Recomendado.** Escrever o passo a passo da restauração.\
  Por quê: Na emergência ninguém lembra a ordem.\
  Fonte: boa prática, sem documentação oficial específica.

- [ ] **BKP-11 · Recomendado.** Exportar a zona de DNS e as configurações da Cloudflare.\
  Por quê: Refazer DNS de memória derruba serviço.\
  Fonte: boa prática, sem documentação oficial específica.

---

Parte de [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists). Conteúdo sob CC BY 4.0, por [Lucas Ferraz](https://lucasferraz.com).
