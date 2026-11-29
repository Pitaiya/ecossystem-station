---
id: observability
title: Observação e alertas
type: domain
tags: [observability, alerts, metrics]
repos: [observer, ms-provider, worker-alert-broker, ms-diagnostics, ms-auto-fixer, web-app]
---

# Observação e alertas

O objetivo é facilitar o encaminhamento dos sinais de saúde dos serviços e ajudar a equipe a identificar os alertas que exigem atenção.

## Fluxo desenhado

```
cluster do cliente              lado da Pitaiya
  observer ──(push)──► gateway ──► bucket (métricas)
                          └──────► fila ──► worker-alert-broker ──► ms-diagnostics ──► ms-auto-fixer
                                                                                         (abre PRs)
```

- O `observer` roda no **cluster do cliente** e monitora os serviços de lá. Ele **envia** os dados para fora (push), em vez de a Pitaiya entrar no cluster. Como roda no ambiente do cliente, seu código é tratado como **público**: ele é um esqueleto que só fala com as APIs da Pitaiya. A identidade e a autorização vêm do certificado e da chave de API do cliente, ambos secretos.
- O `ms-provider` distribui o observer e gere os certificados.
- O **gateway** (`ms-vigilant`, desenhado, ainda sem repo) é o único que conversa com o observer. Ele guarda as métricas em **bucket**, organizadas por empresa, projeto, serviço e data, e publica eventos na **fila**. Os demais serviços consomem o bucket e a fila, e nenhum deles conversa com o observer.
- O `worker-alert-broker` consome a fila e encaminha os alertas.
- O `ms-diagnostics` analisa os alertas. O diagnóstico também pode alimentar o fluxo de [débitos técnicos](technical-debt.md).
- O `ms-auto-fixer` pode propor correções abrindo Pull Requests, com ajuda das [integrações](integrations.md).
- O `web-app` é a interface para integrações e regras de usuário nesse fluxo.

## Criticidade nos alertas

A criticidade do serviço pesa principalmente aqui. Ela vem do `service.yaml` (declarada pelo usuário) ou é inferida pelo sistema, a partir do grafo de serviços e das métricas. Veja [conhecimento](knowledge.md) e [o parrot e a configuração](parrot.md).

## Estado e pontos em aberto

As bases atuais são scaffolds: `observer` e `ms-provider` em Go, `worker-alert-broker` em Elixir e `ms-diagnostics` em Python, FastAPI e LangChain. Seguem em aberto:

- o formato dos eventos e das métricas, que deve ir para `contracts`;
- o formato dos objetos do bucket e a persistência dos demais serviços;
- o desenho da autenticação do observer (certificado emitido pelo `ms-provider` e chave de API) em detalhe;
- a divisão exata entre processos e os destinos de deploy.
