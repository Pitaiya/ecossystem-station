# Contratos compartilhados

O repo [`contracts`](https://github.com/Pitaiya/contracts) guarda os formatos que serviços trocam entre si ou gravam nos repos dos clientes. Cada contrato é um JSON Schema (draft 2020-12) em YAML, com exemplos `valid/` e `invalid/` verificados pela CI. Leia o README dele para a estrutura e os comandos.

## Quando consultar

Antes de implementar, confira o `contracts` sempre que a tarefa:

- criar ou mudar um campo do `service.yaml` ou do frontmatter dos documentos de contexto;
- criar ou mudar o payload de uma API, um evento, um comando ou um relatório que passa de um serviço para outro (por exemplo o relatório de scan do `parrot`, a entrada de criticidade do broker, os comandos do `ms-integrations`, o protocolo do binário `sdk-writer`);
- fizer um serviço produzir ou ler um desses formatos pela primeira vez;
- notar que dois repos descrevem o mesmo formato de maneiras diferentes.

Se o formato já tem schema, ele é a fonte da verdade: o código se ajusta ao schema, não o contrário. Se não tem, trate como contrato novo.

## Contratos que existem

| Schema | Dono do formato | Consumidores |
| --- | --- | --- |
| `service-manifest` (`service.yaml`) | `sdk-writer` | todos os repos, `parrot` |
| `context-document` (frontmatter) | `sdk-writer` | `ms-context-manager`, app desktop do `twig` |
| `scan-report` (envelope e findings) | `parrot` | `ms-debt-manager` |
| `observer-batch` (métricas e alertas) | `observer` | `ms-vigilant` |
| `enrollment-request`, `renewal-request` | `observer` | `ms-provider` |
| `credentials-response` | `ms-provider` | `observer` |
| `request-signature` (cabeçalhos) | `observer` | `ms-provider`, `ms-vigilant` |

Esta tabela deve ser atualizada junto com o README do `contracts` quando um schema entrar.

## Contrato novo ou mudança

1. Escreva ou altere o schema em `schemas/<nome>/v<N>.schema.yaml` e acrescente exemplos válidos e inválidos que mostrem a regra. Uma regra sem exemplo inválido não está testada.
2. Mudança compatível (campo opcional novo) entra na versão atual. Mudança incompatível cria `v<N+1>`, e a anterior permanece. Depois da primeira tag, uma versão publicada não pode ser alterada, e a CI barra.
3. Rode `python scripts/check.py` no `contracts`. Abra o PR e peça revisão de quem produz e de quem consome o formato.
4. Nos repos afetados, atualize o código e os testes. Use os exemplos do `contracts` nos testes dos consumidores, fixando a tag usada.
5. Atualize a Station: a tabela acima, a nota de contexto do domínio e o `handoff/service-manifest.md` se o `service.yaml` mudou.
6. Em tarefas com mais de um repo, abra um PR por repo, vincule-os e indique a ordem: primeiro o `contracts`, depois os consumidores.

## APIs HTTP

As APIs que o `twig` consome são descritas em **OpenAPI** e também moram no `contracts`, de onde o `twig` gera o cliente. Ainda não há nenhum arquivo.

## O que o schema não cobre

O JSON Schema descreve a forma de um arquivo. Regras que dependem de outros arquivos ou de estado (um `service` igual ao `id` do `service.yaml`, links que resolvem, ids únicos no repo) ficam no código do dono do formato. Documente essas regras no handoff do repo dele e, se virarem contrato entre serviços, descreva-as no README do schema.
