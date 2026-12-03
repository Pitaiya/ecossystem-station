# Criação e padronização de repositórios

Use este guia ao criar um repo na Pitaiya ou alinhar um repo existente. A pessoa responsável define a visibilidade, o escopo e quem manterá o repo. Ao automatizar esta sequência, siga as autorizações de Git e GitHub descritas no [fluxo de entrega](submission.md).

## Criar o repositório

1. Escolha um nome curto em kebab-case, confirme a responsabilidade e a visibilidade e defina `main` como branch padrão.
2. Para um serviço novo, use [Pitaiya/template](https://github.com/Pitaiya/template). Preserve o `AGENTS.md` padronizado, escreva o handoff local em `handoff/README.md`, explique como executar e verificar no `README.md` e mantenha `docs/` para contexto do serviço. A Station tem um `AGENTS.md` próprio.
3. Preencha o [`service.yaml`](service-manifest.md) com fatos técnicos. Registre o repo no [catálogo da Station](../workspace.yaml) com o mesmo ID e URL HTTPS. Atualize [o contexto do produto](../context/index.md) quando houver uma relação nova ou uma mudança entre repos.
4. Inicialize o framework combinado e valide a base. Para esse commit, prefira `build: <comando de inicialização>`, em inglês. Cada colaborador escolhe onde clonar os repos necessários para a tarefa.

## Configurar no GitHub

Em **Settings → General → Pull Requests**, habilite somente **Allow squash merging**, selecione **Pull Request title** como mensagem padrão do squash e habilite **Automatically delete head branches**. O título recomendado do Pull Request segue Conventional Commits em inglês. O padrão de nomes de branch fica nas [convenções da Station](../README.md#convenções-de-contribuição).

Em **Settings → Rules → Rulesets**, crie ou confira **Protect default branch**. Use um ruleset ativo para a branch padrão, com:

- Pull Request obrigatório, somente squash, **uma aprovação** e todas as conversas resolvidas.
- Invalidação da aprovação quando entrarem novos commits que alteram o conteúdo revisável.
- Bloqueio de force push e de exclusão da branch padrão.
- Bypass apenas para **Organization admins**, no modo **For pull requests only**.

No plano GitHub Free da organização, aplique o ruleset nos repos públicos. Nos privados, mantenha as mesmas opções de squash e combine a revisão com a equipe. A exigência automática de revisão em repos privados depende do plano da organização.

## Template, checks e entrega

- O [template universal](https://github.com/Pitaiya/.github/blob/main/pull_request_template.md) vem de `Pitaiya/.github`. Deixe o repo herdar esse arquivo. Uma cópia local tem precedência e só faz sentido quando a equipe decide por uma exceção.
- Configure a CI da stack para Pull Requests. Confira os nomes e resultados dos jobs antes de torná-los obrigatórios. Quando o check estiver funcionando e o plano permitir, exija o check e a atualização em relação à base antes do merge.
- Siga o [fluxo de entrega](submission.md) para sincronizar a branch, commitar, publicar e abrir Pull Request. O deploy usa Render e Cloudflare; o destino de cada serviço e os gatilhos ainda não foram definidos.

Revise essas configurações no próprio repo após a criação. Criar pelo template fornece arquivos iniciais; as configurações e o ruleset devem ser conferidos no GitHub em cada repo novo.
