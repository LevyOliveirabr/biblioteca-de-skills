# Manual — Anúncio Animado com Minha Voz (Remotion)

## O que faz

Cria anúncio animado vertical por código, com a sua voz clonada
narrando e, se quiser, seu avatar numa janelinha circular. Você entra
com a voz, a IA monta o motion em volta.

O formato aprovado: 4 cenas (gancho → tarefas para delegar → slogan →
CTA), identidade navy/cyan do Comandante de IA, trilha original e
variações por profissão trocando só um arquivo de textos.

## Para que serve

- Produzir os anúncios por profissão em volume, sem gravar um por um.
- Testar gancho e texto rápido: mudou o JSON, renderizou, comparou.
- Manter sua voz como autoridade da marca mesmo nos anúncios gerados.

## Como trabalhar com ela

- Execução acontece na conversa **"Anúncio Animado com Minha Voz —
  Remotion"**. Peça a profissão e o gancho, ou aprove os roteiros
  prontos no guia de voz.
- Grave 1–2 minutos de áudio limpo seguindo
  `references/voz-clonada-guia.md` e crie o clone no ElevenLabs.
- Mande o MP3 da narração: a troca no vídeo é um comando só. Se a
  narração ficar longa, alongamos o template — sua voz nunca é
  acelerada.
- Avatar no HeyGen é opcional e entra como janela circular.

## O que precisa

- **ElevenLabs** (você já paga): clone de voz e narrações.
- **HeyGen** (o "Reigen" que você mencionou; grafia a confirmar):
  avatar opcional.
- Remotion + Rough.js rodando localmente: custo zero de render.
- Link de captura da trilha gratuita no ar para o CTA "link na bio"
  funcionar de verdade.

## Custos reais do teste (12–13/12/2026)

- Variantes contador e assistente de licitação, 12s e 20s, com
  narração placeholder e trilha original sintetizada.
- Render de ~47s por vídeo de 12s e ~84s no de 20s.
- **Custo: zero**, só computação local. A segunda variante saiu
  trocando só o JSON de textos.
- Aprovado por você em 13/12/2026: "Gostei muito".

## Limitações honestas

- A narração dos vídeos de teste ainda é sintética placeholder. Falta
  o MP3 da sua voz clonada para a mixagem final.
- Avatar testado só com vídeo provisório; lip-sync depende de gerar o
  avatar do mesmo áudio.
- Nada foi publicado e nada entrou no Meta Ads ainda.
- A promessa de economia de tokens do post original não foi provada
  no teste e não faz parte desta skill.
- Clone para volume e variações; nos vídeos principais, você gravando
  de verdade continua valendo mais. Declare conteúdo gerado por IA
  quando a plataforma pedir.

## Como instalar em outra IA

- **Claude**: compacte esta pasta em ZIP e envie em
  Personalizar > Skills (passo a passo no `MANUAL-GERAL.md`).
- **Claude Code**: copie a pasta para `~/.claude/skills/`; o template
  Remotion vai junto em `template/`.
- **ChatGPT / Gemini / outra IA**: cole o `PROMPT-PARA-OUTRA-IA.md`
  nas instruções do GPT, Gem ou Projeto.

Observação honesta: a skill é o método e o template. A outra IA
precisa rodar Node/Remotion para renderizar, ou entrega roteiros e
JSONs prontos para renderizar aqui.

## Origem

Nasceu do post do @0xCarrera no X (12/12/2026) listando 14
repositórios para transformar agente de IA em motion designer. Fonte
registrada em `fontes/0xcarrera-motion-design-codigo.md`.
