---
id: observability
title: Observação e alertas
type: domain
tags: [observability, alerts, metrics]
repos: [observer, ms-provider, worker-alert-broker, ms-diagnostics, ms-auto-fixer, twig]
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

- O `observer` roda no **cluster do cliente** e monitora os serviços de lá. Ele **envia** os dados para fora (push), em vez de a Pitaiya entrar no cluster. Como roda no ambiente do cliente, seu código é tratado como **público**: ele é um esqueleto que só fala com as APIs da Pitaiya. A identidade e a autorização vêm do certificado e da chave de API do cliente, ambos secretos. O `observer` **detecta alertas e coleta métricas**.
- O `ms-provider` distribui o observer e concentra tudo que é autenticação: empresas, certificados, chaves de API e revogação. O observer **assina cada requisição** com a chave do certificado. Não há mTLS, porque o Render e a Cloudflare encerram o TLS antes da aplicação. Os formatos estão em `contracts`.
- O **gateway** (`ms-vigilant`, repo criado, sem código) é o único que conversa com o observer. Ele guarda as métricas em **bucket**, organizadas por empresa, projeto, serviço e data, e publica eventos na **fila**. Os demais serviços consomem o bucket e a fila, e nenhum deles conversa com o observer.
- O `worker-alert-broker` consome a fila e encaminha os alertas.
- O `ms-diagnostics` analisa os alertas. O diagnóstico também pode alimentar o fluxo de [débitos técnicos](technical-debt.md).
- O `ms-auto-fixer` pode propor correções abrindo Pull Requests, com ajuda das [integrações](integrations.md).
- O app web do `twig` é a interface para integrações e regras de usuário nesse fluxo.

**Pessoas e software.** A autenticação do observer é a de software. Quem usa os apps entra com e-mail e senha pelo **Firebase Auth**, e o `ms-provider` guarda organizações, membros e papéis (dono e membro), conferindo o token do Firebase. Isso ainda não está implementado.

## Criticidade nos alertas

A criticidade do serviço pesa principalmente aqui. Ela vem do `service.yaml` (declarada pelo usuário) ou é inferida pelo sistema, a partir do grafo de serviços e das métricas. Veja [conhecimento](knowledge.md).

A interpretação é um módulo Elixir **puro** do `worker-alert-broker` (`Criticality.assess/3`), sem I/O nem regra de negócio:

1. o broker recebe o alerta e busca o grafo de serviços (e, quando existirem, as métricas);
2. o módulo devolve o **nível efetivo** e os **motivos**;
3. o broker lê a avaliação e **decide o que acionar** pela regra de negócio.

Os sinais, nesta ordem, todos determinísticos e explicáveis:

- **declarada**: a `criticality` do serviço (`medium` se ele não está no grafo);
- **raio de impacto**: quem depende do serviço o eleva. Um dependente a `h` saltos vale o próprio nível rebaixado `h` vezes, então um dependente `critical` deixa o serviço em `high` no mínimo, e a dois saltos em `medium`;
- **cascata**: dois ou mais serviços vizinhos (até 2 saltos, nos dois sentidos) com alertas abertos elevam um nível;
- **tipo do alerta**: `unavailable` eleva um nível.

O resultado nunca fica abaixo do nível declarado nem passa de `critical`. Tráfego, duração, recorrência e estado do serviço ficam para depois e dependem do `ms-vigilant`. Isso **não tem relação com o `parrot`**, que é só da CI. A avaliação leva um `api_version`. O formato do payload ainda é rascunho e deve ir para `contracts`: o módulo `Input` é o único que o conhece.

## Estado e pontos em aberto

As bases atuais são scaffolds: `observer` e `ms-provider` em Go, `worker-alert-broker` em Elixir e `ms-diagnostics` em Python, FastAPI e LangChain. Seguem em aberto:

- confirmar os campos dos eventos e das métricas, já propostos em `contracts` (`observer-batch`);
- o formato dos objetos do bucket e a persistência dos demais serviços;
- onde hospedar o `ms-provider` e o banco dele, quem cadastra as empresas, os limites do plano e como o `ms-vigilant` verifica as requisições;
- a divisão exata entre processos e os destinos de deploy.
