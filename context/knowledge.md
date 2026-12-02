---
id: knowledge
title: Conhecimento e interfaces
type: domain
tags: [knowledge, context, interfaces, criticality]
repos: [ms-context-manager, desktop-app, web-app, parrot, sdk-writer]
---

# Conhecimento e interfaces

O `ms-context-manager` é o controle de **documentação e contexto** dos repositórios do cliente. Ele gera e mantém, **no repositório do cliente**, arquivos que descrevem os serviços:

- `service.yaml`, com fatos estáveis do serviço (`id`, `criticality`, `dependencies` e outros). O resultado de cada scan **não** vai para ele (veja [débitos técnicos](technical-debt.md));
- documentos Markdown com frontmatter YAML (metadados) que ajudam, por exemplo, na análise de alertas.

## Escritor único

Os scanners nunca escrevem no repositório do cliente. O `ms-context-manager`, por meio do **`sdk-writer`**, é o único escritor desses arquivos e entrega as mudanças por Pull Request, pelo [`ms-integrations`](integrations.md). O `sdk-writer` é uma **biblioteca** em **Go** (repo criado e em implementação: já lê, edita e cria o `service.yaml` e os documentos de contexto; faltam o binário para o `desktop-app`, as migrações e remover ou mover documentos) que entrega os métodos de escrita: ela recebe a árvore do repo, aplica as mudanças em memória e devolve um conjunto de mudanças (arquivos a criar, alterar ou apagar). Ela não grava no disco nem fala com o GitHub: quem a usa aplica o resultado. Preserva comentários e texto humano, não sobrescreve campos declarados pelo usuário sem pedido explícito, é idempotente e versionada por `schema_version`. O `desktop-app`, em TypeScript, não a importa: para o que a Pitaiya escreve no repo do cliente ele passa pelo `ms-context-manager`, e para editar uma cópia **local** chama o binário `sdk-writer`, empacotado no app (quem decide commitar é a pessoa). O `ms-context-manager` segue como único escritor **automatizado**. O `parrot` só lê e valida. O `.parrot`, a configuração dos scanners (veja [o parrot e a configuração](parrot.md)), é gerado pelo próprio `parrot` e fica fora do SDK. O **formato** dos arquivos deve ficar em `contracts`, e o SDK o implementa.

## Documentos de contexto

Os documentos Markdown ficam na pasta que o usuário declara em `context.docs_dir` no `service.yaml` (padrão `docs/`; se o campo faltar, o SDK usa `docs/` e avisa). Um `.md` só conta se o frontmatter tiver `id` e `type`. Os tipos iniciais são `service` (visão do serviço), `runbook` (com a lista `alerts` dos alertas que atende) e `interface` (ligada a uma entrada de `interfaces` do `service.yaml` e, opcionalmente, ao arquivo da spec). Todos têm `service` obrigatório e podem ter `tags`, `owners` e `status`. As relações do grafo vão em `links`, um mapa por tipo (`documents`, `depends_on`, `affects`) com ids de alvo; um documento de outro repo se escreve `servico:documento`. No MVP o corpo é só humano. O formato completo está em `docs/frontmatter.md` do repo `sdk-writer`.

## Grafo de serviços e criticidade

O `service.yaml` declara as dependências diretas de cada serviço. O `ms-context-manager` mantém o **grafo** de relações entre todos os serviços do cliente, o que um repo isolado não consegue ver. O `desktop-app` apresenta documentos, repos locais e esse grafo.

Cada serviço pode ter uma **criticidade** (`low`, `medium`, `high` ou `critical`, padrão `medium`), declarada pelo usuário no `service.yaml` ou inferida pelo sistema. Ela pesa principalmente nos [alertas](observability.md) e também na priorização de [débitos](technical-debt.md).

## Interfaces

O `desktop-app` lê documentos e trabalha com repos locais, mostrando relações. O `web-app` cobre integrações, configurações e o CRUD de débitos acessíveis pelo navegador.

As bases atuais são Go e Chi para o `ms-context-manager`, com PostgreSQL para o que o serviço guarda (veja a [stack](stack-managers.md)), Electron, React e TypeScript para o desktop e React e TypeScript para a web. O formato final e os contratos do contexto do cliente ainda precisam ser definidos. O frontmatter desta Station serve à navegação de contribuidores e seus agentes. Veja a [visão do produto](ecosystem.md).
