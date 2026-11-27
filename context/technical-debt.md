---
id: technical-debt
type: domain
tags: [technical-debt, scanners]
repos: [ms-debt-scanner, ms-debt-manager, ms-auto-fixer, ms-database-scanner]
---

# Análise de débitos técnicos

No desenho inicial, o `ms-debt-scanner` identifica débitos na CI, o `ms-debt-manager` registra os débitos e o `ms-auto-fixer` fica ligado ao fluxo de correções. Esse fluxo ainda precisa ter suas interfaces definidas.

O `ms-database-scanner` tem um scaffold Go + Chi. Seus limites e sua relação com esse fluxo ainda precisam ser definidos.

Veja o [mapa do ecossistema](ecosystem.md) e o [catálogo de repos](../workspace.yaml).
