# Pitaiya Station

Clone este repositório privado como ponto de entrada da Pitaiya e abra a raiz como projeto no seu harness. Comece por [AGENTS.md](AGENTS.md), [handoff](handoff/README.md) e [contexto](context/index.md).

Os repos de código ficam onde você escolher. Copie `workspace.local.example.yaml` para `workspace.local.yaml` se quiser registrar clones ou pastas que o harness deve consultar. Use caminhos absolutos. Para trazer somente um repo, rode a partir da Station com Git e Bash (Git Bash no Windows):

```sh
bash scripts/clone.sh ms-database-scanner "$HOME/dev/pitaiya/ms-database-scanner"
```

O clone usa sua autenticação Git. Para repos privados, sua conta precisa ter acesso. O script reutiliza um clone do mesmo repo no destino e deixa a atualização por conta do colaborador.

O [catálogo](workspace.yaml) localiza os repos e o [guia de service.yaml](handoff/service-manifest.md) define os campos compartilhados.
