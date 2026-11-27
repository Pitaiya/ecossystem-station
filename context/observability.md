---
id: observability
title: Observação e alertas
type: domain
tags: [observability, alerts]
repos: [observer, ms-provider, worker-alert-broker, ms-diagnostics, web-app]
---

# Observação e alertas

O objetivo é facilitar o encaminhamento dos sinais de saúde dos serviços e ajudar a equipe a identificar os alertas que exigem atenção.

- `observer` representa o componente de observação do lado do cliente. A base inicial usa Go e `net/http`.
- `ms-provider` tem no desenho o papel de distribuir imagens e gerir certificados. A base atual usa Go e Chi.
- `worker-alert-broker` representa o encaminhamento de alertas. O scaffold usa Elixir e OTP.
- `ms-diagnostics` é o ponto previsto para análise e diagnóstico. A base usa Python, FastAPI e LangChain.
- `web-app` é a interface prevista para integrações e regras de usuário nesse fluxo.

O desenho menciona gateway e fila. A divisão entre processos, os contratos dos eventos, a persistência e os destinos de deploy seguem em aberto. Veja também [débitos técnicos](technical-debt.md) para o papel previsto das sugestões de correção.
