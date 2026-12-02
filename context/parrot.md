---
id: parrot
title: O parrot e a configuração do cliente
type: domain
tags: [parrot, scanners, configuration, ruby]
repos: [parrot, gem-debt-scanner, contracts]
---

# O parrot e a configuração do cliente

O `parrot` é o **núcleo** dos scanners da Pitaiya: um CLI em Ruby e a **única imagem Docker** da família, publicada pela CI do próprio repo. Ele roda na CI do cliente ou localmente. Os scanners são **gems Ruby** em repos próprios, com o prefixo `gem-`, que o `parrot` descobre e carrega.

## Papéis

- O **`parrot` orquestra**: lê a configuração, lista os arquivos rastreados, roda os scanners escolhidos, valida e completa os achados e monta um relatório único. Não detecta nada.
- O **scanner detecta**: devolve achados crus. Hoje existe o `gem-debt-scanner`. A criticidade em alertas fica **fora** do `parrot`: veja [observação e alertas](observability.md).
- **Sem dependência de código** entre o `parrot` e os scanners. A fronteira é uma convenção de arquivo e o formato do achado. A imagem instala o `parrot` e as gems no build.

## Contrato de um scanner

Uma gem de scanner traz `parrot/scanners/<id>.rb` com um módulo em `Parrot::Scanners` que tem as constantes `ID` e `API_VERSION` e um método `call(context)`. O `parrot` encontra esses arquivos nas gems instaladas e recusa o scanner cuja `API_VERSION` difere da interface de plugin que ele fornece (hoje 1). O contexto tem a raiz do repo, `files` (os arquivos rastreados pelo Git, listados uma vez pelo `parrot`, sem symlinks nem caminhos fora do checkout), a seção do próprio scanner na configuração e a data de hoje em UTC. O scanner não percorre o repositório. Ele devolve uma lista de achados com `check`, `severity` (`low`, `medium`, `high` ou `critical`), `title`, `message`, `location` e `key`, e opcionalmente `category` e `evidence`. O `parrot` acrescenta serviço, criticidade, dependências, `fingerprint` e origem.

Um erro do scanner vira uma falha clara que o nomeia. O `parrot` executa o código das gems ao descobri-las, então só gems de fontes confiáveis entram na imagem. O namespace dos scanners é `Parrot::Scanners::<Nome>`, nunca `Gem::...`, que colide com o RubyGems.

## Configuração no repositório do cliente

A seção `scanners` mapeia o id de cada scanner às configurações dele e fica em dois lugares possíveis:

1. o arquivo **`.parrot`** na raiz, que é o padrão;
2. a chave `scanners` dentro do **`service.yaml`**.

Se ambos a definem, o `.parrot` vence, o `parrot` emite um aviso e não há merge. Cada scanner recebe só a própria parte.

```yaml
scanners:
  debt:
    checks:
      - type: overdue-debt
      - type: missing-ci-workflow
```

O usuário escolhe quais scanners rodam: `parrot scan --only ID...` vence; sem ele, rodam os listados em `scanners`; sem configuração, rodam todos os instalados (com um aviso). Listar um scanner sem configurações o habilita com os padrões. Um id que não está instalado é um erro.

A configuração é **dado**: o YAML é lido de forma segura, sem aliases nem classes arbitrárias. Comentários em PR e política de bloqueio **não** ficam em arquivo, mas numa integração configurada na web. Veja [integrações](integrations.md).

## Fatos do serviço (`service.yaml`)

O `parrot` lê do `service.yaml` do cliente os campos `id`, `criticality` (`low`, `medium`, `high` ou `critical`, padrão `medium`) e `dependencies` (lista de IDs). Sem `id`, o relatório avisa que os `fingerprint` não ficam escopados a um serviço. O `service.yaml` do cliente segue a linha do [guia de service.yaml](../handoff/service-manifest.md) da Station, que é uma referência mais curta.

## Estado e pontos em aberto

Já funcionam a descoberta de scanners, `parrot init [CAMINHO] [--only ID...]` (gera um `.parrot` inicial; o `.parrot` é gerado pelo próprio `parrot`, não por outro componente), `parrot scan [CAMINHO] [--only ID...]` com um relatório único, a validação e completude dos achados, o envelope de PR e a comparação com o commit base (o `parrot` busca o commit base sozinho quando o checkout é raso e o lê num repositório temporário, sem escrever no repo do cliente). O `Dockerfile` e a Action existem, mas a imagem nunca foi construída de verdade. A imagem é reprodutível (o `image/Gemfile.lock` fixa cada scanner) e será publicada no Docker Hub **a cada release do GitHub** do `parrot`, com as tags `X.Y.Z` e, em release final, `X.Y`, `X` e `latest`. Falta a entrega ao `ms-debt-manager`. O schema do relatório já está em `contracts` (`schemas/scan-report`), com campos obrigatórios e valores de `severity` ainda propostos. Os scanners do `parrot` são gems Ruby com o prefixo `gem-`, mas o `parrot` os identifica pelo arquivo `parrot/scanners/<id>.rb`, não pelo nome. Veja [débitos técnicos](technical-debt.md).
