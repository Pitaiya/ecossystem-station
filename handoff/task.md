# Começar uma tarefa

Vale para trabalho que muda um repo, a infraestrutura ou a documentação da equipe. Perguntas e leitura não exigem task. Faça estes passos antes de alterar qualquer coisa.

Tasks ficam no Jira (projeto `TASK`) e documentos no Confluence, em `pitaiya.atlassian.net`. Modelos e dados da equipe ficam no [espaço STATION](https://pitaiya.atlassian.net/wiki/spaces/STATION/overview).

## 1. Identificar quem está trabalhando

A identificação fica em `contributor`, no `workspace.local.yaml` (veja o `workspace.local.example.yaml`): nome, usuário do GitHub e usuário do Atlassian.

- Se faltar algum campo, **pergunte à pessoa**. A página *Pessoas da equipe*, na pasta `equipe` do espaço STATION, ajuda a conferir. Grave o arquivo depois da confirmação.
- Não deduza quem é a pessoa pelo nome da máquina, pelo e-mail do Git ou por uma conta compartilhada. Se o MCP do Atlassian responder como a conta compartilhada *Pitaiya*, ela não identifica ninguém: peça à pessoa para conectar a própria conta.
- Os dados das pessoas ficam no Confluence e no arquivo local, que o Git ignora. Este repo é público: não os copie para cá.

## 2. Ter a task do Jira

Toda mudança tem uma task, e o link dela é obrigatório no Pull Request.

- Peça a chave ou o link e leia a task pelo MCP para conferir que ela existe e descreve o trabalho.
- Se não houver task, ofereça criar uma com o [Template - Issue](https://pitaiya.atlassian.net/wiki/spaces/STATION/pages/2916355). Crie somente com a autorização da pessoa e atribua à pessoa identificada.
- Trabalho que não cabe na task atual pede outra task. Não junte assuntos num mesmo Pull Request.

## 3. Decidir sobre a ADR

| Situação | O que fazer |
| --- | --- |
| Já existe uma ADR que cobre a decisão | Ligue a existente |
| Feature: capacidade nova, ou mudança de comportamento, contrato ou arquitetura | **Crie a ADR**, a menos que a pessoa diga que não quer. Avise que está criando |
| Bug, refatoração, documentação ou dependência | Crie somente se a pessoa pedir. Se aparecer uma decisão que vale registrar, sugira |

Para criar:

1. Procure ADRs relacionadas no site inteiro antes de escrever.
2. Copie o [Template - ADR](https://pitaiya.atlassian.net/wiki/spaces/STATION/pages/3276814) como documento interativo (*live doc*), sem o quadro de instruções.
3. Numere como `ADR-NNNN - Assunto`, em sequência única para o site: a maior já usada, mais um.
4. Guarde na pasta `ADRs` do espaço do domínio. Se o espaço não tiver a pasta, crie. Decisão que atravessa domínios fica no espaço STATION.
5. Deixe o status em **Proposta**. Quem decide é que a marca como Aceita. Escreva só o que foi verificado e marque o que falta.
6. Passe o link à pessoa e use-o no Pull Request.

Uma ADR aceita não é reescrita: abra outra que a substitua e ligue as duas.

## 4. Verificar o ambiente

Siga a [verificação de ambiente](environment.md) com os repos da task.

Depois, trabalhe nos repos seguindo o handoff de cada um. Para entregar, veja o [fluxo de Pull Request](submission.md).
