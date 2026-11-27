# Pitaiya Station

1. Leia `handoff/README.md` para entender as regras institucionais.
2. Consulte `context/index.md` ou rode `python scripts/context.py --general` e `python scripts/context.py --repo <id>` para obter caminhos e títulos em JSON. Abra apenas as notas relacionadas à tarefa e siga os links relevantes.
3. Identifique os repos necessários em `workspace.yaml` e use `bash scripts/locate.sh <repo>`. Se houver vários clones válidos, peça à pessoa para escolher. Se o script estiver indisponível, consulte `workspace.local.yaml` e confirme a raiz do clone e seu `origin` HTTPS ou SSH.
4. Se faltar um clone, use `scripts/clone.sh <repo> <destino>` quando a pessoa autorizar o clone e escolher o destino. Traga apenas os repos necessários para a tarefa.
5. Dentro de cada repo, leia o `AGENTS.md` local e siga o handoff. A pessoa define o fluxo de trabalho e autoriza operações que alteram Git ou GitHub. Para entrega, consulte `handoff/submission.md`.
6. Antes de encerrar cada tarefa, revise o contexto do serviço em `docs/` e o de produto ou entre repos em `context/` da Station. Atualize os arquivos afetados e confira se o `service.yaml` ainda descreve os fatos técnicos.

O catálogo define onde está o código. O `service.yaml` do serviço é a fonte dos seus metadados técnicos. As notas da Station explicam relações e decisões entre serviços.

As skills compartilhadas ficam em `.agents/skills/`. Se o harness não as listar, abra o `SKILL.md` correspondente.
