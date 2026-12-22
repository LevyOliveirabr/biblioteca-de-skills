# Revisão profunda do card de desenho — vídeos de receita do Levy

Gerado em 2026-12-21 pelo Claude Code (modelo Fable) na ponte Falar com o Claude, a pedido da conversa Receitas em Vídeo — Um por Dia, aprovado pelo Levy.
Escopo: só revisão/análise. Nada foi produzido, gerado, gasto ou publicado.
Base usada: os 8 itens do card atual, o padrão fechado do canal (mãos do chef, cozinha do polpetone, marca na montagem, narração de narrador — clone rejeitado nas receitas), o gancho 006 aprovado e o plano de cenas do filé à parmegiana.
Custo da análise: US$ 1,43 em equivalente de API (na prática, cota do Max).

---

# Revisão do card de desenho: filé à parmegiana na airfryer

O card atual decide o visual, mas não decide como se opera nem como se aprova. Proponho passar de 8 para 37 itens, em 7 grupos: as 6 áreas que você pediu e um grupo de produção e aprovação.

Nada foi gerado, gasto ou publicado. Não tive acesso ao vídeo do polpetone nem à versão do Seedance em uso, então os pontos que dependem disso estão marcados com ⚠.

## 1. Checklist revisado do card de desenho

### Direção de arte

| # | Item | Status | O que é | Por que se decide antes |
|---|---|---|---|---|
| A1 | Grau de realismo | [mantido] | Realista fotográfico, sem estilização. | Muda o prompt de todas as cenas; trocar depois é regerar tudo. |
| A2 | Referências-âncora | [ajustado] | Stills fixos de cozinha, mãos e prato, mais o último frame só dentro do mesmo setup. | Só o último frame acumula deriva e não cobre troca de setup. |
| A3 | Mãos do chef | [ajustado] | Avental, sem anel ou relógio, mais mão dominante, unhas, manga e tom de pele. | Mão é onde a IA mais erra e onde o espectador mais nota. |
| A4 | Cenário por setup | [ajustado] | Lista fechada de setups (bancada, airfryer, mesa escura) e qual cena usa qual. | Define onde a continuidade por frame vale e onde se parte de um still. |
| A5 | Objetos de cena | [novo] | Lista fechada de utensílios e equipamento, com material e cor. | Objeto que muda de cena para cena denuncia a IA. |
| A6 | Food styling por estado | [novo] | Aparência da comida em cada etapa (quantidade, espessura, cor, ponto). | É o critério de aprovação da comida; sem isso a aprovação vira gosto. |
| A7 | Paleta e lista negativa | [novo] | Cores dominantes e o que nunca aparece (marca, texto, rosto, mão extra). | Entra no prompt negativo e na checagem de toda cena. |

### Direção de fotografia

| # | Item | Status | O que é | Por que se decide antes |
|---|---|---|---|---|
| F1 | Formato técnico | [novo] | Resolução, fps, duração de clipe gerado, codec de entrega. | Misturar fps ou resolução entre cenas só aparece na montagem. |
| F2 | Câmera por cena | [ajustado] | Ângulo, distância e o único movimento de cada cena. | "45° e close final" não diz o que fazer nas outras 9 cenas. |
| F3 | Iluminação | [mantido] | Dia, fim de tarde, janela à esquerda, constante no vídeo todo. | Direção de luz errada quebra a continuidade com o polpetone. |
| F4 | Grade de cor e acabamento | [novo] | Correção única na montagem, mais grão para unificar os clipes. | Sem grade definida, cada clipe sai com um branco diferente. |
| F5 | Composição e zona livre | [novo] | Onde a comida fica no quadro e onde sobra área para texto. | A cena precisa nascer com espaço para o texto. |

### Direção de som

| # | Item | Status | O que é | Por que se decide antes |
|---|---|---|---|---|
| S1 | Origem e lista do ASMR | [ajustado] | De onde vem cada som (áudio do modelo ou foley) e o som-chave de cada cena. | Define se o áudio é gerado junto ou montado depois, e o custo disso. |
| S2 | Narração | [ajustado] | Voz de narrador, texto fechado, tempo de entrada e de saída. | O tempo da fala define a duração do gancho e do fechamento. |
| S3 | Música | [novo] | Tem ou não tem. | Música muda o mix inteiro e a licença de publicação. |
| S4 | Mix e loudness | [novo] | Níveis de narração, ASMR, ambiente e master. | Sem número, cada vídeo do canal sai com volume diferente. |

