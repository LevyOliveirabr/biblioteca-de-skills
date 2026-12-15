# Guia da voz clonada — Levy como autoridade do Comandante de IA

A ideia é simples e dá certo: **você entra com a voz (e, se quiser, o rosto),
eu entro com o motion design no Remotion em volta.** O template já está pronto
para receber o seu áudio: troco o arquivo de narração, rodo um comando de
mixagem e o vídeo sai com a sua voz, música por baixo e as animações
sincronizadas com as cenas.

Você tem dois caminhos — pode fazer os dois e comparar:

- **Caminho A (mais rápido para testar):** grave você mesmo lendo o roteiro
  no celular e me mande o áudio. Zero clone, voz 100% sua.
- **Caminho B (escala):** clone sua voz no ElevenLabs uma vez e gere a
  narração de qualquer roteiro novo colando o texto — sem gravar de novo
  a cada profissão. Opcional: avatar no HeyGen falando, em janela no vídeo.

---

## 1. Criar o clone no ElevenLabs (Instant Voice Clone)

No ElevenLabs: **Voices → Add a new voice → Instant Voice Clone** (os nomes
dos botões podem variar um pouco conforme a versão da interface). Ele pede
uma gravação sua de cerca de 1 a 2 minutos. Grave lendo o texto abaixo.

### Dicas de gravação (fazem diferença no clone)

- Ambiente **silencioso**, sem ventilador, TV ou rua ao fundo. Quarto com
  cortina/roupa ajuda a matar o eco.
- Celular ou microfone **a um palmo da boca**, um pouco de lado (não direto
  no fluxo do ar, para não estourar os "p" e "b").
- Fale no seu **tom natural de autoridade** — o mesmo que você quer nos
  anúncios. Nem sussurrando, nem gritando, sem pressa.
- **Sem música, sem efeito, sem outra pessoa** falando junto.
- Se errar uma palavra, **continue** — ou regrave do início. Não cole pedaços.
- Grave em um arquivo só (MP3, WAV ou M4A) e suba esse arquivo no clone.

### Texto para gravar (1 a 2 minutos, leia com calma)

> Fala, pessoal. Eu sou o Levy, e eu criei o Comandante de IA para uma coisa
> muito simples: ensinar você a mandar na inteligência artificial, em vez de
> competir com ela. Porque a verdade é a seguinte: a IA não vai tirar o seu
> trabalho. Quem vai sair na frente é quem souber delegar para ela.
>
> Pensa comigo. Quantas horas da sua semana vão embora em tarefa repetitiva?
> Resumir documento, organizar planilha, rascunhar e-mail, montar relatório,
> revisar texto... Isso tudo a IA faz em minutos, se você souber pedir do
> jeito certo. E é exatamente isso que a gente treina aqui, na prática, com
> exemplos de verdade, da sua profissão.
>
> Contador, médico, professor, jornalista, assistente de licitação... Não
> importa a sua área. O método é o mesmo: comandar, automatizar e, quando
> fizer sentido, criar agentes que trabalham por você.
>
> Eu não estou aqui para prometer milagre. Estou aqui para te mostrar o
> caminho, passo a passo, em português claro, sem enrolação. Comece pela
> trilha gratuita de sete dias. Um passo por dia, direto ao ponto. No final
> da semana, você vai olhar para a IA de outro jeito: não como uma ameaça,
> mas como a melhor funcionária que você já teve.
>
> Não compete com a IA. Comanda ela. Te vejo na trilha.

Depois de criar o clone, gere um teste curto e ouça: se soar rápido ou
robótico demais, ajuste a velocidade/estabilidade nas configurações da voz
antes de gerar os roteiros abaixo — e me conte o que achou.

---

## 2. Roteiros prontos para colar no ElevenLabs

Cole **exatamente** estes textos (números já por extenso, pausas marcadas pela
pontuação). Gere um MP3 para cada um. Eles foram escritos para a versão
alongada de 20 segundos, em velocidade natural.

### Contador

```
Contador... o fechamento do mês está tomando as suas noites? Delegue para a IA: resumir documentos, organizar dados em planilha e rascunhar e-mails para os clientes. Não compete com a IA. Comanda ela. Comece agora pela trilha gratuita de sete dias. O link está na bio.
```

### Assistente de licitação

```
Assistente de licitação... editais enormes para ler, página por página? Delegue para a IA: resumir o edital, extrair prazos e exigências e montar a lista de documentos. Não compete com a IA. Comanda ela. Comece agora pela trilha gratuita de sete dias. O link está na bio.
```

Se a sua voz clonada falar mais devagar e o áudio passar de ~19 segundos,
não acelere no ElevenLabs: me mande assim mesmo que eu alongo o template
(a duração das cenas é configurável).

---

## 3. O que você me manda de volta

1. **O MP3 da narração** gerado no ElevenLabs (um por roteiro) — ou a sua
   gravação direta no celular, se preferir o Caminho A.
2. **Opcional — vídeo do avatar no HeyGen:** gere o avatar falando o mesmo
   roteiro, em formato **vertical**, rosto centralizado e fundo limpo, e me
   mande o MP4. Ele entra numa janela circular no canto inferior direito do
   vídeo, por cima das animações. Para a boca sincronizar com a voz, o ideal
   é o avatar ser gerado a partir do mesmo áudio do ElevenLabs (ou ter a
   mesma duração da narração).

## 4. O que eu faço com isso

1. Coloco sua narração no lugar da voz sintética de teste e rodo a mixagem
   (um comando: `scripts/mixar-audio.sh` no projeto) — sua voz em primeiro
   plano, trilha original baixa por baixo, fades no início e no fim.
2. Se vier o avatar, ativo a janela picture-in-picture no template Remotion
   (prop `avatarVideo`) e re-renderizo.
3. Confiro duração, volume e os frames de cada cena, e te devolvo o vídeo
   pronto para você aprovar antes de qualquer publicação.

---

## Nota sobre anúncios

Nos anúncios, quando a plataforma (Meta/Instagram) perguntar se o conteúdo
foi gerado ou alterado por IA, **declare que sim** — é a sua própria voz e o
seu próprio avatar clonados, com o seu consentimento, mas a declaração é
exigida mesmo assim e evita problema com a conta de anúncios.
