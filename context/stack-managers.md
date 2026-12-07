---
id: stack-managers
title: Stack do sdk-writer e dos managers
type: domain
tags: [stack, go, postgresql, adr]
repos: [sdk-writer, ms-context-manager, ms-debt-manager]
---

# Stack do `sdk-writer` e dos managers

O `sdk-writer`, o `ms-context-manager` e o `ms-debt-manager` têm a stack definida em duas ADRs, no Confluence (espaço CMED): a [ADR-0001](https://pitaiya.atlassian.net/wiki/x/AoAU) (linguagem e framework HTTP) e a [ADR-0002](https://pitaiya.atlassian.net/wiki/x/BYAd) (persistência). Elas trazem as opções comparadas, os prós e contras e os riscos. Esta nota guarda só o resultado, para quem trabalha nesses repos. A ADR-0001 também traz o padrão de ADR usado nas próximas.

## Decisões

| Área | Decisão |
| --- | --- |
| Linguagem | Go, nos três componentes |
| Framework HTTP | Chi, no `ms-context-manager` e no `ms-debt-manager`. O `sdk-writer` é uma biblioteca e não expõe HTTP |
| Banco | PostgreSQL, com um banco lógico por serviço. Um serviço não acessa o banco do outro |
| Acesso a dados | `pgx` (driver nativo) e `sqlc`, sem ORM |
| Migrações | goose, com a mesma ferramenta nos dois serviços e uma pasta `db/migrations/` em cada um. O goose migra por um `*sql.DB` aberto com o adaptador `stdlib` do `pgx` |
| Armazenamento de objetos | Cloudflare R2 em produção, com o código escrito contra a API do S3. No desenvolvimento local, SeaweedFS (`weed mini`), que substituiu o MinIO na [ADR-0006](https://pitaiya.atlassian.net/wiki/spaces/CMED/pages/4718594) |

Não entram por enquanto banco de grafos, Redis, broker de mensagens nem motor de busca. A decisão será revista quando houver uma necessidade concreta.

## Arquitetura interna dos managers

A [ADR-0005](https://pitaiya.atlassian.net/wiki/spaces/CMED/pages/4161538) define a organização do código do `ms-context-manager` e do `ms-debt-manager`: princípios da Clean Architecture, com pacotes por domínio em `internal/` e sem pastas por camada. O domínio não depende de infraestrutura. O resumo das regras e os pacotes previstos ficam no `handoff/README.md` de cada repo.

## Ambiente local

A [ADR-0006](https://pitaiya.atlassian.net/wiki/spaces/CMED/pages/4718594) troca o MinIO da ADR-0002 pelo SeaweedFS, porque o MinIO foi descontinuado e as imagens saíram do Docker Hub. O resto da ADR-0002 continua valendo. O `ms-debt-manager` sobe o PostgreSQL e o SeaweedFS com `make up`, e os passos ficam no README dele. O `ms-context-manager` adota o mesmo arranjo quando montar o ambiente local dele.

## Pontos que pesaram

- O `sdk-writer` já estava implementado em Go, e o `ms-context-manager` o importa como módulo, sem cruzar processo. O app desktop do `twig` não usa o SDK nesta fase e, se vier a editar metadados, chamará o binário. Veja [conhecimento e interfaces](knowledge.md).
- O estado dos débitos é relacional (ciclo de vida, histórico, filtros, transação na ingestão), e o PostgreSQL permite reforçar o isolamento entre clientes com row-level security. Veja [análise de débitos técnicos](technical-debt.md).
- O grafo de serviços de cada cliente é pequeno e cabe no banco relacional, com consulta recursiva a poucos saltos.
- O trabalho principal do `ms-debt-manager` é por conjunto e em lote (comparação por `fingerprint`, ingestão de milhares de achados), o que o SQL explícito do `pgx` e do `sqlc` expressa melhor que um ORM.

## Riscos registrados nas ADRs

- A expiração por prefixo no R2, de que a análise de débitos depende, ainda não foi verificada.
- O volume real de scans é desconhecido. A conclusão de que um único nó de PostgreSQL basta é uma estimativa.
- A edição de YAML do `sdk-writer` (`internal/yamlx`) é por trechos de texto, só em chaves de nível superior, e perde comentários dentro de um bloco reescrito.

## Fora desta nota

Esta nota cobre só a escolha das tecnologias. A infraestrutura de deploy segue em aberto na [visão do produto](ecosystem.md). Nova ADR de stack: registre-a no Confluence e atualize esta nota.
