---
id: context-index
title: Contexto da Pitaiya
type: index
tags: [pitaiya, architecture]
repos: []
---

# Contexto da Pitaiya

Comece pela [visão do produto](ecosystem.md). Escolha depois as notas relevantes para a tarefa.

- [Observação e alertas](observability.md)
- [Análise de débitos técnicos](technical-debt.md)
- [O parrot e a configuração do cliente](parrot.md)
- [Conhecimento e interfaces](knowledge.md)
- [Integrações com GitHub e Jira](integrations.md)
- [Stack do sdk-writer e dos managers](stack-managers.md)
- [Ferramentas e plataformas](tooling.md)

Todas as notas ficam no mesmo diretório. O frontmatter contém `id`, `title`, `type`, `tags` e `repos`. Use `repos: []` para uma nota geral, ou liste um ou mais IDs do [catálogo](../workspace.yaml). Em uma nota de domínio, a relação com um repo indica relevância para leitura. Dependências técnicas ficam no `service.yaml` de cada serviço.

O [README da Station](../README.md#consultar-o-contexto) mostra como obter em JSON os títulos e caminhos das notas antes de abrir o conteúdo.
