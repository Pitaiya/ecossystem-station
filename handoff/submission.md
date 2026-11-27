# Entrega por pull request

A pessoa que conduz a tarefa escolhe a estratégia de Git, incluindo branches, commits, push e abertura de PR. O harness pode consultar o estado local para localizar o clone e identificar trabalho em andamento. Só altera estado no Git ou no GitHub quando a pessoa autorizar aquela entrega. Um pedido para entregar por PR autoriza preparar a branch, commitar o trabalho da tarefa, enviar a branch e abrir o PR. A autorização de merge ou deploy é separada.

1. Identifique os repos afetados e confira a branch, a base do PR e as alterações locais. Preserve trabalho alheio à tarefa.
2. Implemente e valide nos repos envolvidos. Revise o contexto antes de preparar a entrega, conforme o [handoff](README.md).
3. Use a branch de trabalho conforme o fluxo da pessoa. Se for preciso criar uma e a pessoa não tiver indicado nome, siga a [convenção recomendada](../README.md#convenções-de-contribuição).
4. Confira o diff e faça commit dos arquivos da tarefa depois das verificações. Prefira Conventional Commits em inglês. Em tarefas com vários repos, mantenha cada commit no repo dono dos arquivos.
5. Quando a entrega por PR estiver autorizada, envie a branch e abra um PR por repo afetado. Descreva o que mudou e como verificou. Ligue os PRs relacionados e indique a ordem de merge ou rollout se existir uma dependência.
6. Use a branch base exigida pelo repo ou indicada pela pessoa. Consulte os checks e as regras do GitHub para aquele destino.

## Deploy

Antes de descrever o impacto de deploy no PR, consulte os workflows do repo e as instruções de release ou do ambiente, quando disponíveis. Registre o que realmente dispara o deploy, os ambientes afetados e a ordem necessária. Quando faltar uma definição, registre a pendência no PR sem presumir que o merge dispara deploy.
