---
name: video-com-ia-padrao
description: Transcreve, limpa a fala, usa auto-editor local calibrado para primeiro corte de pausas e MediaPipe para reenquadramento pelo rosto e zona segura de legenda, corta cenas e transforma qualquer vídeo com IA mantendo rosto, gestos, lábios e voz original. Use ao receber vídeo para editar ou transformar.
---

# Vídeo com IA — Padrão para Qualquer Vídeo

## Entender o pedido e o material

- Aplique este padrão a qualquer vídeo que o usuário enviar, seja selfie falando, anúncio, produto, passeio por um lugar, depoimento, bastidor, tela gravada ou cena sem pessoa.

- Defina o objetivo antes de cortar, como transformar cenário e roupa, só limpar e legendar, virar anúncio curto, trocar fundo, inserir elemento ou montar reel. Pergunte apenas quando o objetivo muda o resultado de forma material.

- Inspecione o arquivo com `ffprobe` antes de prometer qualquer coisa, anotando duração, resolução, proporção, fps e se há faixa de áudio.

- Extraia frames de vários momentos e olhe o vídeo de verdade, anotando quem aparece, gestos, objetos, texto na tela, luz, tremida de câmera e pessoas ao fundo.

- Transcreva localmente no idioma do vídeo, com timestamps por palavra, usando o helper em `scripts/transcrever.py`. A transcrição manda nos cortes, nunca o relógio sozinho.

- Mapeie cada trecho falado ao que acontece na imagem, principalmente dedo apontando, palma aberta, objeto mostrado, entrada em um lugar e apontar para baixo no CTA.

## Limpar a fala e cortar as cenas

- Corte cada cena em fronteira de frase completa, com folga de 0,15 a 0,3 segundo antes da primeira palavra e depois da última, sem cortar palavra no meio.

- Remova os vícios e repetições que não acrescentam, como "tá?", "tá vendo?", "tá bom?", "entendeu?", "né?" repetido, hesitações, falsos começos, pausas longas e frases repetidas tipo "clica aqui, clica aqui". O vídeo final tem que soar limpo e direto.

- Mantenha um vício apenas quando ele é a piada, o bordão intencional ou o gancho da cena, e diga ao usuário que manteve e por quê.

- Quando o trecho a remover está no fim da cena, encurte o corte antes dele. Quando está no meio, divida em duas partes e junte com corte seco no respiro, conferindo se gesto e boca não dão salto visível.

- Descarte trechos com flare no rosto, pessoas atravessando a frente da câmera, foco perdido ou câmera tremendo demais, salvo se a fala daquele trecho for indispensável.

- Respeite o limite da ferramenta de geração ao cortar. No Google Flow, edição video-to-video vai até 10 segundos para todos e até 15 segundos para assinantes Google AI, então divida cenas mais longas em fronteira de frase. Confira limites e custos atuais antes de afirmar valores.

- Exporte cada cena no formato de destino, por padrão vertical 720x1280 para reel, com `ffmpeg` reencodando vídeo e áudio. Nomeie os arquivos por ordem e conteúdo, como `cena1-abertura.mp4`.

- Guarde transcrição, tempos de cada corte, prompts e custos num arquivo do projeto, para qualquer conversa retomar o trabalho sem refazer a análise.

## Pré-edição local aprovada: auto-editor e MediaPipe

Teste real aprovado por Levy em 15/12/2026. Use estas duas ferramentas como melhoria desta skill, não como skill separada. Demucs e rembg não entraram: Demucs tem pesos pré-treinados apenas para fins científicos segundo o mantenedor e foi lento com ganho modesto; rembg com modelos comercialmente seguros falhou no produto com ervas testado.

### auto-editor — primeiro corte de pausas

