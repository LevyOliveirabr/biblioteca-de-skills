# Fonte — 7 repositórios que editam vídeos com IA

- Autor: Eduardo Cavalcanti, @eduardocavalcanti
- Post: https://www.instagram.com/p/DgV21-Ejqo3/
- Material analisado: carrossel e PDF enviados pelo Levy
- Triagem: 13/12/2026
- Teste real: 15/12/2026, local, custo de API paga zero
- Veredito do Levy: aprovou auto-editor + MediaPipe na skill de vídeo em 15/12/2026

## O que a fonte prometia

Um fluxo em que a IA lê a fala transcrita, escreve cenas/comandos em
código e ferramentas abertas executam transcrição, corte de silêncio,
separação de áudio, rastreamento de rosto, recorte de fundo e
renderização: Whisper.cpp, Remotion, MediaPipe, rembg, Demucs,
auto-editor e OpenMontage.

## O que era verdade e o que já tínhamos

A lista era relativamente honesta, com comandos, licenças e limites.
Para o Levy, Whisper com timestamps e Remotion já faziam parte do
fluxo aprovado, então foram tratados como base/comparação. OpenMontage
ficou só como referência futura, sem instalação, por tamanho,
sobreposição com o fluxo atual, AGPL-3.0 e provedores pagos opcionais.

## Teste real

Material: take bruto do Levy andando e falando ao ar livre, 74,81s,
478×850; imagem vertical do kit de banho de ervas, 1120×2240.
Originais preservados; provas sem a abertura que menciona crianças.

### Aprovado e incorporado à skill video-com-ia-padrao

- **auto-editor 31.12.0** — padrão não cortou nada com ruído ambiente;
  calibrado em limiar 0,10/margem 0,25s, reduziu 74,81s para 67,31s
  com 15 cortes e sem perda semântica óbvia. Limiar 0,12 gerou 59,95s,
  mais agressivo. Entra como primeiro corte de pausas, sempre
  calibrado e revisado.
- **MediaPipe 1.4.0 / Face Landmarker** — rosto em 714/749 amostras,
  95,3%, 478 pontos. Reenquadramento 720×1280 com zoom aproximado de
  1,22× e legenda fora do rosto/boca. Entra para reenquadramento e
  zona segura de legenda. Atrito: bibliotecas EGL/GLES ausentes na VM
  do teste, extraídas localmente.

### Testado e não incorporado

- **Demucs 4.1.0 / HTDemucs** — separou voz de trecho de 42,50s, com
  80 palavras transcritas antes e depois, mas a separação levou cerca
  de 4,1× a duração do áudio, o ganho foi modesto neste trecho e os
  pesos pré-treinados são apenas para fins científicos segundo o
  mantenedor, apesar de o código ser MIT. Não vira padrão comercial.
- **rembg 2.0.92** — BRIA RMBG 2.0 não foi usado por ser CC BY-NC 4.0.
  U²-Net apagou os maços de ervas; ISNet deixou ervas translúcidas e
  fragmentos do chão; BiRefNet General Lite estourou a memória duas
  vezes. Não vira etapa confiável para produto do Toque de Axé.

## Integração

Reel de prova de 28,70s com MediaPipe, auto-editor conservador,
legendas queimadas e áudio original. Demucs ficou fora pela licença
dos pesos; rembg ficou fora pela qualidade do recorte.

Relatório e arquivos do teste ficaram no workspace do Levy, em
`workspace/goals/local-ai-video-editing-kit-test/files/kit-local-edicao-ia-teste/`.
