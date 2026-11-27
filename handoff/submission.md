# Entrega por Pull Request

A pessoa que conduz a tarefa escolhe a estratégia de Git, incluindo branches, commits, push e abertura de Pull Request. O harness pode consultar o estado local para localizar o clone e identificar trabalho em andamento. Só altera estado no Git ou no GitHub quando a pessoa autorizar aquela entrega. Um pedido para entregar por Pull Request autoriza preparar a branch, commitar o trabalho da tarefa, enviar a branch e abrir o Pull Request. Merge exige autorização separada.

1. Confira a branch, a base e as alterações locais. Preserve trabalho alheio à tarefa.
2. Implemente e valide nos repos envolvidos. Revise o contexto antes de preparar a entrega, conforme o [handoff](README.md).
3. Use a branch de trabalho conforme o fluxo da pessoa. Se for preciso criar uma e a pessoa não tiver indicado nome, siga a [convenção recomendada](../README.md#convenções-de-contribuição).
4. Confira o diff e faça commit dos arquivos da tarefa depois das verificações. Prefira Conventional Commits em inglês. Em tarefas com vários repos, mantenha cada commit no repo dono dos arquivos.
5. Antes do push, se a branch já tiver upstream, rode `git pull --ff-only`. Se houver divergência, informe a pessoa e siga a estratégia de integração que ela escolher. No primeiro push, configure o upstream.
6. Se a entrega por Pull Request estiver autorizada, abra um por repo afetado, normalmente para `main`. Use Conventional Commits em inglês no título e preencha o [template universal](https://github.com/Pitaiya/.github/blob/main/pull_request_template.md). Vincule os Pull Requests relacionados e indique ordem de merge quando houver dependência.
7. Confira checks e revisões antes do merge. Use squash. Quando o repo tiver um check obrigatório com atualização estrita, sincronize a branch de trabalho com a base e valide novamente antes do merge.

A sincronização antes do push faz parte do fluxo da equipe. A verificação da branch atualizada antes do merge depende da CI e das proteções do repo. O fluxo atual termina no merge. A infraestrutura e os gatilhos de deploy ainda serão definidos.