- Use como primeiro passe em take bruto falado, antes do corte semântico por transcrição. Ele corta silêncio/pausa; não escolhe melhor tomada, não remove repetição de conteúdo e não substitui a limpeza de muletas.
- Nunca use o limiar padrão às cegas. Em take externo com ruído ambiente, o padrão pode não cortar nada porque o fundo mantém o áudio “ativo”.
- Calibre por take com preview. No teste aprovado, baseline de 74,81s: limiar 0,10 com margem de 0,25s gerou 67,31s, redução de 10,0% e 15 cortes; limiar 0,12 gerou 59,95s e ritmo mais agressivo. Comece conservador, mirando redução aproximada de 5–15%, salvo pedido explícito de ritmo mais rápido.
- Use `scripts/auto_editor_primeiro_corte.py` quando houver ambiente local. Sem limiar informado, ele testa 0,06/0,08/0,10/0,12 em preview e só renderiza se algum cair na faixa segura; fora disso, para para decisão humana.
- Depois de renderizar, transcreva de novo e compare com a transcrição original. Ouça ou peça julgamento dos pontos de corte quando houver risco de respiração, início/fim de palavra ou pausa intencional cortados.
- Instalação de referência do teste: ambiente isolado, auto-editor 31.12.0, cerca de 66 MB. CLI sob Unlicense/domínio público. Confira a versão atual antes de afirmar compatibilidade.

### MediaPipe — rosto, reenquadramento e zona de legenda

- Use Face Landmarker local quando houver rosto falando e o objetivo incluir reenquadramento vertical, legenda fora do rosto/boca ou seleção de frames.
- Amostre cerca de 10 frames por segundo para análise; interpolar e suavizar o centro do rosto antes de recortar, para não tremer. No teste aprovado: 714/749 amostras detectadas, 95,3%, 478 pontos por detecção.
- Recorte padrão do teste: largura de 82% do original, zoom aproximado de 1,22×, saída 720×1280, rosto um pouco acima do centro e legenda na faixa inferior sobre o tronco, aproximadamente 74–88% da altura, sempre conferindo frames reais.
- Se a taxa de detecção for baixa, houver falhas longas ou o rosto sair do quadro, não force o reenquadramento: mantenha o enquadramento original ou ajuste manualmente e diga o limite.
- Use `scripts/mediapipe_reenquadrar.py` com o modelo `face_landmarker.task`. A saída é vídeo sem áudio; muxar com o áudio original do mesmo trecho e conferir sincronia.
- Instalação de referência do teste: MediaPipe 1.4.0, OpenCV contrib/headless, modelo de 3,8 MB, código e modelo Apache-2.0. Nesta VM faltaram bibliotecas EGL/GLES e foi preciso extraí-las localmente e usar `LD_LIBRARY_PATH`; registre esse atrito se repetir, sem instalar no sistema sem necessidade.
- Processe rosto localmente. Não envie frames para provedor externo só para rastrear.

### Ordem recomendada quando os dois ajudam

1. Inspecionar e transcrever o original.
2. MediaPipe para analisar rosto e gerar reenquadramento sem áudio, se o plano original pedir.
3. Muxar reenquadramento com áudio original do trecho.
4. auto-editor conservador calibrado como primeiro corte de pausas.
5. Corte semântico/limpeza de muletas pela transcrição.
6. Legendas fora de rosto, boca e botões; normalização de loudness; conferência de frames, sincronia e áudio.

## Escrever os prompts de transformação

- Escreva o prompt em inglês, começando pela preservação e só depois pedindo a mudança. Use os modelos por tipo de vídeo em `references/prompts.md`.

- Preserve explicitamente o que não pode mudar, conforme o caso: mesmo rosto, barba, cabelo, gestos, movimento de cabeça, movimento dos lábios, timing, movimento de câmera, produto, embalagem, objeto na mão e composição.

- Peça a remoção de pessoas, objetos e textos indesejados do fundo em toda cena, nomeando o que sai.

- Posicione o elemento novo onde o gesto ou a fala indica, por exemplo o monumento exatamente onde o dedo levantado aponta, e não apenas "ao fundo".