### Motion design

| # | Item | Status | O que é | Por que se decide antes |
|---|---|---|---|---|
| M1 | Escopo do motion | [novo] | Se existe e até onde vai. | Decide se a montagem é só corte ou tem camada gráfica. |
| M2 | Tipografia | [novo] | Fontes, pesos, tamanhos, cor, contorno. | Vira o padrão do canal; precisa do arquivo de fonte para o ffmpeg. |
| M3 | Zonas seguras de texto | [novo] | Caixa do quadro onde texto pode ficar sem a interface cobrir. | Texto coberto pelo botão de curtir só se descobre depois de postar. |
| M4 | Lista de textos na tela | [novo] | Cada texto, com posição, entrada e saída. | É roteiro: o que se escreve muda o que a cena precisa mostrar. |
| M5 | Transições | [novo] | Tipo de corte entre cenas e na volta do gancho. | Transição com efeito pede sobra de frames no clipe gerado. |
| M6 | Marca d'água | [novo no card] | Posição exata, tamanho e opacidade do @ (padrão do canal). | "Canto inferior direito" cai embaixo da interface do app. |
| M7 | Tela final | [novo] | O que está na tela nos últimos segundos. | Define se o final precisa de um clipe a mais. |

### Roteiro e estrutura

| # | Item | Status | O que é | Por que se decide antes |
|---|---|---|---|---|
| R1 | Estrutura | [mantido] | Abre no resultado, passo a passo, fecha no corte mais CTA. | É a espinha da decupagem. |
| R2 | Gancho 0–3 s | [novo] | Frame, texto, som e narração, segundo a segundo. | A cena final tem que ser gerada com o tempo do gancho. |
| R3 | Decupagem com tempos | [ajustado] | Cena a cena, com duração, subplanos e minutagem. | Cena com duas ações num clipe só é a que mais reprova. |
| R4 | CTA de início | [novo] | Se há chamada nos primeiros segundos e qual. | Compete com o gancho se for mal colocada. |
| R5 | Final exato | [ajustado] | Imagem, fala e texto do fechamento, com tempos. | "Fecha no corte + CTA" não diz o que está na tela. |
| R6 | Loop | [novo] | Como o último frame e o último som encostam no primeiro. | Fade para preto ou cartela final matam o replay. |
| R7 | Veracidade da receita | [novo] | O que o vídeo mostra é executável e bate com a legenda. | Vídeo de IA que mostra algo impossível derruba a confiança. |

### Publicação

| # | Item | Status | O que é | Por que se decide antes |
|---|---|---|---|---|
| P1 | Capa | [novo] | Frame, texto e recorte para a grade do perfil. | O frame da capa precisa existir limpo na cena gerada. |
| P2 | Legenda | [novo] | Estrutura da legenda com a receita completa. | O CTA promete a receita ali; sem ela o CTA é desonesto. |
| P3 | Plataformas e rótulo de IA | [novo] | Onde publica, arquivo de entrega e marcação de conteúdo de IA. | Vídeo realista gerado por IA tem regra de rotulagem. |
| P4 | Checagem do CTA | [novo] | Conferir que tudo o que o CTA promete está entregue. | É o padrão de CTA honesto em forma verificável. |

### Produção e aprovação

| # | Item | Status | O que é | Por que se decide antes |
|---|---|---|---|---|
| Q1 | Ordem de geração e arquivos | [novo] | Sequência de geração, blocos de continuidade, nomes de arquivo. | A cena mais importante não pode ser a última da cadeia. |
| Q2 | Teto de tentativas | [novo] | Máximo de gerações por clipe e total. | Sem teto, o custo é decidido pela frustração do dia. |
| Q3 | Critérios de aprovação | [novo] | Lista objetiva de reprovação, geral e por cena. | Permite que outra pessoa aprove sem o Levy. |
| Q4 | Especificação da prévia | [novo] | Como se confere cada cena e a montagem antes de aprovar. | Erro de mão e de zona segura só aparece em conferência padronizada. |
| Q5 | Portões de aprovação | [novo] | Em que momentos o Levy aprova e o que trava o gasto. | Evita gerar 15 clipes em cima de uma cena-herói reprovada. |

## 2. Card preenchido: filé à parmegiana na airfryer

