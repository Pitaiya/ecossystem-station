---
id: technical-debt
title: Análise de débitos técnicos
type: domain
tags: [technical-debt, scanners, ci]
repos: [parrot, gem-debt-scanner, ms-debt-manager, ms-auto-fixer, ms-database-scanner, contracts]
---

# Análise de débitos técnicos

Débito técnico é tudo que encarece mudanças futuras num serviço. A Pitaiya separa dois caminhos. O **scan na CI** detecta os débitos **não intencionais**, a partir do repositório. Os débitos **intencionais** (aqueles que a equipe sabe que está assumindo) são registrados pelo app web do `twig` e pelo CRUD do `ms-debt-manager`, que também mostra os não intencionais.

## Como o scan funciona

- O [`parrot`](parrot.md) roda na CI do cliente, lê `.parrot` ou `service.yaml`, carrega os scanners instalados e monta o relatório. Ele não tem lógica de detecção.
- Os scanners são gems em repos próprios com o prefixo `gem-`. Hoje existe o `gem-debt-scanner`, com dois checks: `overdue-debt` (anotações `TODO(debt: AAAA-MM-DD)` com prazo vencido) e `missing-ci-workflow` (repo sem workflow do GitHub Actions).
- Os scanners **orquestram ferramentas existentes** e normalizam a saída. Só o que usa contexto do serviço é código próprio.
- A saída é um **achado** padronizado: serviço, check, severidade, título, mensagem, localização, evidência, criticidade, dependências e um `fingerprint` estável. O `fingerprint` não usa número de linha, então o achado não "muda" quando o código se desloca. O formato está em `contracts` (`schemas/scan-report`), com campos obrigatórios e valores de `severity` ainda propostos.

## Débitos novos em Pull Request

Em PR, o `parrot` compara o commit base com o do PR por `fingerprint` e marca cada achado como `new` ou `existing`. Se não conseguir ler o commit base, os achados ficam sem a marca e o relatório traz um aviso. Só os scans da branch padrão valem como estado oficial dos débitos.

## Comentários e bloqueio no PR

O comentário no PR e o bloqueio de merge são feitos **do lado do servidor**, por uma integração com o GitHub configurada na web, e não pelo job de CI. O job nunca falha por causa de achados. A configuração não fica em arquivo no repo do cliente. Veja [integrações](integrations.md).

## Envio ao manager

O scanner entrega os achados ao `ms-debt-manager` por HTTP, autenticado pela chave de API do cliente e pela identidade do repositório fornecida pela CI. Sem conexão (por exemplo, em PRs de fork, que não recebem secrets), o scan grava o relatório e usa o resumo do job. O `ms-debt-manager` recebe o estado completo a cada scan e decide o que é novo ou resolvido.

## Onde ficam os resultados dos scans

A decisão, confirmada pelo responsável pelo `ms-debt-manager` na [ADR-0002](https://pitaiya.atlassian.net/wiki/x/BYAd), separa dois armazenamentos:

- O **relatório bruto** de cada execução vai para um **bucket** (Cloudflare R2, com o código escrito contra a API do S3) com **expiração** por prefixo, por exemplo prefixos separados para PRs (vida curta) e para a branch padrão (mais longa). Falta verificar que o R2 suporta a expiração por prefixo. Serve para prévia de PR, auditoria e reprocessamento. O `parrot` não recebe credencial do bucket: quem grava é o `ms-debt-manager`.
- O **estado dos débitos** (achados normalizados, `fingerprint`, situação, histórico, débitos aceitos) fica no banco do manager (PostgreSQL) e **não expira**. Um bucket com expiração não serve a isso, porque o débito precisa de consulta e de ciclo de vida.

Os relatórios têm caminhos e trechos do repo do cliente, então são dado do cliente: o bucket é privado e a expiração também reduz a retenção. Nada disso vai para o `service.yaml`, que guarda só fatos estáveis. Os prazos, o layout das chaves e o contrato ficam em aberto e devem ir para `contracts`.

## Prioridade

O scanner não calcula prioridade. Ele só copia a criticidade declarada e as dependências diretas do serviço para cada achado. A priorização real considera a criticidade (declarada ou inferida), o grafo de relações entre serviços (mantido pelo `ms-context-manager`) e as métricas de produção (do gateway de [observação](observability.md)). A criação de um card no Jira a partir de um débito já leva a criticidade.

## Checks planejados

Dependências vulneráveis (OSV-Scanner), dependências defasadas (deps.dev, endpoint a confirmar), `TODO`/`FIXME` antigos pela idade no git e desvio entre o `service.yaml` e o repo. Os que dependem do histórico de execuções da CI (pipeline lento, testes instáveis, cobertura) vêm depois.

## Outros componentes

- `ms-auto-fixer`: scaffold em Python e LangChain, ligado às sugestões de correção.
- `ms-debt-manager`: scaffold em Go e Chi, com PostgreSQL (`pgx`, `sqlc` e goose) e R2 para os relatórios. Veja a [stack](stack-managers.md).
- `ms-database-scanner`: verificação de bancos relacionais (consultas, latência, normalização). Tem escopo e dono próprios, e **não faz parte** da família `parrot`.
- A criticidade em alertas não é um scanner do `parrot`: é um módulo do `worker-alert-broker`. Veja [observação e alertas](observability.md).

O repo `contracts` guarda os contratos compartilhados, entre eles o do relatório de scan. Veja a [visão do produto](ecosystem.md).
