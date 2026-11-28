[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Correções, fontes novas e avisos de item desatualizado são bem-vindos pelas
[Issues do GitHub](https://github.com/LucasFerrazSEO/website-seo-geo-checklists/issues)
ou por pull request.

## Regras para os itens

1. **Uma ação verificável por item.** Alguém precisa conseguir dizer "feito"
   ou "não feito". "Melhorar a segurança" não é item; "Ativar autenticação em
   dois fatores na conta do registrador" é.
2. **Fonte primária quando houver documentação**: o fabricante, o órgão de
   padrão ou a lei (Google, Cloudflare, OWASP, NIST, ICANN, Registro.br,
   CERT.br, W3C, WordPress, planalto.gov.br). Post de blog e página de
   marketing não são fonte. Item sem documentação oficial fica como boa
   prática, com a lista `fontes` vazia.
3. **O porquê cabe em uma linha** e diz uma consequência, não uma opinião.
4. **Nenhum número sem fonte.** Nenhuma promessa de posição, citação por IA
   ou resultado.
5. **Nenhum nome de agência ou consultor de SEO**, e nenhuma ferramenta paga
   como requisito. Ferramentas abertas ficam no
   [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools).
6. **Texto sempre com a forma plena** ("para", "em um"), nunca contração
   coloquial ("pra", "num"). O validador confere.

## Como mudar um checklist

1. Edite só `data/checklists/*.yml` e, se precisar, `data/sources.yml` (com
   a data da conferência da fonte em `conferida_em`).
2. Item novo entra no fim da etapa. Nunca renumere IDs existentes: se for
   inserir no meio, abra uma issue antes para combinar.
3. Rode:

   ```bash
   python scripts/validate.py
   python scripts/build.py
   ```

4. Faça o commit do YAML junto com os arquivos gerados.
