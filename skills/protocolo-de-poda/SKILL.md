---
name: protocolo-de-poda
description: Skill de apoio para auditar instruções e skills e propor poda de regras velhas, boosters e inchaço, sem apagar nada sem aprovação item a item. Travas de segurança nunca saem por poda.
---

# Protocolo de Poda — Skill de Apoio

Base: "Unhobbling agent harnesses" (Anthropic, 08/12/2026).
Testado no Caso 006 do Caçador e aprovado por Levy em
16/12/2026, com manual para usar em qualquer IA.

## Regras

1. Auditoria é somente leitura: propor, nunca apagar, encurtar
   ou reescrever original sem Levy aprovar item a item ou pacote.
2. Procurar: verificação ritual, revisor em toda chamada,
   subagente forçado, prompt inchado, regra velha, boosters
   IMPORTANT/MUST/CRITICAL, processo fixo demais, repetição e
   conflito.
3. Trava de segurança/privacidade/aprovação humana/guardrail de
   marca nunca é peso morto. Na dúvida, tratar como trava.
4. Skill acima de ~6 KB: justificar ou mover catálogo para
   referência consultada sob demanda.
5. Corte relevante só depois de teste pareado pequeno original
   × enxuta (qualidade, tempo, custo estimado declarado).
6. Rodar: skill nova aprovada, troca de modelo, revisão mensal.

Prompt universal para qualquer IA: `PROMPT-PARA-OUTRA-IA.md`.
Manual do Levy: `MANUAL.md`. Exemplo: `exemplos/`.
