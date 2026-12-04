# Handoff institucional

A Pitaiya organiza suas aplicações, serviços e contratos em repositórios independentes. A Station reúne as orientações de contribuição e o contexto que conecta esses repositórios. Cada pessoa escolhe como especificar e conduzir sua tarefa, dentro do fluxo de mudanças: task no Jira, ADR quando couber e um Pull Request por task em cada repo.

- Antes de alterar algo, siga [começar uma tarefa](task.md) e a [verificação de ambiente](environment.md).
- Consulte as [convenções de contribuição](../README.md#convenções-de-contribuição) para os padrões recomendados de branches e commits.
- Use o padrão do template para `AGENTS.md`. Registre particularidades no handoff do repo.
- Ao encerrar cada tarefa, confira se o contexto ficou atualizado. Registre mudanças duráveis de um serviço em `docs/` no próprio repo. Atualize `service.yaml` se os metadados técnicos mudarem. Atualize [o contexto da Station](../context/index.md) quando a tarefa alterar o produto ou relações entre repos.
- Use frontmatter `repos` com IDs do `workspace.yaml` nas notas que tratam de serviços específicos. Reserve as notas para contexto útil em tarefas futuras.
- Mantenha contexto institucional privado na Station. Antes de copiar informações para um repo público, confirme que são adequadas para publicação.
- Consulte o [fluxo de entrega por PR](submission.md) quando a pessoa pedir commit, push ou abertura de PR.
- Ao criar ou mudar um formato compartilhado entre serviços (campo do `service.yaml`, frontmatter, payload, evento, comando, relatório), siga o [handoff de contratos](contracts.md).
- Para criar ou padronizar um repo, siga o [guia de configuração](repository-setup.md).
