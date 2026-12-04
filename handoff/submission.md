# Entrega por Pull Request

A pessoa que conduz a tarefa escolhe a estratégia de Git, incluindo branches, commits, push e abertura de Pull Request. O harness pode consultar o estado local para localizar o clone e identificar trabalho em andamento. Só altera estado no Git ou no GitHub quando a pessoa autorizar aquela entrega. Um pedido para entregar por Pull Request autoriza preparar a branch, commitar o trabalho da tarefa, enviar a branch e abrir o Pull Request. Merge exige autorização separada.

## Uma task, um Pull Request

- **Sem [task no Jira](task.md#2-ter-a-task-do-jira), sem Pull Request.**
- Cada task tem **um Pull Request por repo afetado**. Não abra outro para etapas intermediárias, correções de revisão ou ajustes de contexto da mesma task: são commits na mesma branch.
- Não abra Pull Request por conta própria, só quando a pessoa pedir a entrega.
- Antes de abrir, procure um aberto para a task e, se houver, envie os commits para a branch dele:

  ```sh
  gh pr list --repo Pitaiya/<repo> --state open --search "TASK-12"
  ```

- Contexto da Station afetado pela task vai num único Pull Request da Station, e só quando algo realmente mudou.
- Depois do merge, um novo Pull Request para a mesma task só se a pessoa pedir.

## Passos

1. Confira a branch, a base e as alterações locais. Preserve trabalho alheio à tarefa.
2. Implemente e valide nos repos envolvidos. Revise o contexto antes de preparar a entrega, conforme o [handoff](README.md).
3. Use a branch de trabalho conforme o fluxo da pessoa. Se for preciso criar uma e a pessoa não tiver indicado nome, siga a [convenção recomendada](../README.md#convenções-de-contribuição).
4. Confira o diff e faça commit dos arquivos da tarefa depois das verificações. Prefira Conventional Commits em inglês. Em tarefas com vários repos, mantenha cada commit no repo dono dos arquivos.
5. Antes do push, se a branch já tiver upstream, rode `git pull --ff-only`. Se houver divergência, informe a pessoa e siga a estratégia de integração que ela escolher. No primeiro push, configure o upstream.
6. Se a entrega por Pull Request estiver autorizada, abra ou atualize o Pull Request de cada repo afetado, normalmente para `main`. Use Conventional Commits em inglês no título e preencha o corpo como abaixo. Vincule os Pull Requests da mesma task e indique ordem de merge quando houver dependência.
7. Confira checks e revisões antes do merge. Use squash. Quando o repo tiver um check obrigatório com atualização estrita, sincronize a branch de trabalho com a base e valide novamente antes do merge.

A sincronização antes do push faz parte do fluxo da equipe. A verificação da branch atualizada antes do merge depende da CI e das proteções do repo. O fluxo atual termina no merge. O deploy usa Render e Cloudflare; o destino de cada serviço e os gatilhos ainda serão definidos.

## Corpo do Pull Request

Preencha o [template universal](https://github.com/Pitaiya/.github/blob/main/pull_request_template.md). Estas duas seções vêm no início; se o template do repo ainda não as trouxer, acrescente:

```markdown
## Task (Jira)

https://pitaiya.atlassian.net/browse/TASK-12

## ADR

<link da ADR>
```

| Seção | Regra |
| --- | --- |
| Task (Jira) | **Obrigatória**, com o link |
| ADR | O link, ou `Não se aplica: <motivo>`, ou `Dispensada por <nome>: <motivo>`, ou `Pendente: <motivo>`. Veja [quando criar](task.md#3-decidir-sobre-a-adr) |

Se algum item do [ambiente](environment.md) foi dispensado, diga em *Testing* qual, o motivo e o que ficou sem verificar. Em repo público, ligue a task e a ADR sem copiar o conteúdo delas.
