# Fonte — Post do @0xCarrera (motion design por código)

- **Link:** https://x.com/0xCarrera/status/2131787198781440277
- **Autor:** Carrera (@0xCarrera), conta verificada
- **Post de:** 12/12/2026
- **Analisado e testado em:** 12–13/12/2026, a pedido do Levy
- **Status:** testado e aprovado — virou a skill
  `anuncio-animado-minha-voz`

## O que o post prometia

Transformar um agente de IA em motion designer usando 14 repositórios
do GitHub: Three.js, Remotion, GSAP, Excalidraw, Rough.js, anidoodle,
papercraft, Lottie, Motion, anime.js, tldraw, unslop, Open Design e
huashu-design. O post citava outro, do @woodxbt, com artigo prometendo
mais filmes com menos uso de tokens.

## O que era verdade

- A lista é útil como catálogo de ferramentas reais de motion por
  código.
- O post principal **não traz prova nem benchmark**. As promessas de
  economia de tokens são do artigo citado e **não foram provadas** no
  nosso teste; não fazem parte da skill.
- Para anúncio vertical narrado, a stack que entrega é enxuta:
  **Remotion + Rough.js**. GSAP/Motion/anime.js são redundantes dentro
  do Remotion; Three.js/Lottie só quando o roteiro pede.

## O que foi testado

Template vertical 1080x1920 parametrizável, 4 cenas (gancho → tarefas
para delegar → slogan → CTA), identidade navy/cyan do Comandante de
IA, área segura do Instagram, trilha original sintetizada localmente
(120 BPM, sem licença de terceiros).

- Variantes contador e assistente de licitação por JSON de textos:
  a segunda saiu trocando só o JSON, reaproveitamento provado.
- Versões mudas de 12s, com áudio (narração sintética acelerada) e
  versão de 20s com narração placeholder em velocidade natural.
- Render de ~47s por vídeo de 12s e ~84s no de 20s, **custo zero**
  além de computação local.
- Avatar em janela circular implementado no template e testado com
  vídeo provisório.
- Troca de narração em 1 comando (`scripts/mixar-audio.sh`), com erro
  claro se a narração não couber: alonga-se o template, nunca se
  acelera a voz.

Fluxo com a voz do Levy, coração da skill: ele paga ElevenLabs e
"Reigen" (quase certamente HeyGen, grafia não confirmada) e quer a
própria voz clonada porque quer ser a autoridade do Comandante de IA.
ElevenLabs = voz, HeyGen = avatar opcional, Remotion = embalagem.
Guia de gravação e roteiros prontos em
`skills/anuncio-animado-minha-voz/references/voz-clonada-guia.md`.

## Veredito

**Aprovado pelo Levy em 13/12/2026** ("Gostei muito" e "Registra como
skill na Biblioteca de Skills"). A conversa de origem foi renomeada
para "Anúncio Animado com Minha Voz — Remotion" e continua sendo o
lugar de executar novos anúncios; a biblioteca só registra a skill.

Pendências honestas: MP3 da voz clonada do Levy para a mixagem final,
avatar ainda provisório, CTA "link na bio" esperando o link de
captura da trilha gratuita, nada publicado e nada no Meta Ads.
