---
name: vox-explainer
description: Vídeo explicativo estilo Vox em código, vertical 1080x1920, uma frase por cena com legenda e trilha. Use para explicar ideia, produto ou processo em 30-60s.
---

# Vox Explainer — Vídeo Explicativo em Código

Método adaptado da skill `vox-explainer` de Charlie Hills
(github.com/charlie947/motion-graphics-skills, licença MIT), testado e
aprovado por Levy em 14/12/2026 no Caso 001 do Caçador de Skills.
Prova: kit de banho de ervas do Toque de Axé, 30 s, 10 cenas,
1080x1920 a 24 fps, render em ~53 s, custo direto zero.

## Antes de construir

- Defina a pergunta "por que" que um estranho meio entende. Ela é a
  primeira cena, grande, com a primeira surpresa em até 5 s.
- Todo fato em tela precisa de fonte ou ser afirmação do próprio
  produto/tradição do Levy. Não inventar número, data ou citação.
- Paleta: 3 cores + 1 acento, da marca do projeto. Padrão do teste:
  vermelho #B8312A, creme #F1E6D0, papel #FBF7EE, navy #14213D,
  amarelo #F2C230. Rotular padrão como padrão.
- Formato padrão do Levy: vertical 1080x1920 (reel/anúncio).

## Roteiro

- 8-14 cenas, uma frase por cena, ~3 s por cena.
- Primeira cena = pergunta. Última = fechamento em até 5 palavras
  (ex.: "Limpeza primeiro. Caminho aberto depois.").
- Tipos de cena: afirmação cinética, cards de papel, antes/depois,
  rótulo com seta, contador, grade.
- Legenda inferior em card escuro, uma frase por cena, legível no
  celular. Progresso discreto (pontos) ajuda a segurar até o fim.
- Tom do Levy: claro e direto, afirmando a função de cada coisa.
  Sem depoimento falso, sem garantia inventada.

**A regra "nada de 'não promete'", sem ambiguidade:**
- **Proíbe** texto defensivo dentro da peça: "não é milagre", "não
  promete cura", "versão simplificada" — isso enfraquece a peça e
  soa como desculpa.
- **Permite** afirmar a função tradicional de cada elemento
  ("arruda: limpeza e descarrego").
- **Proíbe** diagnosticar a pessoa ("isso é energia parada") ou
  prometer resultado na vida dela ("vai abrir seus caminhos",
  "prosperidade", "cura"). Função da erva pode; efeito garantido
  na pessoa, nunca.

## Construção

- Um HTML autocontido, canvas 1080x1920, sem rede, sem fonte ou
  biblioteca externa.
- `window.seek(t)` determinístico: desenha exatamente o instante
  pedido a partir do tempo. Sem `Math.random()` no render; grão e
  textura com semente fixa.
- Visual: papel rasgado, halftone, tipografia condensada forte,
  cards com sombra e franja de cor nas bordas.
- Movimento "on twos": tempo visual quantizado em passos de 1/12 s,
  render a 24 fps. Sem easing corporativo suave, sem typewriter,
  sem gradiente/glow/bounce em texto.
- Objetos desenhados em código (ervas, pacote, frasco, panela) ou
  recortes reais em profundidade. Logo real só de arquivo real,
  nunca redesenhada de memória.

## Som

- Som não é opcional: cama baixa, impacto em cada cena nova,
  elevação na última frase.
- Narração do Levy (gravada ou clonada) por cima da trilha é o
  formato final. Sem voz, entregar com trilha/impactos e dizer que
  falta a narração.
- Trilha original sintetizada localmente quando não houver música
  licenciada: ver `scripts/gerar-audio.py`.

## Render e QA

- Não instalar HyperFrames nem outra dependência sem auditoria e
  aprovação. A captura local resolve: `scripts/capture-cdp.mjs`
  serve a pasta em 127.0.0.1, avança `window.seek` no Chrome
  headless e grava MP4 via WebCodecs.

```bash
node scripts/capture-cdp.mjs --root . --page template/index.html \
  --out saida-mudo.mp4 --duration 30 --fps 24 --mode seek-webcodecs
ffmpeg -i saida-mudo.mp4 -i audio.wav -c:v copy -c:a aac \
  -b:a 160k -shortest -movflags +faststart saida.mp4
```

- Variáveis da captura: `REMOTION_PROJETO` = pasta do projeto
  Remotion que tem o `package.json` e o `node_modules/ws` (ou o
  caminho do próprio `package.json`); sem ela, vale a pasta atual.
  `CHROME_HEADLESS` = caminho do `chrome-headless-shell` (ou passe
  `--chrome <caminho>`); sem os dois, o script procura
  chrome-headless-shell, chromium ou google-chrome no PATH e, se não
  achar, para com erro claro.

- QA obrigatório: contact sheet com o meio de cada cena; conferir
  texto cortado, sobreposição, nomes e números; ffprobe de
  resolução/fps/duração/áudio; volume médio perto de -20 dB.
- Template de referência: `template/index.html` (a prova aprovada).
  Trocar pergunta, cenas, desenhos e paleta; manter seek, legenda
  e quantização.

## Limites honestos

- Ilustração em código explica, mas não gera o desejo de uma foto
  real de produto. Para produto, combinar com Pôster Vivo 3D.
- Para volume de variantes por texto/profissão, Remotion continua
  melhor. Vox é para uma explicação bem contada por vez.
