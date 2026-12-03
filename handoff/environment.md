# Verificação de ambiente

Instalar não basta: a ferramenta precisa estar autenticada com a conta da própria pessoa. Verifique no começo de cada [tarefa](task.md).

| Item | Quando é obrigatório |
| --- | --- |
| Identificação de quem trabalha | Sempre |
| Clones dos repos da task | Sempre |
| MCP do Atlassian | Sempre |
| [Infisical CLI](https://infisical.com/docs/cli/overview) (cofre de segredos) | Sempre |
| [Render CLI](https://render.com/docs/cli) | A task mexe num serviço hospedado no Render **e** envolve deploy |
| [Wrangler](https://developers.cloudflare.com/workers/wrangler/install-and-update/) (Cloudflare) | A task mexe num serviço na Cloudflare **e** envolve deploy |

Ainda não está definido quais serviços ficam em cada plataforma. Quando a task envolver deploy e o handoff ou os `docs/` do serviço não disserem, pergunte à pessoa.

## Rodar o script

Na raiz da Station, com os repos que a task toca e, se houver deploy, as plataformas:

```sh
python scripts/check_env.py --repo ms-provider --repo observer
python scripts/check_env.py --repo ms-provider --deploy render --deploy cloudflare
```

A saída é JSON. Cada item de `checks` tem `id`, `status`, `detail` e `fix`. O código de saída é `0` quando `local_ready` é verdadeiro, `1` quando algo bloqueia e `2` para uso incorreto.

O script não enxerga o MCP, listado em `agent_checks`. **Quem confirma é o agente**: faça uma leitura pelo MCP do Atlassian e confira que o site `pitaiya.atlassian.net` está acessível e que a conta é a da pessoa. `local_ready` verdadeiro não dispensa essa confirmação.

## Quando algo falta

**Não prossiga.** Diga o que falta e como resolver, e espere a pessoa conectar. Só siga sem um item se ela disser claramente que não vai conectar ou não vai usar. Silêncio, pressa ou um "pode seguir" que não trata do item não contam.

Registre a dispensa com o motivo dado por ela:

```sh
python scripts/check_env.py --repo observer --waive infisical="task sem segredos"
```

- Podem ser dispensados `infisical`, `render`, `cloudflare` e `atlassian`. A identificação e os clones não: sem clone, a pessoa autoriza o clone ou tira o repo da task.
- A dispensa vale só para a task atual e aparece no Pull Request, junto com o que ficou sem verificar.
- Sem o MCP, peça à pessoa o link da task, que continua obrigatório. Uma ADR que não puder ser criada fica registrada no Pull Request como pendente.

## Autenticação e segredos

- A pessoa faz o login ela mesma (`infisical login`, `render login`, `wrangler login`). O agente não digita nem pede senhas ou tokens.
- Não rode comandos que imprimem credenciais, como `infisical user get token`. Para saber o estado da sessão, use o script.
- Não rode `npx wrangler` sem o Wrangler instalado: isso baixa o pacote sem pedir. O script também aceita o Wrangler instalado no `node_modules` da raiz do repo.
