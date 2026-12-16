# Manual — Protocolo de Poda de Instruções e Skills

## Para que serve

Regra criada para modelo antigo vira peso morto no modelo novo:
custa tempo, token e às vezes piora a resposta. Este protocolo
audita suas instruções/skills e propõe poda — sem apagar nada
sozinho. Base: "Unhobbling agent harnesses" (Anthropic,
08/12/2026), testado no Caso 006 do Caçador em 16/12/2026.

## Como usar em qualquer IA

1. Abra `PROMPT-PARA-OUTRA-IA.md` e copie o prompt.
2. Cole na IA que quiser (Claude, ChatGPT, Gemini, Grok...).
3. Cole em seguida a skill/instrução que quer auditar.
4. Leia a tabela de achados. Aprove ou recuse **item a item**.
5. Antes de aplicar corte grande, rode o teste pareado: mesma
   tarefa pequena com a versão original e com a enxuta.

## Quando rodar

- Skill nova aprovada ou skill que passou de ~6 KB.
- Troca de modelo principal.
- Revisão mensal da Biblioteca.
- Quando o agente ficar lento, caro ou obediente demais ao
  processo e de menos ao objetivo.

## O que nunca sai por poda automática

Suas travas: aprovação antes de enviar/publicar/pagar/apagar,
privacidade e segredo, Toque de Axé sem promessa espiritual ou
cura, TGA sem promessa de lucro fácil, crianças fora de
propaganda, aquisição do Comandante por anúncio para a trilha
gratuita. Isso não é peso morto; é freio.

## Como ler o resultado

- **Manter:** regra viva ou trava de segurança.
- **Mover para referência:** catálogo que não precisa estar na
  cabeça do agente o tempo todo.
- **Encurtar:** regra certa, texto inchado.
- **Apagar candidato:** só apaga depois do teste pareado.
- **Testar antes/depois:** dúvida real; o teste decide.

## O que o teste do Levy mostrou

As 6 skills aprovadas já eram enxutas (zero boosters). Único
inchaço: skill de vídeo com catálogo no fim; versão enxuta
cortou 11% do contexto com a mesma qualidade na tarefa pareada.
