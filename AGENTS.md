# Pitaiya Station

1. Leia `handoff/README.md` para entender as regras institucionais.
2. Antes de alterar qualquer coisa, siga `handoff/task.md`: identifique quem está trabalhando (se faltar informação, pergunte), tenha a task do Jira, decida sobre a ADR (em feature, crie, a menos que a pessoa não queira) e verifique o ambiente com `python scripts/check_env.py --repo <id>`. Se algo obrigatório faltar, inclusive o MCP do Atlassian, só prossiga depois que a pessoa conectar ou disser claramente que não vai conectar ou usar.
3. Consulte `context/index.md` ou rode `python scripts/context.py --general` e `python scripts/context.py --repo <id>` para obter caminhos e títulos em JSON. Abra apenas as notas relacionadas à tarefa e siga os links relevantes.
4. Identifique os repos necessários em `workspace.yaml` e use `bash scripts/locate.sh <repo>`. Se houver vários clones válidos, peça à pessoa para escolher. Se o script estiver indisponível, consulte `workspace.local.yaml` e confirme a raiz do clone e seu `origin` HTTPS ou SSH.
5. Se faltar um clone, use `scripts/clone.sh <repo> <destino>` quando a pessoa autorizar o clone e escolher o destino. Traga apenas os repos necessários para a tarefa.
6. Dentro de cada repo, leia o `AGENTS.md` local e siga o handoff. A pessoa define o fluxo de trabalho e autoriza operações que alteram Git ou GitHub. Para entrega, consulte `handoff/submission.md`: um Pull Request por task em cada repo afetado, aberto só quando a pessoa pedir.
7. Antes de encerrar cada tarefa, revise o contexto do serviço em `docs/` e o de produto ou entre repos em `context/` da Station. Atualize os arquivos afetados e confira se o `service.yaml` ainda descreve os fatos técnicos.

O catálogo define onde está o código. O `service.yaml` do serviço é a fonte dos seus metadados técnicos. As notas da Station explicam relações e decisões entre serviços.

As skills compartilhadas ficam em `.agents/skills/`. Se o harness não as listar, abra o `SKILL.md` correspondente.
