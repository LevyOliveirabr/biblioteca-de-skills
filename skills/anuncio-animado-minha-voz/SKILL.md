---
name: anuncio-animado-minha-voz
description: Cria anúncio animado vertical por código (Remotion) com a voz clonada do usuário e avatar opcional. Use ao pedir reel/anúncio animado, variação por profissão ou troca de narração.
---

# Anúncio Animado com Minha Voz — Remotion

## Stack enxuta validada

- **Remotion** como motor de vídeo por código (frame-based) +
  **Rough.js** para traços desenhados à mão animados.
- GSAP, Motion e anime.js ficam fora: são redundantes dentro do
  Remotion. Three.js e Lottie só entram quando o roteiro pede.
- Não instale lista de ferramentas de post sem testar: o método é a
  stack mínima que entrega, não o catálogo.

## Template

- Vertical 1080x1920, duração e limites de cena configuráveis,
  identidade visual parametrizável (no teste: navy/cyan), área segura
  do Instagram respeitada.
- 4 cenas: gancho → tarefas para delegar → slogan → CTA.
- Variante nova = JSON novo de textos (profissão, gancho, 3 tarefas).
  No teste, a segunda variante saiu trocando só o JSON — reaproveitar
  é o ponto do formato.
- Avatar opcional em janela circular picture-in-picture via prop
  `avatarVideo`, gerado a partir do mesmo áudio da narração para o
  lip-sync fechar.

## Áudio

- Trilha original sintetizada localmente (120 BPM no teste), sem
  licença de terceiros.
- Narração em primeiro plano, música ~19–20 dB abaixo, fades,
  limitador, loudness ~-16 LUFS.
- Troca de narração em 1 comando:
  `scripts/mixar-audio.sh <video-mudo> <narracao.mp3> <saida.mp4> [duracao]`
- Se a narração não couber, o script para com erro claro. A correção
  é alongar o template, nunca acelerar a voz.

## Fluxo com a voz do usuário

- **ElevenLabs = voz**: Instant Voice Clone a partir de 1–2 minutos de
  áudio limpo. Guia de gravação e roteiros prontos em
  `references/voz-clonada-guia.md`.
- **HeyGen = rosto/avatar opcional**, quando o anúncio pede presença.
- **Remotion = embalagem**: motion, montagem e variações por código.
- Clone serve para volume e variações; nos vídeos principais, o
  usuário gravando de verdade continua sendo a recomendação, porque
  ele é a autoridade da marca.
- Declare conteúdo gerado/alterado por IA nos anúncios quando a
  plataforma pedir.

## QA e honestidade

- Extraia frames de cada cena e confira leitura, área segura e
  sincronia antes de entregar.
- Narração sintética de teste é placeholder e se diz isso. Não
  apresente placeholder como voz final.
- CTA que depende de link ainda não publicado fica marcado como
  pendência, não como pronto.
- Promessa de economia de tokens ou de custo vinda de post não se
  repete sem prova no próprio teste.

## Prova do teste (12–13/12/2026)

Template renderizou variantes contador e assistente de licitação em
~47s por vídeo de 12s e ~84s no de 20s, custo zero além de computação
local. Aprovado pelo Levy em 13/12/2026 ("Gostei muito"). Pendente:
MP3 da voz clonada para a mixagem final.

## Outra marca (brand.json)

A identidade da marca não fica no código: `template/brand.json`
traz marca, slogan, CTA, @, cores e os textos fixos das cenas
(`tituloTarefas`, `fraseMarca`, `tituloCta` e `subtituloCta`), e o
`template/src/Reel.jsx` lê todos esses campos dele (a `marca` entra
como texto alternativo da foto de perfil). Para outra marca
(Obsidella, Toque de Axé), troque o `brand.json` e o JSON de textos
da variante — sem editar JSX. Os textos das variantes (profissão,
gancho, tarefas) continuam nos `variants/*.json`.

Correção de 22/12/2026: `cores.destaque` passou de `#22d3ee` para
`#12e6e6`, e `cores.textoSuave` de `#bcd3ee` para `#c7d7ee`, que
eram as cores fixas do JSX antes do `brand.json`. Assim o render da
marca original mantém a aparência. O render com o `brand.json`
ainda precisa ser conferido.

## Trilha

A trilha é um arquivo de áudio da pasta do projeto: sintetize
localmente a 120 BPM ou use um arquivo seu, no mesmo ritmo. Nada de
caminho fixo de máquina. O `scripts/mixar-audio.sh` procura, nesta
ordem, `audio/trilha-<duração>s.wav` (ex.: `trilha-20s.wav`),
`audio/trilha.wav` e `audio/trilha-original.wav`; se nenhuma
existir, para com erro.
