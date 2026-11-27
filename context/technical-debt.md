---
id: technical-debt
title: Análise de débitos técnicos
type: domain
tags: [technical-debt, scanners]
repos: [ms-debt-scanner, ms-debt-manager, ms-auto-fixer, ms-database-scanner, contracts]
---

# Análise de débitos técnicos

O `ms-debt-scanner` executa verificações de débito técnico no checkout da CI. O catálogo e a CLI ficam no repo do scanner e usam Ruby. A primeira verificação identifica anotações explícitas de débito com prazo vencido. A action roda em modo informativo, gera um relatório JSON e disponibiliza o caminho do relatório para a CI publicar como artefato.

No desenho atual, o `ms-debt-manager` registra os débitos e o `ms-auto-fixer` fica ligado às sugestões de correção. O diagnóstico de um alerta também pode alimentar esse fluxo. A integração entre o scanner e o manager e o contrato compartilhado de achados ainda precisam ser definidos.

O `ms-debt-manager` tem base Go + Chi. O `ms-auto-fixer` foi inicializado em Python + LangChain. O `ms-database-scanner` tem scaffold Go + Chi; seu escopo e sua relação com os demais scanners ainda precisam ser definidos.

O repo `contracts` foi reservado para os contratos compartilhados. Veja a [visão do produto](ecosystem.md) e o [fluxo de alertas](observability.md).