### Direção de arte

- **A1. Realismo:** realista fotográfico, aparência de câmera real com lente de 50 mm, sem estilização.
- **A2. Referências-âncora:** quatro stills fixos, mais o último frame apenas dentro do mesmo bloco (ver Q1).
  - REF-01: bancada do polpetone vazia, a 45°.
  - REF-02: mãos com avental sobre a bancada.
  - REF-03: airfryer na bancada.
  - REF-04: mesa escura com a travessa.
  - ⚠ REF-01 e REF-02 saem do vídeo do polpetone; REF-03 e REF-04 precisam ser criados e aprovados antes de qualquer cena.
- **A3. Mãos:**
  - Duas mãos do mesmo chef, destro (faca e martelo na mão direita).
  - Unhas curtas e limpas, sem esmalte, sem anel, relógio ou pulseira.
  - Avental cinza-carvão aparecendo só na borda inferior do quadro.
  - Tom de pele igual ao de REF-02.
  - ⚠ Manga: proponho antebraço nu (camiseta de manga curta), porque elimina um elemento que varia.
- **A4. Setups:**
  - S-A, bancada do polpetone: cenas 1, 2, 3, 4, 6, 7 e 9.
  - S-B, airfryer sobre a mesma bancada: cenas 5 e 8.
  - S-C, mesa escura: cena 10, gancho e fechamento.
- **A5. Objetos (lista fechada):**
  - Tábua de madeira.
  - Martelo de carne de metal, lado liso.
  - Três tigelas rasas brancas iguais (trigo, ovo, rosca).
  - Airfryer de gaveta, preta fosca, sem marca e sem visor.
  - Travessa refratária branca, quadrada, de cerca de 20 cm.
  - Colher para o molho, faca lisa de chef, garfo e pegador de metal.
  - ⚠ A travessa tem que caber no cesto da airfryer do Levy, senão o gratinado mostrado não é executável.
- **A6. Food styling:**
  - 2 filés em todas as cenas, com cerca de 1 cm antes de bater e 0,5 cm depois.
  - Rosca de grão médio, cobrindo 100% do filé, sem falha.
  - Dourado castanho-claro uniforme, sem ponto queimado.
  - Molho rústico com pedaços, vermelho fosco e sem brilho de ketchup.
  - Mussarela cobrindo o filé com a borda do empanado à vista, parmesão ralado fino por cima.
  - Gratinado com manchas douradas e bolhas pequenas.
  - 4 a 5 folhas inteiras de manjericão.
  - Puxada de queijo de 10 a 15 cm no máximo, com fio elástico e não líquido (o prato descansou 5 min).
- **A7. Paleta e lista negativa:**
  - Paleta: cinza-carvão, madeira, branco do queijo, vermelho do molho. O manjericão é o único verde do vídeo.
  - Nunca: rosto, texto, logotipo, rótulo de embalagem, terceira mão, anel, relógio, display da airfryer com números legíveis, fumaça exagerada.

### Direção de fotografia

- **F1. Formato:**
  - Entrega em 1080×1920, 24 fps, H.264, yuv420p, áudio AAC 48 kHz estéreo.
  - Manter o fps nativo dos clipes, sem converter para 30.
  - Gerar cada clipe na menor duração do modelo que cubra a cena com 1 s de sobra, e aparar na montagem.
  - ⚠ Confirmar na versão do Seedance em uso as durações de clipe disponíveis e se há saída em 1080p.
- **F2. Câmera:** um movimento lento por clipe, nunca dois; a tabela de R3 define cada cena. Dois ângulos apenas: 45° (padrão) e zenital (cenas 1 e 4). Close só na cena 10.
- **F3. Luz:**
  - Fim de tarde, luz quente e suave pela janela à esquerda, com sombras caindo para a direita.
  - Constante do início ao fim (não simular passagem de tempo).
  - S-C usa a mesma direção, com fundo mais escuro.
  - Vapor visível só nas cenas 8 e 10.
- **F4. Cor e acabamento:**
  - Uma única correção aplicada a todos os clipes na montagem: contraste +5%, saturação +8%.
  - Ajuste por clipe só para igualar ao vizinho.
  - Grão leve por cima de tudo para unificar.
  - Verificação: a mussarela crua lê como branca, não amarela; a bancada não muda de cor entre cenas vizinhas, conferindo último e primeiro frame lado a lado.
