---
id: knowledge
title: Conhecimento e interfaces
type: domain
tags: [knowledge, context, interfaces, criticality]
repos: [ms-context-manager, desktop-app, web-app, parrot, sdk-writer]
---

# Conhecimento e interfaces

O `ms-context-manager` é o controle de **documentação e contexto** dos repositórios do cliente. Ele gera e mantém, **no repositório do cliente**, arquivos que descrevem os serviços:

- `service.yaml`, com fatos do serviço (`id`, `criticality`, `dependencies` e outros), preenchido também com resultados de scans;
- `.parrot`, a configuração dos scanners (ver [o parrot e a configuração](parrot.md));
- documentos Markdown com frontmatter YAML (metadados) que ajudam, por exemplo, na análise de alertas.

## Escritor único

Os scanners nunca escrevem no repositório do cliente. O `ms-context-manager`, por meio do **`sdk-writer`**, é o único escritor desses arquivos e entrega as mudanças por Pull Request, pelo [`ms-integrations`](integrations.md). O `sdk-writer` é uma **biblioteca** (repo criado, só com o desenho, linguagem proposta Go) que entrega os métodos de escrita: ela recebe a árvore do repo, aplica as mudanças em memória e devolve um conjunto de mudanças (arquivos a criar, alterar ou apagar). Ela não grava no disco nem fala com o GitHub: quem a usa aplica o resultado. Preserva comentários e texto humano, não sobrescreve campos declarados pelo usuário sem pedido explícito, é idempotente e versionada por `schema_version`. O `desktop-app` não a importa: ele passa pelo `ms-context-manager`, e o `parrot` só lê e valida. O **formato** dos arquivos deve ficar em `contracts`, e o SDK o implementa.

## Grafo de serviços e criticidade

O `service.yaml` declara as dependências diretas de cada serviço. O `ms-context-manager` mantém o **grafo** de relações entre todos os serviços do cliente, o que um repo isolado não consegue ver. O `desktop-app` apresenta documentos, repos locais e esse grafo.

Cada serviço pode ter uma **criticidade** (`low`, `medium`, `high` ou `critical`, padrão `medium`), declarada pelo usuário no `service.yaml` ou inferida pelo sistema. Ela pesa principalmente nos [alertas](observability.md) e também na priorização de [débitos](technical-debt.md).

## Interfaces

O `desktop-app` lê documentos e trabalha com repos locais, mostrando relações. O `web-app` cobre integrações, configurações e o CRUD de débitos acessíveis pelo navegador.

As bases atuais são Go e Chi para o `ms-context-manager`, Electron, React e TypeScript para o desktop e React e TypeScript para a web. O formato final, o armazenamento e os contratos do contexto do cliente ainda precisam ser definidos. O frontmatter desta Station serve à navegação de contribuidores e seus agentes. Veja a [visão do produto](ecosystem.md).
