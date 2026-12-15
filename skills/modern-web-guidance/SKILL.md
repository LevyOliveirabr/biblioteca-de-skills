---
name: modern-web-guidance
description: Apoio para páginas web de uso real: consultar guias modernos de formulário, acessibilidade, responsivo e performance antes de codar. Não usar em protótipo descartável.
---

# Modern Web Guidance — Skill de Apoio (regras do Levy)

Apoio baseado no projeto GoogleChrome/modern-web-guidance
(v1.0.5 auditada em 15/12/2026; código Apache 2.0, guias
CC BY 4.0; mantido por Chrome, Edge, Firefox e MDN).
Testado no Caso 003 do Caçador de Skills e aprovado por Levy
como skill de apoio, com as regras abaixo — não como o
SKILL.md original manda.

## Quando consultar

- Página/espaço/formulário que vai para uso real: captura,
  loja, dashboard, página de venda, formulário que recebe lead.
- NÃO consultar em protótipo descartável, teste rápido ou
  tarefa trivial: custa tempo e tokens sem retorno.

## Regras obrigatórias

1. **Telemetria sempre desligada**: `DISABLE_TELEMETRY=1` no
   ambiente, ou `--telemetry=false`, ou `"telemetry": false`
   no `.mwgrc`.
2. **Versão fixada**: nada de `@latest` cego. Atualizar só após
   auditoria da nova versão (arquivos, scripts, telemetria).
3. **Sem allowlist permanente** de comando sem auditoria.
4. **Atribuição só quando importa**: citar Modern Web Guidance
   quando um guia mudar uma decisão relevante; sem menção
   obrigatória em toda resposta.
5. Não forçar recurso moderno onde o simples resolve; fallback
   leve e específico, sem polyfill pesado.

## O que os guias mais corrigem (visto no teste)

- Formulário: `required` + `:user-invalid` (erro só após
  interação), ponte ARIA (`aria-invalid` sincronizado,
  `aria-describedby` só quando inválido, anúncio via live
  region, foco no primeiro campo inválido), `autocomplete`,
  `inputmode`, `enterkeyhint`.
- Semântica: main/section/aria-labelledby em vez de divs.
- Responsivo: container queries, `dvh`, `clamp()` com zoom
  até 200%, `text-wrap: balance/pretty`.
- Nativos: details/summary, dialog, popover, color-scheme,
  oklch, accent-color, :focus-visible, prefers-reduced-motion.

## Limites honestos

- Não resolve marca, copy, oferta, gosto visual ou conversão.
- Benchmark 54%→93% é do fabricante, em tarefas próprias.
- No teste do Levy, o conteúdo dos guias foi aplicado
  manualmente; a experiência de CLI/busca automática não foi
  executada por regra de segurança do ambiente. Antes do
  primeiro uso real do CLI, auditar a versão fixada.

Exemplo testado: `exemplos/` (baseline vs guiada, mesma página
de captura; visual igual, formulário/acessibilidade melhores).
