---
id: integrations
title: Integrações com GitHub e Jira
type: domain
tags: [integrations, github, jira]
repos: [web-app, ms-debt-manager, ms-auto-fixer, ms-context-manager, parrot]
---

# Integrações com GitHub e Jira

Vários componentes precisam falar com o GitHub: o `ms-debt-manager` (comentários e bloqueio em PR), o `ms-auto-fixer` (abrir PRs com correções) e o `ms-context-manager` (entregar por PR as mudanças nos arquivos de contexto). Para não repetir credenciais e tratamento de limites em cada serviço, o desenho prevê um **ponto único de integração**, o `worker-integrations`. Ele ainda não tem repo.

## Desenho

- O `worker-integrations` guarda as credenciais de um **GitHub App**, instalado pelo cliente, e traduz **comandos de alto nível** em chamadas ao GitHub: comentar num PR, atualizar um comentário, criar um Check Run, abrir um PR com arquivos.
- Os comandos são **idempotentes** (um comentário é atualizado no lugar, não repetido), e os outros serviços os enviam por fila ou HTTP com nova tentativa, para a queda do worker não perder pedidos.
- Cada provedor tem seu adapter (GitHub hoje, Jira depois). O contrato dos comandos deve ficar em `contracts`.

## Comentários e bloqueio em PR

Quem posta o comentário é a integração, não o scanner na CI. O resumo dos débitos novos do PR é um comentário atualizado no lugar, e comentários na linha do achado são possíveis quando há localização. O **bloqueio de merge** é um **Check Run** criado pela integração, configurado na web. O job de CI do cliente nunca falha por causa de achados. Veja [débitos técnicos](technical-debt.md).

Um limite conhecido: PRs vindos de forks não recebem secrets na CI, então nesses casos o scan não consegue enviar os achados ao servidor e usa só o resumo do job.

## Jira

Um débito pode virar um card no Jira, já com a criticidade. A integração é configurada no `web-app`, que também é onde o cliente liga e ajusta os comentários e o bloqueio em PR. O contrato dessa criação ainda precisa ser definido.

## Em aberto

O repo, o dono e o nome definitivo do `worker-integrations`, o contrato dos comandos, o modelo de instalação do GitHub App e a configuração por projeto no `web-app`.
