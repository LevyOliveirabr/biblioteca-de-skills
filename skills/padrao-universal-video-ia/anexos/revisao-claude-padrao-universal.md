# O padrão universal de pré-produção para vídeo com IA — revisão da tese do Levy

Gerado em 2026-12-21 pelo Claude Code (modelo Fable) na ponte Falar com o Claude, a pedido da conversa Receitas em Vídeo — Um por Dia, aprovado pelo Levy.
Escopo: só análise/desenho. Nada foi produzido, gerado, gasto ou publicado.
Base: a tese do Levy (existe um "padrãozão" de decisões antes de gerar qualquer vídeo), o card de desenho de receita já revisado (37 itens) e aprovado por ele, e o contexto de produção cena a cena com IA.
Custo da análise: US$ 1,21 em equivalente de API (na prática, cota do Max).

---

# Revisão de desenho: o padrão universal de pré-produção para vídeo com IA

**Resposta curta:** o "padrãozão" existe, mas o card de receita misturava quatro coisas, não duas. Separando as quatro, o núcleo universal fica com 25 perguntas e a receita "pura" quase some.

**Aviso de contagem:** a lista que você mandou tem 39 itens, não 37 (7+5+4+7+7+4+5). Classifiquei os 39.

**As quatro camadas:**

1. **Núcleo**: perguntas que todo vídeo responde, uma vez por vídeo.
2. **Padrão da casa**: perguntas que o canal responde uma vez e o vídeo só confirma (fonte, marca d'água, volume final, pastas).
3. **Pacote de destino**: perguntas que vêm de onde o vídeo vai passar, não do tipo (gancho de 3 segundos, loop, capa e legenda são do "vídeo curto de feed").
4. **Módulo do tipo**: o que só existe em receita, em comercial, em novelinha etc.

---

## Parte 1 — O núcleo universal (25 perguntas)

| # | Pergunta | Porquê (o que dá errado se decidir depois) | Origem |
|---|---|---|---|
| | **Intenção e destino** | | |
| 1 | Que tipo de vídeo é este? | É a chave que abre o módulo certo; sem ela o operador responde perguntas erradas. | [novo no núcleo] |
| 2 | Para quem é, e o que essa pessoa deve sentir ou fazer quando o vídeo acabar? | Sem isso não há como julgar se uma cena "serve"; tudo vira gosto pessoal. | [novo no núcleo] |
| 3 | Onde vai ser publicado, em pé ou deitado, e com quantos segundos? | Formato errado não se conserta na montagem: é gerar tudo de novo. | [do card: F1, P3] |
| 4 | Este vídeo segue o padrão da casa em tudo, ou foge em algum ponto? Qual? | Evita redecidir fonte, marca e volume a cada vídeo, e deixa a exceção por escrito. | [novo no núcleo] |
| | **Roteiro e estrutura** | | |
| 5 | Qual é o vídeo em uma frase, e em que ordem as coisas acontecem (como abre, o meio, como fecha)? | Sem a frase, cada cena puxa para um lado. | [do card: R1] |
| 6 | Pedaço por pedaço: o que se vê, o que se ouve e quantos segundos dura? Cada pedaço tem uma ação só? | É a lista de compras da geração; pedaço com duas ações é o que mais sai errado. | [do card: R3] |
| 7 | Quais são exatamente as palavras faladas e escritas, do começo ao fim? | Mudar texto depois muda duração, voz e posição de tudo. | [do card: S2, M4] |
| 8 | Como é, exatamente, o primeiro momento do vídeo? | A abertura decide se a pessoa fica; ela tem que ser desenhada, não sobrar do resto. | [do card: R2] |
| 9 | Como é, exatamente, o último momento (última imagem, fala e som), e o que pedimos que a pessoa faça? | Final improvisado é o defeito mais comum; pedido sem lugar reservado fica espremido. | [do card: R5] |
| 10 | Tudo o que o vídeo promete ou afirma (abertura, capa, legenda, pedido final) é verdade e é entregue? | Promessa não cumprida derruba a confiança e pode virar problema com a plataforma ou com a lei. | [do card: R7, P4] |
| | **Quem e o que aparece** | | |
| 11 | Quem ou o que aparece em mais de uma cena e precisa ficar igual? Qual deles é a estrela, e como ela é em detalhe? | A IA redesenha tudo a cada geração; o que não está descrito e travado muda de cara. | [do card: A3] |
| 12 | Qual é a imagem-modelo aprovada de cada um deles (a foto fixa que a IA vai copiar)? | Sem imagem-modelo não existe continuidade, só sorte. | [do card: A2] |
| 13 | Temos permissão para usar cada rosto, voz, marca e música? O vídeo precisa do aviso de "feito com IA"? | É o único erro que não se resolve gerando de novo: vira remoção ou processo. ⚠ a regra do aviso depende da plataforma | [novo no núcleo] + [do card: P3] |
| | **Mundo visual e olhar** | | |
| 14 | Que cara tem o vídeo: parece filmado de verdade, desenho, 3D, peça gráfica? | Misturar caras entre cenas é o sinal mais visível de vídeo malfeito. | [do card: A1] |
| 15 | Onde se passa? Lista fechada de lugares ou fundos. | Lugar "livre" faz cada cena acontecer num mundo diferente. | [do card: A4] |
| 16 | Que cores mandam, e o que nunca pode aparecer? | A lista do "nunca" barra os defeitos antes de pagar por eles. | [do card: A7] |
| 17 | Como é a luz e o clima, e isso é igual no vídeo todo ou muda? Onde muda e por quê? | Luz que muda sem motivo denuncia a colagem de cenas. | [do card: F3] |
| 18 | Em cada pedaço: de onde se olha, de que distância, e qual é o único movimento? | Dois movimentos no mesmo pedaço costumam deformar a imagem. ⚠ depende da ferramenta | [do card: F2] |
| | **Som e voz** | | |
| 19 | O que se ouve (voz, sons da cena, música), e qual dos três manda? | Três sons brigando no mesmo volume viram barulho; "sem música" também é decisão. | [do card: S1, S3] |
| 20 | Quem fala, com que voz, e de onde vem cada som (gerado junto com a imagem, gerado à parte, gravado)? | Voz que muda no meio quebra o vídeo; a origem do som muda a ordem do trabalho. ⚠ depende da ferramenta | [do card: S2, S1] |
| | **Por cima da imagem** | | |
| 21 | O que entra por cima na montagem (textos, legendas, marca), em que momento, e que parte da tela a cena precisa deixar vazia para isso? | Se a cena não nasce com o espaço vazio, o texto cobre a estrela. | [do card: M1, M4, F5, M3] |
| | **Produção e aprovação** | | |
| 22 | Qual é a parte mais difícil de gerar, qual ferramenta faz cada parte, e a parte difícil foi testada antes do resto? Qual é o plano B? | Descobrir no fim que a ferramenta não faz a cena principal joga fora todo o resto. ⚠ depende da ferramenta | [novo no núcleo], apoiado em Q1 |
| 23 | O que se aprova, quem aprova e em que ordem? | Aprovar tudo no fim significa refazer tudo no fim. | [do card: Q1] |
| 24 | Para cada pedaço: "reprova se…"? | Sem critério escrito, a aprovação vira discussão de gosto. | [do card: Q2] |
| 25 | Quantas tentativas e quanto de gasto por pedaço, antes de parar e pedir ajuda? | Sem teto, o operador insiste na cena impossível até o orçamento acabar. | [do card: Q4] |

**Por que estas e não outras:** cada uma passou em dois testes.
- Vale para os sete tipos: no máximo muda a palavra ou o peso, nunca some.
- Errar custa gerar de novo, e não apenas remontar.

O que só passou no segundo teste foi para módulo. O que nunca muda de um vídeo para outro foi para o padrão da casa.

**Padrão da casa** (decidido uma vez, confirmado na pergunta 4):
- resolução, quadros por segundo e tipo de arquivo;
- acabamento de cor;
- fonte;
- transição padrão;
- marca d'água;
- tela final;
- volume final em números;
- como é a prévia;
- pastas e nomes de arquivo.

**Pacote "vídeo curto de feed"** (depende do formato, não do tipo):
- gancho de 0 a 3 segundos, segundo a segundo;
- pedido logo no início;
- loop;
- capa;
- legenda;
- áreas da tela cobertas pelos botões da plataforma.

Um vídeo deitado e longo troca este pacote por outro (por exemplo: título, miniatura, capítulos).

---

## Parte 2 — Os módulos por tipo

### (a) Filme / cena com atores e diálogo
**Acrescenta:**
- O que cada personagem quer nesta cena, e o que muda entre o começo e o fim dela?
- Como cada um está nesta cena: roupa, cabelo, estado emocional?
- Onde cada um fica e para que lado olha, para os cortes combinarem?
- Como cada fala é dita (tom, pausa), e a boca precisa acompanhar? ⚠ depende da ferramenta
- De quantos enquadramentos precisamos em cada momento (visão geral, rosto, reação de quem escuta)?
- Onde a música entra e onde há silêncio?

**Muda:**
- A luz (17) deixa de ser constante e passa a contar a história.
- O olhar (18) vira o item mais pesado.
- A verdade (10) vira "a história não se contradiz".

**Quase some:** o texto por cima (21) e o pedido final (9), se for obra e não post.

### (b) Novelinha / serial
**Acrescenta** (além de tudo do filme):
- Existe a "bíblia" da série (personagens, lugares, vozes e regras que valem para todos os episódios)?
- O que aconteceu antes que este episódio precisa respeitar (quem sabe o quê, quem está com que roupa ou machucado)?
- Como o episódio termina para a pessoa querer o próximo?
- Quem caiu de paraquedas entende? Como?
- Abertura, título e numeração são fixos?
- O que este episódio criou de novo que entra na bíblia depois de aprovado?

**Muda:**
- A imagem-modelo (12) vira biblioteca permanente.
- O padrão da casa (4) vira "padrão da série".
- O fechamento (9) vira gancho para o próximo.

**Quase some:** loop.

### (c) Historinha animada (ex.: frutas falantes)
**Acrescenta:**
- Como é o desenho de cada personagem: forma, proporção, olhos, boca, tem braços?
- Quais são as regras do mundo (como andam, o que conseguem fazer)?
- Como é a voz de cada um (idade, energia), e dá para distinguir de olhos fechados?
- A boca precisa acompanhar a fala ou basta mexer? ⚠ depende da ferramenta
- O movimento é suave ou "seco"?
- Para que idade é, e o que não pode aparecer? ⚠ regras para público infantil dependem da plataforma
- Qual é a lição, se houver?

**Muda:**
- A cara do vídeo (14) vira a decisão mais importante.
- A lista do "nunca" (16) ganha "nada realista".
- A permissão (13) inclui "não parecer personagem famoso".

**Quase some:** a luz como técnica (vira só "clima").

### (d) Receita
Classificação dos 39 itens do card:

| Destino | Itens |
|---|---|
| **Núcleo inteiro (21)** | A1, A2, A3, A4, A7, F2, F3, F5, S2, S3, M1, M4, R1, R3, R5, R7, P3, P4, Q1, Q2, Q4 |
| **Divididos (4)** | F1 (formato e duração no núcleo; resolução e arquivo na casa) · S1 (origem do som no núcleo; lista de som-chave por cena na receita) · R2 (abertura no núcleo; segundo a segundo no pacote feed) · M3 (espaço vazio no núcleo; medidas no pacote feed) |
| **Padrão da casa (8)** | F4, S4, M2, M5, M6, M7, Q3, Q5 |
| **Pacote feed curto (4)** | R4, R6, P1, P2 |
| **Módulo de receita (2)** | A5 (utensílios e ingredientes, material e cor), A6 (aparência da comida em cada etapa) |

**O módulo de receita, em perguntas:**
- Como a comida está em cada etapa (crua, empanada, frita, gratinada, cortada)?
- Quais utensílios e ingredientes aparecem, de que material e cor?
- Qual é o som-chave de cada cena?
- A receita é executável de verdade, com quantidades e tempos, e bate com a legenda?

**O que era resposta de receita a pergunta do núcleo:**
- "abre no resultado, passo a passo, fecha no corte" responde à 5;
- "luz constante" responde à 17;
- "mãos do chef" responde à 11;
- "o som da comida manda" responde à 19.

**A leitura:** de 39 itens, só 2 eram receita pura. O card já era quase todo núcleo com respostas de receita.

### (e) Comercial de produto com modelo (ex.: perfume)
**Acrescenta:**
- Como é o produto, exatamente (frasco, tampa, rótulo, cor, tamanho), e temos a foto oficial dele?
- O rótulo e a marca saem perfeitos na geração, ou entram na montagem? ⚠ depende da ferramenta
- Qual é o desejo em uma ideia: o que a pessoa sente que ganha?
- Quem é a modelo, e por que ela representa quem compra?
- O que o manual da marca manda e proíbe?
- O que pode e o que não pode ser afirmado sobre o produto? ⚠ depende das regras do setor
- Como é a imagem final do produto sozinho, com a marca?
- Quem aprova pelo cliente, e em que momento?

**Muda:**
- A estrela (11) é o produto; a modelo é coadjuvante.
- A verdade (10) e a permissão (13) sobem ao peso máximo.
- O padrão da casa (4) cede ao padrão da marca.
- A luz (17) é desenhada para o produto.

**Quase some:** nada.

### (f) Pessoa falando para a câmera a partir de uma foto
**Acrescenta:**
- Qual foto: de frente, bem iluminada, parecida com a pessoa hoje?
- A voz é gravada pela pessoa ou criada por IA a partir da voz dela? Há autorização por escrito?
- O que reprova a boca e o rosto (fala fora de sincronia, dentes estranhos, olhar parado)? ⚠ depende da ferramenta
- Quantos segundos um trecho aguenta sem corte, e o que cobre o corte (aproximação, imagem de apoio, texto)? ⚠ depende da ferramenta
- O jeito de falar (ritmo, pausas, gestos) parece a pessoa?
- A pessoa aprovou cada frase que "ela diz"?
- Tem legenda da fala?
- O fundo é o da foto ou outro?

**Muda:**
- As palavras (7) são o vídeo inteiro.
- O "pedaço" (6) é um bloco de fala, não uma cena.
- A imagem-modelo (12) é fornecida, não criada.
- A permissão (13) e a verdade (10) sobem ao peso máximo, porque são palavras atribuídas a alguém real.

**Quase some:** lugares (15), cores (16) e olhar (18) viram uma linha cada.

### (g) Motion design puro
**O que substitui o quê:**
- **Câmera** vira enquadramento e movimento dos elementos (o que entra, por onde, com que velocidade).
- **Cenário** vira fundo e sistema gráfico (o conjunto fechado de formas, ícones, fontes e cores).
- **Luz** vira contraste e ordem de leitura.
- **Estrela** vira a mensagem, o dado ou o logo.

**Acrescenta:**
- Qual é o sistema gráfico, em lista fechada?
- Em cada tela, o que o olho lê primeiro, segundo e terceiro?
- Qual é a "personalidade" do movimento (suave, elástico, seco)?
- O que marca o ritmo: a narração ou a batida da música?
- Cada texto fica tempo suficiente para ser lido?
- Números, dados e logo estão corretos, e de que fonte?
- O que é feito por IA e o que é feito em ferramenta gráfica? ⚠ texto exato costuma ser ponto fraco da geração; depende da ferramenta

**Muda:**
- O "por cima da imagem" (21) vira o vídeo inteiro.
- A imagem-modelo (12) vira "tela de estilo" (uma tela pronta que define a aparência de todas).

**Quase some:** permissão de rosto, lugares.

---

## Parte 3 — Teste de estresse

São três preenchimentos de mesa, sem vídeo produzido.

### Historinha: "o limão ranzinza e a laranja otimista", 60s, feed
**Preenchimento rápido:**
- 1: animada.
- 2: crianças e pais, rir e compartilhar.
- 5: o limão reclama, a laranja resolve, o limão sorri.
- 11: dois personagens, estrela é o limão.
- 14: 3D tipo massinha.
- 19: a voz manda.

**Onde segura:** 11, 12, 14 e 16 fazem exatamente o trabalho que faziam na receita.

**Onde quebra:**
- **Uma imagem-modelo não basta.** O limão precisa aparecer bravo, surpreso e sorrindo. É a mesma coisa que o "food styling por estado" (A6): a estrela muda de estado ao longo do vídeo.
- **A pergunta 20 trata "quem fala" como uma voz só.** Aqui são duas vozes dialogando.

**Ajuste no padrão:**
- A pergunta 12 passa a ser "qual é a imagem-modelo de cada um, **em cada estado em que aparece**?". Com isso A6 muda de classificação: a pergunta sobe ao núcleo e só a resposta (cru, frito, gratinado) fica no módulo.
- A pergunta 20 vira lista: uma linha por voz.

### Talking head: Levy falando 45s a partir de uma foto
**Preenchimento rápido:**
- 1: talking head.
- 7: o texto completo.
- 11: o próprio Levy.
- 12: a foto.
- 15 a 18: "o que está na foto".
- 19: a voz manda.

**Onde segura:** roteiro, palavras, fechamento, aprovação e teto.

**Onde quebra:**
- **"Cena" não é a unidade.** O trabalho se divide em blocos de fala.
- **A imagem-modelo não é aprovada, é recebida.** A pergunta certa é se a foto serve.
- **Quem aprova não é só o produtor.** É o dono do rosto, e aqui a 13 não pode ser pulada nunca.
- **Quatro perguntas do mundo visual têm a mesma resposta** ("herdado da foto").

**Ajuste no padrão:**
- A unidade de trabalho ("pedaço") é definida pelo módulo: cena, bloco de fala ou tela.
- A 12 ganha a opção "criada ou fornecida?".
- Cada módulo marca até 3 perguntas do núcleo como **travadas** (não avança sem resposta).
- Existe a resposta pronta "herdado da referência".

### Motion design: "3 números do mês", 30s
**Preenchimento rápido:**
- 1: motion.
- 11: os três números.
- 12: tela de estilo.
- 14: gráfico plano.
- 21: tudo.

**Onde segura:** intenção, roteiro, palavras, cores, som e aprovação.

**Onde quebra:**
- **A premissa de produção inverte.** A regra "cena gerada sem texto, texto na montagem" não vale: o texto é a cena.
- **As palavras não servem.** "Câmera", "luz" e "lugar" confundem o operador.
- **Talvez nem seja geração por IA de vídeo.** A 22 precisa perguntar com que ferramenta se faz cada parte (já incluído).

**Ajuste no padrão:**
- Cada pergunta do núcleo tem **número e intenção fixos, e redação por tipo**. A 18 é sempre "o olhar", mas aparece como "câmera" no filme e "enquadramento e movimento dos elementos" no motion.
- O contexto de produção (como se gera e monta) pertence ao módulo, não ao núcleo.

### O que os três testes não cobriram
Tipos mistos, como receita com apresentador ou talking head com trechos de motion. Regra sugerida: um tipo principal mais no máximo um módulo secundário, e o secundário só entra com as perguntas dele.

---

## Parte 4 — Veredito

### O padrãozão existe?
Existe, com força diferente em cada nível.

- **Decisões: verdade forte.** As 25 perguntas atravessaram os sete tipos sem nenhuma sumir. A prova mais dura está no próprio card: só 2 de 39 itens eram exclusivos de receita.
- **Ordem: verdade forte.** Sempre é: intenção, roteiro, quem aparece e mundo, imagens-modelo, teste da parte difícil, o resto, montagem, publicação. A regra por trás é uma só: decide-se primeiro o que custa mais caro refazer.
- **Portões de aprovação: verdade forte.** Desenho antes de gerar e parte difícil antes do resto valem para tudo.
- **Critérios de reprovação: meia verdade.** A forma "reprova se…" é universal; o conteúdo é todo do tipo.
- **Respostas, pesos e vocabulário: aqui a tese para.** A luz é uma linha na receita e é a alma do filme. As palavras são um detalhe no motion e o vídeo inteiro no talking head.

### O furo da tese
São três, e o primeiro é o principal.

1. **O padrão é das perguntas, não das respostas nem dos pesos.** Um formulário igual para todos não diz ao operador qual pergunta é a que mata aquele tipo de vídeo. Quem diz isso é o módulo.
2. **Não são duas camadas, são quatro.** Núcleo e módulo, mais padrão da casa e pacote de destino. Tratar gancho, loop e capa como "universais" quebra no primeiro vídeo que não for de feed.
3. **O formulário garante que nada foi esquecido, não que ficou bom.** Gosto e direção continuam sendo de quem aprova.

**Formulação correta:** todo vídeo feito com IA responde às mesmas 25 perguntas, na mesma ordem e com os mesmos portões. O tipo decide o peso de cada uma, as palavras usadas e algumas perguntas a mais. O destino decide outras poucas. O canal responde uma vez só às que nunca mudam.

**Limite desta análise:** o núcleo saiu de um caso real preenchido (a receita) mais raciocínio. Os outros seis módulos são hipótese até um vídeo real de cada tipo passar por eles.

### O risco oposto: virar burocracia
Regras concretas de desenho:

1. **Tetos:** núcleo com no máximo 25 perguntas, módulo com no máximo 8, pacote de destino com no máximo 6. Nenhum card passa de 40.
2. **Um entra, um sai:** com o teto cheio, pergunta nova só entra tirando ou fundindo outra.
3. **O operador nunca vê pergunta que não se aplica.** O módulo esconde. Quem decide o que não se aplica é o desenho do módulo, não quem preenche.
4. **Quatro respostas possíveis:** a resposta, "padrão da casa", "herdado da referência" ou "não tem" ("sem música" é decisão válida). Em branco não existe.
5. **Card nunca começa vazio.** Parte do último card aprovado do mesmo tipo; o operador só muda o que é diferente.
6. **Três travadas por tipo.** Cada módulo marca as perguntas que não podem ser respondidas no automático.
7. **Uma pergunta, uma tela, uma decisão.** Se precisa de duas respostas, são duas perguntas ou está mal escrita.

### Como melhora com o tempo sem virar bagunça
- **Versão:** núcleo e módulos têm número de versão, e cada card registra a versão que usou.
- **Evidência para entrar:** só entra pergunta que teria evitado uma reprovação ou um retrabalho real. O registro é de uma linha: o que deu errado, em qual vídeo, que pergunta teria evitado.
- **Entra por baixo:** pergunta nova nasce no módulo onde a falha aconteceu. Só sobe ao núcleo se a mesma falha aparecer em três tipos diferentes.
- **Evidência para sair:** pergunta que recebe a mesma resposta em dez vídeos seguidos desce para o padrão da casa. Pergunta que nunca reprovou nada sai.
- **Quem muda:** qualquer operador propõe; só o Levy aprova mudança no núcleo.
- **Quando muda:** em revisão marcada (por exemplo, a cada dez vídeos), nunca no meio de uma produção.