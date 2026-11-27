---
id: technical-debt
title: Análise de débitos técnicos
type: domain
tags: [technical-debt, scanners]
repos: [ms-debt-scanner, ms-debt-manager, ms-auto-fixer, ms-database-scanner, contracts]
---

# Análise de débitos técnicos

No desenho inicial, o `ms-debt-scanner` identifica débitos a partir da CI, o `ms-debt-manager` registra os débitos e o `ms-auto-fixer` fica ligado às sugestões de correção. O diagnóstico de um alerta também pode alimentar esse fluxo. Os contratos dessas trocas e as regras de execução ainda precisam ser definidos.

O `ms-debt-scanner` tem base Go e o `ms-debt-manager` tem base Go + Chi. O `ms-auto-fixer` foi inicializado em Python + LangChain. O `ms-database-scanner` tem scaffold Go + Chi; seu escopo e sua relação com os demais scanners ainda precisam ser definidos.

O repo `contracts` foi reservado para os contratos compartilhados. Veja a [visão do produto](ecosystem.md) e o [fluxo de alertas](observability.md).
