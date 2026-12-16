# Caso 006 — Anthropic Unhobbling / Prompt Audit

Origem: reel do @arthurdiniztv (não comentamos). Fonte oficial:
"Unhobbling agent harnesses", Lance Martin, Anthropic,
08/12/2026. Auditoria somente leitura; nada foi alterado.
Custo R$ 0 além do uso normal.

## O que a Anthropic realmente diz

Regras criadas para modelos antigos viram peso morto nos novos:
verificação ritual, revisor em toda chamada, subagente forçado,
prompt inchado, regra velha, boosters IMPORTANT/MUST/CRITICAL,
processo fixo demais. No benchmark ilustrativo deles, com
anti-padrões plantados, custo por ticket caiu ~23% após a poda
e a acurácia subiu levemente. Não é promessa universal, e
"tira tudo automaticamente" é exagero do reel: poda sem revisão
remove trava de segurança junto.

Comandos oficiais citados na triagem: `/doctor prompt-audit`,
`/claude-api prompt-audit`, `/claude-api harness-audit`. Não
executamos os comandos aqui; auditamos manualmente pelo mesmo
critério, nas skills reais do Levy.

## Auditoria das 6 skills aprovadas

| Skill | Tamanho | Palavras | Boosters | Leitura |
|---|---:|---:|---:|---|
| anuncio-animado-minha-voz | 3.002 B | 448 | 0 | enxuta |
| loop-honesto | 3.050 B | 464 | 0 | enxuta |
| modern-web-guidance | 2.590 B | 345 | 0 | enxuta |
| poster-vivo-3d | 3.420 B | 539 | 0 | enxuta |
| vox-explainer | 3.893 B | 579 | 0 | enxuta |
| video-com-ia-padrao | 11.712 B | 1.849 | 0 | **3x as outras** |

Achados:

- **Boosters:** zero IMPORTANT/MUST/CRITICAL nas 6. Nossas
  skills já nasceram sem esse vício.
- **Subagente forçado / revisor ritual:** nenhuma skill manda
  delegar ou revisar por ritual.
- **Repetição:** guardrails aparecem em mais de uma skill
  (Loop Honesto concentra), mas são travas de segurança do Levy
  — Toque sem promessa espiritual/cura, TGA sem lucro fácil,
  crianças fora de propaganda, não enviar sem ok. **Manter.**
- **Único inchaço real:** video-com-ia-padrao, 11,7 KB. As
  seções finais "Available connectors / Websites / Alternatives
  for better results" são catálogo de referência, não instrução
  de execução: candidatas a sair do SKILL.md e viver em
  referência consultada sob demanda. Proposta enxuta em cópia
  isolada ao lado: 10.410 B (−11%, ~325 tokens estimados a menos
  por leitura; estimativa por caracteres/4, não medição real).
- **Regra velha:** nenhuma detectada; a mais antiga é de
  14/12/2026. O risco aqui é futuro, não presente.

## Pareado original × enxuta

Tarefa pequena: "recebi um vídeo selfie, o que faço primeiro?"
Com as duas versões, a resposta é a mesma (transcrever, limpar
fala, auto-editor/MediaPipe, prompts, gerar, montar), porque a
parte removida era catálogo, não passo do fluxo. Qualidade
igual, contexto menor. Sem medição de token real nesta sessão;
número acima é estimativa declarada.

## Protocolo de poda proposto

1. A cada skill nova aprovada ou a cada mês, rodar esta
   auditoria: tamanho, boosters, repetição, regra velha.
2. Skill acima de ~6 KB: justificar ou mover catálogo para
   referência.
3. Trava de segurança nunca sai por poda automática; só com
   Levy aprovando item a item.
4. Mudança real só depois de teste pareado pequeno.

Aula Comandante: "regra que protegia do modelo antigo pode
estar travando o novo — audite antes de acumular."

## Recomendação

**Adotar o protocolo de poda** como rotina do Caçador/Biblioteca
e aprovar a enxuta da skill de vídeo como primeira aplicação.
Nada aplicado ainda; original intacto.
