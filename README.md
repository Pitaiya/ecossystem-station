# Pitaiya Station

Clone este repositório privado como ponto de entrada da Pitaiya e abra a raiz como projeto no seu harness. Comece por [AGENTS.md](AGENTS.md), [handoff](handoff/README.md) e [contexto](context/index.md).

## Convenções de contribuição

Recomendamos os padrões abaixo para facilitar a leitura do histórico e entender o propósito de cada branch. São convenções da equipe e seu uso é opcional.

- **Branches:** prefira o formato `<tipo>/<finalidade>`, com uma finalidade curta em kebab-case. Exemplo: `feat/outbox-pattern`.
- **Commits:** prefira [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) com descrição em inglês. Use `<tipo>: <descrição>` ou `<tipo>(<escopo>): <descrição>`. Exemplo: `feat: add outbox pattern`. Para inicializar um framework, prefira `build: <comando de inicialização>`, como `build: npm create vite@latest`.

Os repos de código ficam onde você escolher. Copie `workspace.local.example.yaml` para `workspace.local.yaml` se quiser registrar clones ou pastas que o harness deve consultar. Use caminhos absolutos. Para localizar um clone existente:

```sh
bash scripts/locate.sh ms-database-scanner
```

O localizador usa Python 3.9+ com PyYAML. Instale PyYAML no ambiente Python que você pretende usar. Se o executável tiver outro nome ou estiver em um ambiente virtual, indique-o em `STATION_PYTHON`. O script confere primeiro o caminho registrado em `paths`, depois cada pasta de `search_roots` e seus filhos imediatos. Registre a pasta pai mais próxima para clones mais profundos.

Para trazer somente um repo, rode a partir da Station com Git e Bash (Git Bash no Windows):

```sh
bash scripts/clone.sh ms-database-scanner "$HOME/dev/pitaiya/ms-database-scanner"
```

O clone usa sua autenticação Git. Para repos privados, sua conta precisa ter acesso. O script reutiliza um clone do mesmo repo no destino e deixa a atualização por conta do colaborador.

O [catálogo](workspace.yaml) localiza os repos e o [guia de service.yaml](handoff/service-manifest.md) define os campos compartilhados. Consulte a [entrega por PR](handoff/submission.md) para preparar commits, push e os campos de deploy e dependências no PR.