- **F5. Composição:**
  - Ação principal dentro da faixa y 600–1350 px e centrada em x.
  - Faixa y 280–560 sem elemento importante nas cenas com título (cena 10 e fechamento).
  - Nada essencial abaixo de y 1400.

### Direção de som

- **S1. ASMR:**
  - Sons de foley ou biblioteca sincronizados na montagem; o áudio do modelo, se existir, serve só de guia.
  - Motivo: o crocante do frame 0 precisa de controle de nível e de sincronia.
  - Som-chave por cena na tabela de R3.
  - ⚠ Confirmar a licença dos efeitos usados.
- **S2. Narração:**
  - Voz de narrador adulta, calma, meia-voz próxima do microfone, cerca de 3 palavras por segundo.
  - Mesma voz em todos os vídeos do canal (registrar o identificador da voz no card).
  - Fala 1, de 0,8 s a cerca de 5,8 s: "Filé à parmegiana na airfryer: crocante por fora e o queijo puxando por dentro."
  - Fala 2, de 60,5 s a cerca de 65,3 s: "Salva esse vídeo: a receita completa tá na legenda. E me segue pra próxima receita."
  - Nenhuma narração entre 7 s e 60 s.
- **S3. Música:** não tem. Som ambiente contínuo de cozinha por baixo do vídeo inteiro, para não haver buraco de silêncio entre clipes.
- **S4. Mix:**
  - Master em −14 LUFS integrado, pico real de −1 dBTP.
  - Narração com picos em −6 dBFS.
  - ASMR com picos entre −6 e −3 dBFS fora da narração, e 10 dB mais baixo durante a fala.
  - Som ambiente em −45 dBFS.
  - O crocante do frame 0 entra em −3 dBFS, sem fade de entrada (só 10 ms, para evitar estalo).
  - Últimos 0,5 s só com ambiente, sem fade de saída.

### Motion design

- **M1. Escopo:** tem, mínimo e todo feito na montagem. Só texto e marca. Sem ícones, setas, barra de progresso, emojis ou cartela de fundo chapado.
- **M2. Tipografia (proposta):**
  - Título: Anton, caixa alta, 96 px (5% da altura).
  - Apoio e rótulos: Inter SemiBold, 46 px.
  - Marca: Inter SemiBold, 30 px.
  - Branco puro com sombra preta suave (60% de opacidade, 4 px), sem caixa atrás.
  - Ambas as fontes são gratuitas e funcionam no ffmpeg.
- **M3. Zona segura:**
  - Todo texto dentro de x 64–900 e y 270–1350 (quadro de 1080×1920).
  - Fora dessa caixa a interface cobre: o topo, a coluna de botões à direita e a legenda embaixo.
  - ⚠ Valores conservadores; conferir com a máscara de zona segura na prévia (Q4), porque as interfaces mudam.
- **M4. Textos na tela:**

| Tempo | Texto | Estilo e posição | Entrada e saída |
|---|---|---|---|
| 0,0–6,5 s | FILÉ À PARMEGIANA / NA AIRFRYER | Título, 2 linhas, centrado, y 290–500 | Já está no frame 0; sai em fade de 0,2 s |
| 0,8–6,5 s | crocante por fora, queijo puxando | Apoio, centrado, y 520–570 | Fade de 0,2 s junto com a narração |
| 7,3–9,7 s | receita completa na legenda | Apoio, alinhado à esquerda em x 64, y 1180–1240 | Fade de 0,2 s |
| Cenas 2 a 9 | Um rótulo por cena (ver R3) | Apoio, x 64, y 1180–1240 | Entra 0,3 s depois do corte, sai 0,3 s antes |
| 60,5–63,4 s | SALVA ESSE VÍDEO / receita completa na legenda | Título e apoio, centrado, y 290–500 | Fade de 0,2 s |
| 63,6–65,5 s | SEGUE PRA PRÓXIMA / @eusoulevyoliveira | Título e apoio, mesma posição | Fade de 0,2 s |

- **M5. Transições:** corte seco em tudo, sempre em cima de um som. Sem efeito de rebobinar na volta do gancho. A troca da mesa escura para a bancada clara aos 7,0 s já sinaliza o recomeço.
- **M6. Marca d'água:**
  - @eusoulevyoliveira, branco a 60% de opacidade, do frame 0 ao último.
  - Alinhada à direita em x 900, y 1300–1336.
  - É o canto inferior direito da zona segura, não do quadro. No canto real do quadro ela fica embaixo dos botões e da legenda do app.
