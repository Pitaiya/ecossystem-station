# Formato de service.yaml

Cada repo de serviço mantém o manifesto na raiz. Campos obrigatórios:

| Campo | Tipo | Significado |
| --- | --- | --- |
| `schema_version` | inteiro | Versão do formato. Inicialmente `1`. |
| `id` | string | Nome estável, igual à chave no catálogo da Station. |
| `kind` | string | `service`, `worker`, `app` ou `contracts`. |
| `summary` | string | Responsabilidade em uma frase. |
| `stack` | lista de strings | Linguagens e frameworks principais. |

`interfaces` é uma lista opcional de mapas com `name` e `protocol`. Registre interfaces existentes e indique seus contratos no README ou no handoff. `dependencies` é uma lista opcional de IDs do catálogo para dependências diretas já estabelecidas.

Versões exatas ficam nos manifests de dependências. Instruções de execução ficam no README. Decisões específicas ficam no handoff.
