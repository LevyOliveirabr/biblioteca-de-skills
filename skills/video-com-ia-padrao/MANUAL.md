# Manual — Vídeo com IA (Padrão para Qualquer Vídeo)

## O que faz

Transforma qualquer vídeo com IA mantendo a pessoa de verdade: rosto,
gestos, sincronia dos lábios e voz original. O cenário e a roupa mudam,
a fala e o movimento continuam os seus.

O método completo:

1. **Transcreve** o vídeo com tempo de cada palavra.
2. **Limpa a fala**: tira "tá?", "tá vendo?", hesitações e repetições,
   para o vídeo soar limpo e direto. Só mantém um vício quando ele é a
   piada ou o gancho.
3. **Corta as cenas** em fronteira de frase, respeitando o limite da
   ferramenta de geração.
4. **Transforma cada cena** com IA video-to-video e prompt de
   preservação: mesmo rosto, mesmos gestos, mesma boca, novo cenário.
5. **Monta o final**: voz original por cima, vídeo original pequeno no
   canto, legendas queimadas e entrega pronta para postar.

Melhoria aprovada em 15/12/2026, vinda do teste do Kit Local de
Edição com IA:

- **auto-editor** faz o primeiro corte de pausas em take bruto, com
  limiar calibrado por take. No teste, 74,81s → 67,31s no modo
  conservador. Não substitui o corte semântico nem a limpeza de
  muletas.
- **MediaPipe** rastreia o rosto localmente para reenquadrar o vídeo
  vertical e manter a legenda fora do rosto e da boca. No teste,
  detectou o rosto em 95,3% das amostras.
- **Demucs e rembg não entraram.** Demucs tem pesos apenas para fins
  científicos segundo o mantenedor e foi lento com ganho modesto;
  rembg com modelos comercialmente seguros falhou no produto com
  ervas testado.

## Para que serve

- Anúncio falando para a câmera que muda de cenário a cada frase
  (o formato que aprovamos no teste).
- Selfie, depoimento, bastidor, passeio por um lugar, vídeo de
  produto, tela gravada e cena sem pessoa.
- Limpar e legendar um vídeo sem transformar nada também funciona:
  a skill cobre só a edição quando é isso que você quer.

## Como trabalhar com ela

- Mande o vídeo na conversa **"Vídeo com IA - Motion Control"** e diga
  o que quer em cada trecho, ou deixe a IA propor a partir da sua fala.
- Gravação que funciona melhor: câmera parada ou acompanhando devagar,
  boa luz, gestos naturais, apontar para onde o elemento novo deve
  aparecer. Segurar um objeto ajuda: ele se transforma junto.
- A primeira cena é sempre o teste: gera uma, você julga, e só depois
  gera o resto. Nada de gastar crédito em tudo de uma vez.

## O que precisa

- **Google Flow** (caminho usado no teste): edição video-to-video de
  clipes de até 10 segundos para todos e até 15 segundos para
  assinantes Google AI. Conta grátis ganha 50 créditos por dia; plano
  pago dá mais créditos e clipes mais longos.
- **Runway pago** como alternativa: o Aleph edita vídeo preservando
  fala e gestos, mas a edição só libera em plano pago (Standard a
  partir de US$ 15/mês no anual, conferido em 13/12/2026) e custa
  28 créditos por segundo.
- Kling Motion Control **não serve** para vídeo falando: ele transfere
  movimento de um vídeo para uma foto e a fala se perde.

Confira limites e preços atuais antes de gerar: eles mudam.

Para a pré-edição local aprovada:

- **auto-editor 31.12.0** no teste, ambiente isolado de cerca de
  66 MB, CLI sob Unlicense/domínio público.
- **MediaPipe 1.4.0** com Face Landmarker de 3,8 MB, código e modelo
  Apache-2.0. Na máquina do teste faltaram bibliotecas EGL/GLES, que
  foram extraídas localmente sem instalar no sistema.
- Scripts incluídos: `scripts/auto_editor_primeiro_corte.py` e
  `scripts/mediapipe_reenquadrar.py`.

## Custos reais do teste (13/12/2026)

Reel completo do Comandante de IA, 57,6 segundos na primeira montagem
e 56,2 segundos na v2 aprovada como propaganda (corte da menção às
crianças, sem regravar), 4 cenas transformadas (Estátua da Liberdade,
maior prédio, Amazônia e "você comanda a IA"):

- **90 créditos do Google Flow** no total (12 na cena de teste +
  78 nas outras três), a 3 créditos por segundo em 720p.
- Conta Google AI Pro do Levy, já assinada. Com créditos grátis do
  dia (50/dia), o mesmo reel sairia em cerca de 2 dias sem pagar nada
  a mais.
- Transcrição, cortes, limpeza de fala, legendas e montagem: custo
  zero, feitos localmente.

## Como instalar em outra IA

- **Claude**: compacte esta pasta em ZIP e envie em
  Personalizar > Skills (passo a passo no `MANUAL-GERAL.md` da
  biblioteca).
- **Claude Code**: copie a pasta para `~/.claude/skills/`.
- **ChatGPT / Gemini / outra IA**: cole o `PROMPT-PARA-OUTRA-IA.md`
  nas instruções do GPT, Gem ou Projeto.

Observação honesta: a skill é o método. Para gerar as cenas, a outra
IA precisa de acesso ao Flow, ao Runway ou equivalente, ou te entrega
cortes e prompts prontos para você gerar.

## Origem

Nasceu do reel do @rodrigogfp no Instagram, analisado em 12/12/2026.
Fonte registrada em `fontes/rodrigogfp-video-to-video.md`.
Testada com vídeo real do Levy e aprovada por ele em 13/12/2026.

A pré-edição local com auto-editor e MediaPipe veio do carrossel e
PDF de Eduardo Cavalcanti (@eduardocavalcanti) com 7 repositórios de
edição de vídeo. Fonte e teste registrados em
`fontes/eduardocavalcanti-7-repositorios-edicao-video.md`.
Testada localmente com vídeo e produto reais do Levy em 15/12/2026;
Levy aprovou auto-editor + MediaPipe na skill de vídeo no mesmo dia.