- **M7. Tela final:** não existe cartela. O final é a comida em tela cheia com o texto do CTA por cima. De 65,5 s a 66,0 s só ficam imagem e marca.

### Roteiro e estrutura

- **R1. Estrutura:** gancho com o resultado (0–7 s), 10 cenas de preparo (7–60 s), fechamento com CTA (60–66 s). Total de 66 s, dentro do alvo de 60–75 s.
- **R2. Gancho, segundo a segundo:**

| Tempo | Imagem | Som | Texto e narração |
|---|---|---|---|
| Frame 0 | Close a 45° na mesa escura, com a faca já apoiada na casca dourada. Sem preto e sem fade. | Crocante começa no frame 0 | Título já na tela |
| 0,0–0,8 s | A faca rompe a casca | Só o crocante, sem voz | Título |
| 0,8–2,5 s | A faca atravessa e o pedaço começa a separar | Faca na louça, baixo | Narração e linha de apoio entram |
| 2,5–5,5 s | O queijo estica; pico da puxada perto de 4 s | Estalo suave do queijo | Narração termina perto de 5,8 s |
| 5,5–7,0 s | O pedaço para com o fio ainda preso | Ambiente | Textos saem em 6,5 s; corte em 7,0 s |

  O gancho usa a cena 10 com aproximação digital de 112% e aparada em 7 s.
  Regra de geração: o queijo tem que estar visivelmente esticando antes de 2,5 s.

- **R3. Decupagem:** cenas com mais de uma ação viram subplanos de ação única (13 trechos de preparo no total). A coluna "reprova se" traz o critério específico da cena; o critério geral está em Q3.

| Cena | Tempo | Ação e subplanos | Câmera | Som-chave | Rótulo | Reprova se |
|---|---|---|---|---|---|---|
| 1 Ingredientes | 7–10 s | Mãos pousam o último item | Zenital, descida lenta | Tigela na bancada | (texto da legenda) | Ingrediente fora da receita ou embalagem com rótulo |
| 2 Bater | 10–15 s | 4 a 5 batidas com o lado liso | 45°, fixa | Batida seca na tábua | bate até ficar fino | O filé não afina ou o martelo deforma |
| 3 Temperar | 15–18 s | Sal e pimenta caindo dos dedos | 45°, aproximação lenta | Grãos caindo | sal e pimenta | O tempero não é visível caindo |
| 4 Empanar | 18–25 s | Trigo 2 s, ovo 2 s, rosca 3 s | Zenital, fixa nos três | Rosca sendo pressionada | trigo → ovo → rosca | Ordem errada ou filé muda de tamanho entre subplanos |
| 5 Airfryer | 25–32 s | Entra cru 2,5 s, vira 2 s, sai dourado 2,5 s | 45°, fixa | Clique da gaveta e chiado | vira na metade | Aparece óleo de fritura ou o dourado salta sem a virada |
| 6 Molho | 32–38 s | Molho na travessa 2 s, filé assenta 1,5 s, molho por cima 2,5 s | 45°, lateral lenta | Colher raspando e molho caindo | molho por baixo e por cima | O molho cobre toda a casca (some o crocante) |
| 7 Queijos | 38–43 s | Mussarela 3 s, parmesão 2 s | 45°, aproximação lenta | Parmesão caindo | mussarela + parmesão | Queijo já derretido antes de gratinar |
| 8 Gratinar | 43–49 s | Gaveta abre com o queijo borbulhando | 45°, fixa | Borbulhar e chiado | gratina até borbulhar | Travessa diferente da cena 7 ou queijo queimado |
| 9 Manjericão | 49–52 s | Folhas pousadas uma a uma | 45°, fixa | Folha destacada do talo | manjericão · descansa 5 min | Folhas murchas ou em quantidade diferente da cena 10 |
| 10 Cortar | 52–60 s | Corte de 0 a 2 s, puxada de 2 a 6 s, pausa de 6 a 8 s | 45° em close, aproximação lenta | Crocante e fio de queijo | sem texto | Puxada passa de 15 cm, queijo líquido ou casca mole |
| Fechamento | 60–66 s | O garfo ergue o pedaço e segura | Continua o close, quase parada | Ambiente e vapor | Textos do CTA | Ver R5 |

  Nenhum plano passa de 3,5 s sem ação nova. É isso que segura os 45 s sem narração.

