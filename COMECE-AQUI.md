# Comece aqui — guia para quem nunca usou

Esta é a Biblioteca de Skills do Levy: métodos prontos para usar com
inteligência artificial. Você não precisa saber programar e não
precisa de conta no GitHub para ler e baixar.

## 1. Abra a biblioteca

Entre neste endereço:

https://github.com/LevyOliveirabr/biblioteca-de-skills

Você está só visitando: pode ler e baixar tudo, mas não altera nada
do Levy. É como olhar uma prateleira sem tirar os livros do lugar.

## 2. Entenda o que tem aqui

- `README.md` — a lista de todas as skills e o que cada uma faz.
- `skills/` — uma pasta para cada skill.
- Dentro de cada skill:
  - `MANUAL.md` — explicação simples: o que faz, para que serve e o
    que precisa. **Comece por ele.**
  - `PROMPT-PARA-OUTRA-IA.md` — o texto pronto para colar no
    ChatGPT, Claude, Gemini ou outra IA.
  - `SKILL.md` — as instruções completas do método, para a IA seguir.
- `fontes/` — de onde cada skill nasceu e como foi testada.
- `MANUAL-GERAL.md` — como a biblioteca funciona e como instalar uma
  skill em outra IA.

## 3. Escolha uma skill

Hoje são 10 skills aprovadas. Atenção: aprovada não é o mesmo que
testada — 7 foram testadas por completo, 1 foi testada em parte
(Padrão Universal) e 2 ainda não foram testadas (Comunicação
Estratégica e Ganchos que Param o Dedo). O detalhe está no
README.md.

1. **Vídeo com IA — Padrão** (`skills/video-com-ia-padrao`) — você
   manda um vídeo seu e a IA transforma o cenário mantendo seu rosto,
   gestos e voz.
2. **Pôster Vivo 3D** (`skills/poster-vivo-3d`) — foto de produto
   vira anúncio animado.
3. **Anúncio Animado com Minha Voz** (`skills/anuncio-animado-minha-voz`)
   — anúncio animado por código, narrado com voz clonada.
4. **Vox Explainer** (`skills/vox-explainer`) — vídeo explicativo
   feito em código, cena a cena.
5. **Loop Honesto** (`skills/loop-honesto`) — roteiro curto que
   segura a atenção em 4 passos, sem clickbait.
6. **Modern Web Guidance** (`skills/modern-web-guidance`) — apoio
   para construir página ou espaço web de uso real do jeito moderno
   e acessível.
7. **Protocolo de Poda** (`skills/protocolo-de-poda`) — apoio para
   auditar instruções de IA e cortar regra velha e inchaço, sem
   apagar nada sem aprovação.
8. **Comunicação Estratégica** (`skills/comunicacao-estrategica-cnv-poder`)
   — preparar conversa difícil com comunicação não violenta e
   leitura de poder, sem manipulação.
9. **Ganchos que Param o Dedo** (`skills/ganchos-que-param-o-dedo`)
   — criar e testar gancho forte de anúncio e reel, com critério
   fechado antes de gastar.
10. **Padrão Universal de Vídeo com IA — SK07** (`skills/padrao-universal-video-ia`)
    — planejar qualquer vídeo com IA antes de gerar: 25 perguntas,
    cena mais difícil primeiro e aprovações por etapa.

Não tente usar todas de uma vez. Escolha a que resolve o que você
quer fazer agora.

## 4. O jeito mais fácil de usar (sem instalar nada)

1. Abra a pasta da skill escolhida.
2. Abra o arquivo `PROMPT-PARA-OUTRA-IA.md`.
3. Clique no botão de copiar do GitHub (ícone de duas folhas) ou
   selecione todo o texto e copie.
4. Abra o ChatGPT, Claude ou Gemini.
5. Cole o texto e, logo depois, escreva o seu pedido. Exemplo:

> [cole aqui o texto do PROMPT-PARA-OUTRA-IA.md]
>
> Agora me guie passo a passo, como se eu não soubesse nada. Quero
> fazer [diga o que você quer]. Faça uma pergunta de cada vez e só
> avance quando eu responder.

6. Responda às perguntas da IA e mande os arquivos que ela pedir
   (foto, vídeo ou texto).

Pronto: a IA passa a seguir o método da skill e te guia no processo.

## 5. Se quiser baixar tudo para o seu computador

1. Na página principal da biblioteca, clique no botão verde
   **Code**.
