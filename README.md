# Pitaiya Station

Clone este repositório privado como ponto de entrada da Pitaiya e abra a raiz como projeto no seu harness. Comece por [AGENTS.md](AGENTS.md), [handoff](handoff/README.md) e [contexto](context/index.md).

## Consultar o contexto

Use o mesmo ambiente Python com PyYAML do localizador. A consulta retorna um objeto JSON com a lista `notes`. Cada nota tem `id`, `title`, `path`, `type`, `tags` e `repos`. Os caminhos são relativos à raiz da Station. Use o título para selecionar o que precisa ler e abra o caminho indicado.

```sh
python scripts/context.py
python scripts/context.py --general
python scripts/context.py --repo observer --repo gem-debt-scanner
```

Sem filtro, a consulta lista todas as notas. `--general` seleciona notas sem repos associados. Repetir `--repo` seleciona notas relacionadas a pelo menos um dos IDs informados. O [índice de contexto](context/index.md) explica como escrever o frontmatter.

## Fluxo de mudanças

Toda mudança começa por uma task no Jira e vira um Pull Request por task em cada repo afetado. Features ganham uma ADR no Confluence, a menos que quem conduz a task não queira. Veja [começar uma tarefa](handoff/task.md).

Antes de trabalhar, a Station identifica a pessoa e confere clones e ferramentas autenticadas ([detalhes](handoff/environment.md)):

```sh
python scripts/check_env.py --repo ms-provider
```

## Convenções de contribuição

Recomendamos os padrões abaixo para facilitar a leitura do histórico e entender o propósito de cada branch. São convenções da equipe e seu uso é opcional.

- **Branches:** prefira o formato `<tipo>/TASK-<n>-<finalidade>`, com a chave da task e uma finalidade curta em kebab-case. Exemplo: `feat/TASK-12-outbox-pattern`.
- **Commits:** prefira [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) com descrição em inglês. Use `<tipo>: <descrição>` ou `<tipo>(<escopo>): <descrição>`. Exemplo: `feat: add outbox pattern`. Para inicializar um framework, prefira `build: <comando de inicialização>`, como `build: npm create vite@latest`.

Os repos de código ficam onde você escolher. Copie `workspace.local.example.yaml` para `workspace.local.yaml`, preencha quem você é em `contributor` e registre os clones ou pastas que o harness deve consultar. Use caminhos absolutos. Para localizar um clone existente:

```sh
bash scripts/locate.sh ms-database-scanner
```

O localizador usa Python 3.9+ com PyYAML. Instale PyYAML no ambiente Python que você pretende usar. Se o executável tiver outro nome ou estiver em um ambiente virtual, indique-o em `STATION_PYTHON`. O script confere primeiro o caminho registrado em `paths`, depois cada pasta de `search_roots` e seus filhos imediatos. Registre a pasta pai mais próxima para clones mais profundos.

Para trazer somente um repo, rode a partir da Station com Git e Bash (Git Bash no Windows):

```sh
bash scripts/clone.sh ms-database-scanner "$HOME/dev/pitaiya/ms-database-scanner"
```

O clone usa sua autenticação Git. Para repos privados, sua conta precisa ter acesso. O script reutiliza um clone do mesmo repo no destino e deixa a atualização por conta do colaborador.

O [catálogo](workspace.yaml) localiza os repos e o [guia de service.yaml](handoff/service-manifest.md) define os campos compartilhados. Consulte a [entrega por PR](handoff/submission.md) para preparar commits, push e o corpo do PR.