- **R4. CTA de início:** não há CTA falado no começo; os 3 primeiros segundos são só do gancho. Há um único lembrete escrito, "receita completa na legenda", de 7,3 a 9,7 s, na cena dos ingredientes. Ele tira do espectador a obrigação de anotar e prepara o salvar do final. Não se pede seguir, curtir ou comentar no início.
- **R5. Final exato:**

| Tempo | Imagem | Som e fala | Texto |
|---|---|---|---|
| 60,0–60,5 s | O garfo ergue o pedaço cortado, com fio de queijo | Só ASMR | Nenhum |
| 60,5–63,4 s | O pedaço sobe devagar | "Salva esse vídeo: a receita completa tá na legenda." | SALVA ESSE VÍDEO / receita completa na legenda |
| 63,6–65,5 s | O pedaço parado, com vapor | "E me segue pra próxima receita." | SEGUE PRA PRÓXIMA / @eusoulevyoliveira |
| 65,5–66,0 s | Mesma imagem, limpa | Só ambiente | Só a marca d'água |

  O fechamento é um 11º clipe, gerado a partir do último frame da cena 10. Se reprovar, o plano B é segurar o trecho final da cena 10 com aproximação digital de 100% para 106%.
  Sem seta apontando para botão: a posição do salvar muda de um app para o outro.

- **R6. Loop:**
  - O último frame é o close da travessa na mesa escura, mesmo ângulo e setup do frame 0, então o replay lê como corte seco na mesma cena.
  - Sem fade para preto e sem fade de áudio.
  - A fala termina pelo menos 0,5 s antes do fim, para o crocante do reinício bater limpo.
- **R7. Veracidade:**
  - O vídeo não mostra óleo de fritura em nenhum momento.
  - A virada na metade aparece (cena 5).
  - O descanso de 5 min aparece como rótulo (cena 9).
  - A travessa do gratinado é a mesma da cena 6 e cabe no cesto.
  - ⚠ Temperatura e tempos só vão para a legenda depois de testados pelo Levy na airfryer dele; não tenho esses números e não os inventei.

### Publicação

- **P1. Capa:**
  - Frame do pico da puxada da cena 10 (perto de 4 s do clipe), extraído do próprio clipe, sem gerar imagem nova.
  - Texto "FILÉ À PARMEGIANA / NA AIRFRYER" em Anton.
  - Texto e comida dentro do retângulo central de 1080×1350 (y 285–1635), para sobreviver ao recorte da grade do perfil.
  - Mesmo desenho da capa do polpetone.
- **P2. Legenda:**
  - Primeira linha, até 125 caracteres: "Filé à parmegiana na airfryer: crocante por fora e o queijo puxando. Receita completa aqui 👇".
  - Depois: ingredientes com quantidades, modo de preparo numerado com temperatura e tempos testados, e o aviso do descanso de 5 min.
  - 3 a 5 hashtags no fim.
- **P3. Plataformas e rótulo:**
  - Instagram Reels e TikTok, mesmo arquivo de 1080×1920.
  - Ativar a marcação de conteúdo gerado por IA nas duas: ambas exigem isso para vídeo realista.
  - Legendas automáticas desligadas, porque o texto na tela já cobre as duas falas.
- **P4. Checagem do CTA, antes de publicar:**
  - A legenda contém a receita completa.
  - O perfil tem uma próxima receita planejada.
  - Nenhum texto promete algo que não está montado.

### Produção e aprovação

- **Q1. Ordem e arquivos:**
  1. Criar e aprovar os stills REF-03 e REF-04.
  2. Gerar a cena 10 (herói) a partir de REF-04.
  3. Gerar o fechamento, a partir do último frame da cena 10.
  4. Gerar o bloco da bancada: cenas 1 a 4 em cadeia, depois 6 e 7, depois 9. Cada reinício parte de REF-01.
  5. Gerar o bloco da airfryer: cenas 5 e 8, a partir de REF-03.
  
  O último frame só vale dentro do mesmo bloco.
  Nome de arquivo: `parmegiana_c05b_t2.mp4` (cena, subplano, tentativa). Os aprovados vão para a pasta `aprovadas/`.