- Troque roupa, cenário, luz, época ou estilo apenas quando o objetivo pede. Avise que manga longa cobre tatuagem do braço, que barba pode clarear e que texto, logo e rótulo pequeno podem distorcer na geração.

- Mantenha a identidade visual do projeto quando houver uma, como cores, roupa e cenário recorrentes entre as cenas.

- Quando a fala anuncia algo que não está na imagem, coloque literalmente esse algo na cena gerada. É a graça do formato motion control.

## Escolher a ferramenta e gerar

- Prefira a ferramenta em que o usuário já tem conta e plano. O Google Flow, com o modelo Omni Flash, edita o clipe enviado por prompt mantendo movimento e áudio original, e custa poucos créditos por segundo em 720p.

- Use o Runway Aleph como alternativa de edição video-to-video quando o Flow não servir, lembrando que lá a edição exige plano pago. Confira o saldo e o plano antes de prometer geração.

- Não use transferência de movimento a partir de foto, como Kling Motion Control, quando a fala importa, porque ela perde a sincronia da fala. Ela serve para dança, gesto e personagem sem diálogo.

- Quando o pedido é só limpar, cortar, legendar ou montar, faça localmente com `ffmpeg` e não gaste crédito de geração.

- Gere primeiro uma única cena de teste, a mais curta e representativa, e mostre o resultado ao usuário antes de gerar as demais.

- Gere uma vez por cena, sem variações nem re-rolls, salvo se o resultado sair quebrado ou o usuário pedir outra tentativa.

- Defina um teto de créditos no pedido ao navegador e mande parar e reportar se a interface mostrar custo muito acima do estimado.

- Baixe cada resultado no tamanho original ou 720p, confira duração, resolução e um frame de cada cena com os próprios olhos antes de entregar, e reporte créditos gastos por cena e no total.

## Montar e entregar o vídeo final

- Monte na ordem da fala original, com abertura e CTA podendo ficar originais quando o contraste com as cenas transformadas ajuda a piada ou a venda.

- Ofereça o vídeo original pequenininho no canto inferior esquerdo durante as cenas transformadas quando o formato for motion control, sincronizado com a cena.

- Queime legendas no idioma do vídeo a partir da transcrição, já sem os vícios removidos nos cortes, com letra grande, contraste alto e fora da zona dos botões da plataforma.

- Mantenha a voz original como faixa principal. Se alguma cena voltar com áudio regenerado ou dessincronizado, sobreponha o áudio original daquele trecho na montagem.

- Trate música como camada baixa sob a voz, com licença limpa, e nunca cubra a fala.

- Exporte no formato do destino, por padrão reel vertical 720x1280, e confira o arquivo inteiro com frames de cada cena, legenda legível, áudio presente e duração final.

- Entregue o vídeo final junto com as cenas individuais, dizendo o que foi cortado da fala, o que foi transformado, quanto custou e o que ficou pendente de decisão do usuário. Não publique nada sem aprovação.

## Available connectors

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) for the paid Aleph video-editing alternative when Google Flow cannot do the job.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Google Flow](https://labs.google/flow) for video-to-video editing of the uploaded scenes. Carry the scene files, the exact English prompt per scene, one generation per scene and a credit ceiling into the browser task, and verify credits spent, duration and preservation of face, gestures and audio in the report.

## Alternatives for better results

- Grave um vídeo novo curto, de 10 a 20 segundos por cena, câmera parada ou acompanhando devagar, boa luz no rosto e gestos naturais, quando o vídeo enviado estiver tremido, escuro ou com gente demais no fundo.

- Segure um objeto na gravação quando quiser que ele também se transforme na cena gerada.

- Divida um vídeo longo em uma série de reels curtos, um gancho por vídeo, quando a fala tem vários assuntos e o objetivo é anúncio ou rede social.
