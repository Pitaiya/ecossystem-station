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

- O **`parrot` orquestra**: lê a configuração, roda o scanner, valida e completa os achados e monta o relatório. Não detecta nada.
- O **scanner detecta**: devolve achados crus. Hoje existe o `gem-debt-scanner`. O scanner de criticidade seguirá o mesmo modelo.
- **Sem dependência de código** entre o `parrot` e os scanners. A fronteira é uma convenção de arquivo e o formato do achado. A imagem instala o `parrot` e as gems no build.

## Contrato de um scanner

Uma gem de scanner traz `parrot/scanners/<id>.rb` com um módulo em `Parrot::Scanners` que tem uma constante `ID` e um método `call(context)`. O `parrot` encontra esses arquivos nas gems instaladas. O contexto tem a raiz do repo, a seção `debt_analyzer` da configuração e a data de hoje em UTC. O scanner devolve uma lista de achados com `check`, `severity` (`low`, `medium`, `high` ou `critical`), `title`, `message`, `location` e `key`, e opcionalmente `category` e `evidence`. O `parrot` acrescenta serviço, criticidade, dependências, `fingerprint` e origem.

Um erro do scanner vira uma falha clara que o nomeia. O `parrot` executa o código das gems ao descobri-las, então só gems de fontes confiáveis entram na imagem. O namespace dos scanners é `Parrot::Scanners::<Nome>`, nunca `Gem::...`, que colide com o RubyGems.

## Configuração no repositório do cliente

Os scanners leem a seção `debt_analyzer` de dois lugares possíveis:

1. o arquivo **`.parrot`** na raiz, que é o padrão;
2. a chave `debt_analyzer` dentro do **`service.yaml`**.

Se ambos a definem, o `.parrot` vence, o `parrot` emite um aviso e não há merge. Sem configuração, o scan usa os checks padrão e avisa.

```yaml
debt_analyzer:
  checks:
    - type: overdue-debt
    - type: missing-ci-workflow
```

A configuração é **dado**: o YAML é lido de forma segura, sem aliases nem classes arbitrárias. Comentários em PR e política de bloqueio **não** ficam em arquivo, mas numa integração configurada na web. Veja [integrações](integrations.md).

## Fatos do serviço (`service.yaml`)

O `parrot` lê do `service.yaml` do cliente os campos `id`, `criticality` (`low`, `medium`, `high` ou `critical`, padrão `medium`) e `dependencies` (lista de IDs). Sem `id`, o relatório avisa que os `fingerprint` não ficam escopados a um serviço. O `service.yaml` do cliente segue a linha do [guia de service.yaml](../handoff/service-manifest.md) da Station, que é uma referência mais curta.

## Estado e pontos em aberto

Já funcionam a descoberta de scanners, `parrot scan ID`, a validação e completude dos achados e o relatório. Faltam o envelope de PR (commit, ref, PR e comparação com o commit base), a entrega ao `ms-debt-manager`, o `Dockerfile` e a GitHub Action, e os schemas em `contracts`. A convenção de nomes dos scanners (`gem-<domínio>`) vale para os próximos. Veja [débitos técnicos](technical-debt.md).
