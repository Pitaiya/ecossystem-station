---
id: ecosystem
title: Visão do produto
type: overview
tags: [pitaiya, architecture, product]
repos: []
---

# Visão do produto

A Pitaiya ajuda equipes a acompanhar a saúde e a evolução dos seus serviços. O desenho conecta três frentes: [observação e alertas](observability.md), [análise de débitos técnicos](technical-debt.md) e [gestão de conhecimento](knowledge.md). As [integrações com GitHub e Jira](integrations.md) ligam essas frentes ao dia a dia do cliente.

A Station é a porta de entrada **para quem contribui com a Pitaiya**. Ela guarda contexto de produto, decisões entre repos e orientações para o harness. A gestão de conhecimento é uma capacidade **do produto para quem usa a Pitaiya**. Consulte o [handoff da Station](../handoff/README.md) para entender onde registrar cada tipo de informação.

## O que o cliente recebe

O cliente roda dois componentes no próprio ambiente e mantém arquivos de contexto no próprio repositório:

- o **`observer`**, uma imagem no cluster dele, que monitora os serviços e envia os sinais para fora;
- o **`parrot`**, o CLI e a imagem dos scanners, que roda na CI dele e analisa o repositório;
- os **arquivos de contexto** (`.parrot`, `service.yaml` e documentos Markdown com frontmatter), gerados pelo produto e editáveis pelo cliente. Veja [conhecimento](knowledge.md) e [o parrot e a configuração](parrot.md).

O resto roda do lado da Pitaiya. O cliente não precisa instalar nada além desses componentes.

## Como as peças se encaixam

- Os sinais do observer chegam a um gateway, que guarda métricas e publica eventos numa fila. Um worker encaminha alertas, o diagnóstico os analisa e o `ms-auto-fixer` pode propor correções abrindo Pull Requests.
- Os scanners do `parrot` detectam débitos técnicos na CI e entregam achados padronizados ao `ms-debt-manager`, que registra os débitos e alimenta o CRUD da interface web.
- O `ms-context-manager` cuida da documentação e do contexto dos repos e mantém o grafo de relações entre serviços. O app desktop do `twig` mostra esse grafo.
- A **criticidade** de cada serviço, declarada pelo usuário ou inferida pelo sistema, pesa na priorização, principalmente nos alertas e também nos débitos.
- Um ponto único de integração com o GitHub (e depois o Jira) evita que cada serviço guarde as próprias credenciais. Veja [integrações](integrations.md).

## O que existe e o que está desenhado

| Componente | Papel | Estado |
| --- | --- | --- |
| `observer` | Observação no cluster do cliente | Repo existe, scaffold Go |
| `ms-provider` | Distribui o observer e gere certificados e chaves de API | Primeira versão na `main`, com PostgreSQL, sem deploy |
| `ms-vigilant` | Gateway que recebe do observer, guarda métricas em bucket e publica na fila | Repo criado, sem código |
| `worker-alert-broker` | Consome a fila, interpreta a criticidade dos alertas (módulo Elixir puro) e encaminha | Repo existe, Elixir, com o módulo de criticidade em PR |
| `ms-diagnostics` | Análise e diagnóstico de alertas | Repo existe, scaffold Python |
| `ms-auto-fixer` | Sugere correções e abre PRs | Repo existe, scaffold Python |
| `parrot` | Núcleo, CLI e imagem dos scanners | Repo existe, núcleo funcional |
| `gem-debt-scanner` | Scanner de débitos, plugin do `parrot` | Repo existe, com dois checks |
| `ms-debt-manager` | Registra débitos e sustenta o CRUD | Repo existe, scaffold Go. Stack decidida: Go, Chi e PostgreSQL ([stack](stack-managers.md)) |
| `ms-database-scanner` | Verificação de bancos relacionais | Repo existe. Escopo próprio, fora da família `parrot` |
| `ms-context-manager` | Documentação, contexto e grafo de serviços | Repo existe, scaffold Go. Stack decidida: Go, Chi e PostgreSQL ([stack](stack-managers.md)) |
| `sdk-writer` | Biblioteca que calcula as mudanças nos arquivos de contexto do repo do cliente, para o `ms-context-manager` aplicar. Linguagem: Go (decidida, veja a [stack](stack-managers.md)) | Repo existe, em implementação: já lê, edita e cria o `service.yaml` e os documentos de contexto |
| `twig` | Monorepo dos frontends: web (integrações, configurações e débitos) e desktop (grafo e documentação) | Desenho registrado no repo; o código na `main` ainda é o scaffold Electron |
| `ms-integrations` | Ponto único de integração com GitHub e Jira: guarda credenciais, recebe webhooks e executa comandos dos outros serviços. Antes `worker-integrations` | Desenhado, sem repo |
| `contracts` | Contratos compartilhados | Schemas de `service.yaml`, documentos de contexto e relatório de scan, com exemplos e CI |
| `ms-automation` | No catálogo, papel não registrado nestas notas | Repo existe |

O [catálogo](../workspace.yaml) lista só repos que existem. Os componentes desenhados entram nele quando o repo for criado.

## Decisões entre repos

- Os **contratos** compartilhados (formato do achado, schema da configuração, layout do armazenamento de métricas, comandos de integração) vivem em `contracts`, como JSON Schema com exemplos válidos e inválidos. Já existem `service.yaml`, o frontmatter dos documentos de contexto e o relatório de scan (com campos ainda propostos). O restante ainda fica no código dos repos produtores. Antes de criar ou mudar um formato compartilhado, siga o [handoff de contratos](../handoff/contracts.md).
- O `ms-debt-manager` trata **só de débitos técnicos**. O cruzamento de scan e métricas acontece fora dos scanners.
- Os scanners **nunca escrevem no repositório do cliente**. O `ms-context-manager`, via `sdk-writer`, é o único escritor dos arquivos de contexto e entrega as mudanças por Pull Request.
- O `observer` é tratado como código público. A segurança vem das credenciais do cliente, não de esconder o código.
- Os repos de scanners seguem o prefixo `gem-` e são carregados pelo `parrot`.
- O `sdk-writer`, o `ms-context-manager` e o `ms-debt-manager` usam Go e, os dois serviços, Chi e PostgreSQL, com um banco por serviço. Um serviço não acessa o banco do outro. Veja a [stack](stack-managers.md).

## Em aberto

O deploy usa [Render e Cloudflare](tooling.md), mas o destino de cada serviço, o licenciamento e o empacotamento por módulo ainda precisam ser decididos. Seguem também em aberto o formato dos eventos, a persistência dos demais serviços (a stack do `ms-context-manager` e do `ms-debt-manager` já está decidida), o nome e o dono dos componentes desenhados e os contratos que ainda faltam em `contracts`. Para nomes, stacks e limites dos componentes, use o desenho mais recente e os repos atuais. O `service.yaml` de cada repo e o código confirmam a situação técnica.