2. Clique em **Download ZIP**.
3. Abra o arquivo baixado e descompacte.
4. Dentro da pasta, abra `README.md` e depois o `MANUAL.md` da skill
   que você quer.

Você não precisa de conta no GitHub para baixar.

## 6. Instalar no Claude (para a skill ficar salva na sua conta)

Faça no computador, uma skill de cada vez:

1. Baixe a biblioteca pelo botão verde **Code → Download ZIP** e
   descompacte.
2. Abra a pasta `skills` e escolha a pasta da skill, por exemplo
   `poster-vivo-3d`. Não renomeie a pasta.
3. Compacte **a pasta inteira** em ZIP:
   - Windows: botão direito na pasta → **Enviar para → Pasta
     compactada**.
   - Mac: clique com Control na pasta → **Comprimir**.
   - Não compacte só os arquivos soltos de dentro; o ZIP precisa
     conter a pasta da skill, com o `SKILL.md` dentro dela.
4. Entre em claude.ai e, se aparecer a opção, ligue **Configurações
   → Capacidades → Execução de código e criação de arquivos**.
5. Abra **Personalizar → Habilidades** (em inglês, **Customize →
   Skills**).
6. Clique em **+**, depois em **Criar habilidade** e escolha
   **Fazer upload de uma habilidade**.
7. Selecione o ZIP da skill e confira se ela aparece na lista,
   ligada.
8. Abra uma conversa nova e peça algo que use a skill, por exemplo:
   "Use a skill poster-vivo-3d e me guie como iniciante."
9. Repita para as outras skills, um ZIP por vez.

Se o upload der erro, confira nesta ordem: o ZIP contém a pasta (e
não arquivos soltos), o nome da pasta não foi alterado e o arquivo
`SKILL.md` está dentro dela.

## 7. Usar no Muse (sem instalar)

No Muse não precisa instalar ZIP. O caminho é colar o método na
conversa:

1. Abra uma conversa nova no Muse.
2. Cole o link da biblioteca e peça:
   "Abra esta biblioteca, leia o COMECE-AQUI e o MANUAL da skill
   [nome da skill] e me guie passo a passo como iniciante, uma
   pergunta de cada vez: https://github.com/LevyOliveirabr/biblioteca-de-skills"
3. Se o Muse não conseguir abrir o link, copie o texto do arquivo
   `PROMPT-PARA-OUTRA-IA.md` da skill e cole na conversa, como no
   passo 4 deste guia.
4. Mande a foto, o vídeo ou o texto que ele pedir e siga as
   perguntas.

## 8. Onde estão as instruções de cada skill

Para cada skill são sempre os mesmos três arquivos, dentro da pasta
dela em `skills/`:

- `MANUAL.md` — explicação para você, em linguagem simples.
- `PROMPT-PARA-OUTRA-IA.md` — texto pronto para colar em qualquer IA.
- `SKILL.md` — instruções completas que a IA segue (é o arquivo que
  o Claude usa na instalação).

Links diretos dos manuais:

- Vídeo com IA — Padrão:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/video-com-ia-padrao/MANUAL.md
- Pôster Vivo 3D:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/poster-vivo-3d/MANUAL.md
- Anúncio Animado com Minha Voz:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/anuncio-animado-minha-voz/MANUAL.md
- Vox Explainer:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/vox-explainer/MANUAL.md
- Loop Honesto:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/loop-honesto/MANUAL.md
- Modern Web Guidance:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/modern-web-guidance/MANUAL.md
- Protocolo de Poda:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/protocolo-de-poda/MANUAL.md
- Comunicação Estratégica:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/comunicacao-estrategica-cnv-poder/MANUAL.md
- Ganchos que Param o Dedo:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/ganchos-que-param-o-dedo/MANUAL.md
- Padrão Universal de Vídeo com IA:
  https://github.com/LevyOliveirabr/biblioteca-de-skills/blob/main/skills/padrao-universal-video-ia/MANUAL.md

## 9. Regras simples

- Você pode ler, baixar e usar as skills. Não consegue alterar a
  biblioteca do Levy — e não precisa.
- Algumas skills precisam de ferramentas ou contas próprias (por
  exemplo, Google Flow ou ElevenLabs). O `MANUAL.md` de cada uma diz
  o que precisa e quanto custou no teste.
- Se a IA disser que fez algo, confira o resultado antes de postar
  ou pagar qualquer coisa.
- Travou em alguma parte? Volte ao `MANUAL.md` da skill e leia a
  parte de limitações. Se ainda travar, pergunte ao Levy mostrando em
  qual passo parou.