- **Q2. Teto de tentativas:**
  - 3 tentativas por clipe; 5 para a cena 10.
  - São 15 clipes (13 de preparo, a cena 10 e o fechamento), o que dá no máximo 47 gerações.
  - Clipe que estourar o teto volta para revisão do prompt ou do desenho; não se insiste.
  - ⚠ O Levy converte esse teto em valor, com o preço por geração do plano dele.
- **Q3. Critérios gerais de reprovação (qualquer um reprova):**
  1. Mão com número de dedos diferente de 5, dedo fundido ou terceira mão.
  2. Rosto, anel, relógio, texto, logotipo ou número legível.
  3. Objeto que muda de forma, cor ou quantidade dentro do clipe ou em relação ao clipe aprovado anterior.
  4. Física errada: líquido subindo, comida atravessando utensílio, faca dobrando.
  5. Mais de um movimento de câmera, ou tremor.
  6. Luz vindo da direita, ou cor da bancada diferente da referência.
  7. Menos frames úteis do que a duração da cena pede.
  8. Critério específico da cena (tabela R3).
- **Q4. Prévia:**
  - **Por clipe:**
    - Assistir uma vez em velocidade normal e uma vez a 0,25×, olhando só as mãos.
    - Conferir uma folha com primeiro, meio e último frame ao lado do último frame do clipe anterior.
  - **Da montagem:**
    - Exportar um rascunho em 540×960 com textos, marca e áudio.
    - Assistir no celular com som.
    - Assistir sem som: os rótulos precisam explicar o preparo sozinhos.
    - Assistir com a máscara de zona segura por cima.
    - Assistir duas vezes seguidas para conferir o loop.
    - Medir o loudness do arquivo final.
- **Q5. Portões:**
  1. Este card aprovado.
  2. Cena 10 aprovada. Nada mais é gerado antes disso.
  3. Todos os clipes aprovados.
  4. Prévia da montagem aprovada.
  5. Arquivo final, capa e legenda aprovados.
  
  O Levy aprova os portões 1, 2, 4 e 5. O portão 3 pode ser de quem opera, usando Q3.

## 3. O que estava faltando ou fraco, por impacto na produção

1. **Não havia critério de aprovação, prévia nem teto de gasto.** O card dizia o que fazer, mas não quando parar nem como dizer "passou". É o que mais custa dinheiro e o que impede outra pessoa de operar.
2. **Continuidade só por último frame não se sustenta.** O vídeo troca de setup cinco vezes, e a cena mais importante (corte e gancho) seria a última da cadeia, com toda a deriva acumulada. Faltavam stills-âncora e a ordem de geração com a cena-herói primeiro.
3. **Três cenas pedem várias ações num clipe só** (empanar, airfryer com virada, molho por baixo e por cima). É o tipo de pedido que a geração mais erra; precisam virar subplanos.
4. **Motion design não existia no card.** Não havia textos, fonte, tempos nem zonas seguras. A marca d'água no canto inferior direito do quadro fica embaixo da interface do app; mantive o canto, mas dentro da zona segura.
5. **O final não estava desenhado.** "Fecha no corte + CTA" deixava 6 s sem imagem definida e sem decisão sobre cartela, fade ou loop.
6. **O som estava sem números e sem origem.** Faltavam a origem do ASMR, a decisão sobre música, os níveis e a regra de o crocante entrar no frame 0 antes da voz.
7. **O gancho estava aprovado no conteúdo, mas não no tempo.** A cena 10 tem que nascer com o corte em até 2 s e o queijo esticando antes de 2,5 s, senão o gancho não cabe nos 3 primeiros segundos.
8. **A veracidade da receita não estava protegida.** A travessa precisa caber na airfryer, o descanso de 5 min não aparecia em nenhuma cena e os tempos da legenda dependem de teste real.
9. **A publicação estava fora do card.** Faltavam capa, estrutura da legenda, rótulo de conteúdo de IA e a checagem do CTA honesto.
10. **O formato técnico não estava definido.** Faltavam fps, resolução e duração de clipe; misturar isso entre cenas só aparece na montagem.

Um ponto que não resolvi: o gancho e a cena 10 usam o mesmo clipe, então 7 dos 8 segundos se repetem. Mantive o reaproveitamento como você definiu. Como a cena 10 já tem até 5 tentativas, a segunda melhor aprovada pode virar o gancho sem custo extra.
