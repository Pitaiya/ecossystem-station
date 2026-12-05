---
id: integrations
title: Integrações com GitHub e Jira
type: domain
tags: [integrations, github, jira]
repos: [twig, ms-debt-manager, ms-auto-fixer, ms-context-manager, parrot]
---

# Integrações com GitHub e Jira

Vários componentes precisam falar com o GitHub: o `ms-debt-manager` (comentários e bloqueio em PR), o `ms-auto-fixer` (abrir PRs com correções) e o `ms-context-manager` (entregar por PR as mudanças nos arquivos de contexto). Para não repetir credenciais e tratamento de limites em cada serviço, o desenho prevê um **ponto único de integração**, o `ms-integrations` (antes `worker-integrations`). Ele ainda não tem repo.

É um **ms**, e não um worker, porque tem API e estado próprios: recebe webhooks do provedor, atende o redirecionamento da instalação do GitHub App, guarda a configuração que o app web do `twig` define e mantém a ligação entre clientes, projetos e instalações. Consumir comandos com nova tentativa é uma parte interna dele.

## Papel

- Guarda as credenciais dos provedores. Hoje é um **GitHub App** único da Pitaiya, instalado por cada cliente. Depois entra o Jira.
- Traduz **comandos de alto nível** dos outros serviços em chamadas ao provedor.
- Recebe os **webhooks** do provedor.
- Guarda a ligação entre repositórios, projetos e instalações, e os interruptores de integração por projeto.
- **Não** decide o que comentar nem se um PR deve falhar. O corpo do comentário e o resultado do check chegam prontos de quem pede (hoje o `ms-debt-manager`). O serviço não conhece o domínio de débitos.

## Como funciona

**Comandos.** Os serviços chamam `POST /v1/commands` com `id` (gerado por quem chama), `type`, `target` (provedor, repositório, PR ou sha, empresa e projeto) e `payload`. A resposta é `202` e o estado fica em `GET /v1/commands/{id}`. O provedor vai no `target`, e cada provedor tem um adapter, que falha com `unsupported` o que não suporta. Os comandos do início:

- `comment.upsert`: cria ou atualiza no lugar um comentário de PR, identificado por uma `key` (marcador oculto no corpo);
- `check.upsert`: cria ou atualiza um Check Run por nome e sha;
- `pull_request.open`: cria branch, commit e PR com os arquivos recebidos, cada um a criar, alterar ou apagar (é o formato do conjunto de mudanças do [`sdk-writer`](knowledge.md));
- `ticket.upsert` (Jira, depois): cria ou atualiza um card por `key`.

**Garantias.** O mesmo `id` com o mesmo conteúdo devolve o comando existente, e com conteúdo diferente é conflito. Falhas temporárias (`5xx`, timeout, limite do GitHub) repetem com espera crescente e respeitam `Retry-After`; falhas definitivas (repositório removido, instalação suspensa, requisição inválida) falham na hora. Comandos do mesmo repositório e PR rodam em ordem. A fila é interna, no banco do serviço.

**Webhooks.** `POST /webhooks/github` confere a assinatura, descarta entregas repetidas, grava o evento e responde logo. No início o serviço trata o ciclo de vida das instalações e dos repositórios, e o pedido de nova execução de um check, que ele repassa a quem criou o check.

**Instalação.** O app web do `twig` abre o fluxo com um `state` assinado. O GitHub devolve o cliente ao serviço, que liga a instalação à empresa. O app exige a autorização do usuário na instalação, para ninguém usar o `installation_id` de outra empresa.

**Isolamento entre clientes.** Todo comando traz empresa e projeto, e o serviço confere que o repositório pertence a uma instalação daquela empresa antes de agir.

**Segredos.** A chave privada do app e o segredo do webhook ficam no cofre ou no ambiente, nunca no banco. O token de instalação dura uma hora, é emitido sob demanda e fica só em memória.

## Comentários e bloqueio em PR

Quem posta o comentário é a integração, não o scanner na CI. O resumo dos débitos novos do PR é um comentário atualizado no lugar, e comentários na linha do achado são possíveis quando há localização. O fluxo de um PR:

1. a CI do cliente roda o `parrot`, que envia os achados ao `ms-debt-manager`;
2. o manager separa os débitos novos pela marca que o `parrot` põe em cada achado, monta o resumo e decide o resultado;
3. o manager pede ao `ms-integrations` um `comment.upsert` e um `check.upsert`;
4. o `ms-integrations` confere a instalação e atualiza o comentário e o Check Run.

O **bloqueio de merge** é o Check Run falhando. Para bloquear de fato, o cliente precisa marcar o check como **obrigatório** na proteção de branch do repositório dele: o app não recebe permissão de administração para fazer isso. O job de CI do cliente nunca falha por causa de achados. Veja [débitos técnicos](technical-debt.md).

Um limite conhecido: PRs vindos de forks não recebem secrets na CI, então nesses casos o scan não consegue enviar os achados ao servidor e usa só o resumo do job.

## Permissões do GitHub App

O mínimo, em fases. Na primeira: `Checks` e `Pull requests` (leitura e escrita) e `Metadata` (leitura). A escrita em `Contents` só entra quando o `ms-auto-fixer` e o `ms-context-manager` forem abrir PRs, porque o cliente precisa aprovar cada ampliação.

## Jira

Um débito pode virar um card no Jira, já com a criticidade e com a chave do débito para atualizar o card no lugar. A conexão é por OAuth por cliente, guardada e renovada pelo `ms-integrations`, e é configurada no app web do `twig`, que também é onde o cliente liga e ajusta os comentários e o bloqueio em PR. O contrato dessa criação ainda precisa ser definido.

## Em aberto

O repo, o dono, a stack e o deploy do `ms-integrations`. A autenticação entre serviços e a autorização das chamadas do app web do `twig`. De onde vem a ligação entre repositório e projeto, e quem guarda os limites da política de bloqueio (a proposta é o manager, que conhece os achados). O contrato dos comandos e dos eventos, que deve ir para `contracts`. Se o resultado de um comando é consultado por polling ou também publicado como evento. Como truncar um comentário longo (limite de 65.536 caracteres) e paginar as anotações de um check.
