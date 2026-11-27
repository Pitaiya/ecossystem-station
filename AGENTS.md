# Pitaiya Station

1. Leia `handoff/README.md` para entender as regras institucionais.
2. Consulte `context/index.md` e o frontmatter das notas. Abra apenas as notas relacionadas à tarefa e siga os links relevantes.
3. Identifique os repositórios necessários em `workspace.yaml`. Use `workspace.local.yaml` se existir: verifique primeiro os caminhos mapeados, depois procure apenas nas pastas configuradas em `search_roots`.
4. Confirme que o caminho é a raiz de um clone e que seu `origin` aponta para o mesmo host, organização e repo do catálogo. Aceite URLs GitHub HTTPS ou SSH equivalentes. Se houver vários clones válidos, peça à pessoa para escolher.
5. Se faltar um clone, use `scripts/clone.sh <repo> <destino>` com o caminho que a pessoa escolher. Clone apenas os repos necessários para a tarefa.
6. Dentro de cada repo, leia o `AGENTS.md` local e siga o handoff. Preserve alterações locais e execute Git no repo que você está modificando.

O catálogo define onde está o código. O `service.yaml` do serviço é a fonte dos seus metadados técnicos. As notas da Station explicam relações e decisões entre serviços.

As skills compartilhadas ficam em `.agents/skills/`. Se o harness não as listar, abra o `SKILL.md` correspondente.
