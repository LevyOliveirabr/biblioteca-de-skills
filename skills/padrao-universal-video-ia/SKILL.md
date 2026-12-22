---
name: padrao-universal-video-ia
description: Pré-produção de qualquer vídeo com IA: card de 25 perguntas em 4 camadas, cena-herói e portões de aprovação antes de gerar. Use ao planejar vídeo novo — receita, historinha, comercial, filme, talking head ou motion.
---

# Padrão Universal de Vídeo com IA

Skill de **pré-produção e direção**: decidir e aprovar tudo antes
de gerar, para não pagar retrabalho. Método próprio do Levy,
testado e aprovado no piloto "Filé à parmegiana na airfryer"
(21/12/2026, 5 portões, final de 60s).

**Não substitui a SK01 (video-com-ia-padrao).** Esta skill decide e
aprova; a SK01 executa a edição/transformação do vídeo. São
complementares e se usam juntas: card primeiro, edição depois.

Manual completo em `MANUAL.md`; modelo em branco em
`templates/card-universal.md`.

## As 4 camadas

1. **Núcleo universal** — 25 perguntas de todo vídeo, a cada vídeo.
2. **Padrão da casa** — o que nunca muda (fonte, marca, volume,
   pastas); responde-se uma vez, o vídeo só confirma.
3. **Pacote de destino** — o que a plataforma exige (feed curto:
   gancho de 3s, loop, capa, legenda, zonas da interface).
4. **Módulo do tipo** — perguntas extras daquele tipo de vídeo
   (≤ 8).

Regra de bolso: serve para todo vídeo → núcleo; muda com o tipo →
módulo; nunca muda → casa; vem da plataforma → pacote.

## O núcleo — 25 perguntas

**Intenção e destino**
1. Que tipo de vídeo é? (abre o módulo certo)
2. Para quem é, e o que essa pessoa deve sentir/fazer ao terminar?
3. Onde publica, orientação e duração?
4. Segue o padrão da casa em tudo? Onde foge?

**Roteiro e estrutura**
5. O vídeo em uma frase, e a ordem das coisas.
6. Pedaço por pedaço: o que se vê, o que se ouve, segundos — uma
   ação por pedaço.
7. Palavras exatas, faladas e escritas.
8. O primeiro momento, exatamente.
9. O último momento, exatamente — e o pedido (CTA).
10. Tudo o que o vídeo promete é verdade e é entregue?

**Quem e o que aparece**
11. Quem/o que se repete e precisa ficar igual; quem é a estrela,
    em detalhe.
12. Imagem-modelo aprovada de cada um, em cada estado em que
    aparece (criada ou fornecida).
13. Permissões de rosto, voz, marca e música; aviso de IA
    necessário?

**Mundo visual e olhar**
14. Cara do vídeo: realista, desenho, 3D, gráfico.
15. Onde se passa (lista fechada de lugares).
16. Cores que mandam; o que nunca pode aparecer.
17. Luz e clima: constantes ou mudam — onde e por quê.
18. Por pedaço: posição de câmera, distância e o único movimento.

**Som e voz**
19. O que se ouve (voz, sons da cena, música) e qual manda.
20. Quem fala, com que voz (uma linha por voz); origem de cada som
    (junto com a imagem, à parte, gravado).

**Por cima da imagem**
21. Textos, legendas e marca: o quê, quando, e que espaço vazio a
    cena reserva para isso.

**Produção e aprovação**
22. Parte mais difícil, ferramenta de cada parte, plano B — a
    difícil foi testada antes?
23. Portões: o que se aprova, quem aprova, em que ordem.
24. Critérios de reprovação por pedaço ("reprova se…").
25. Teto de tentativas e de gasto por pedaço.

## Portões (nada avança sem aprovação)

- **Portão 0** — padrão da casa pronto (uma vez só).
- **Portão 1 · Desenho** — card completo aprovado antes de gerar
  qualquer coisa.
- **Portão 2 · Cena-herói** — gerar só a cena mais difícil; se não
  passar nos critérios, ajustar estratégia ou trocar ferramenta
  antes de gastar com o resto.
- **Portão 3 · Clipes** — gerar o restante, um por um, cada um
  ancorado na imagem-modelo ou no último quadro do anterior,
  conferido pelos critérios de reprovação, respeitando o teto.
- **Portão 4 · Prévia** — montagem com textos, marca e sons, com a
  máscara das zonas da interface por cima.
- **Portão 5 · Final** — sem máscara, qualidade máxima, capa
  extraída e legenda pronta. Publica só o dono do canal, com o ok
  dele.

## Módulos por tipo

- **Receita** — testado no piloto (comida por etapa, utensílios/
  ingredientes, som-chave por cena, receita executável batendo com
  a legenda). Card detalhado em `anexos/card-receita-37-itens.md`.
- **Comercial de produto, historinha animada, filme/cena com
  diálogo, novelinha/serial, talking head e motion design** —
  desenho inicial no `MANUAL.md`, **ainda não testados**. Registrar
  esse limite ao usar; o primeiro uso real de cada um é o teste
  dele.
- Tipo misto: um módulo principal + no máximo um secundário.

## Regras anti-burocracia

- Tetos: núcleo ≤ 25, módulo ≤ 8, pacote ≤ 6, card total ≤ 40.
- Um entra, um sai: com o teto cheio, pergunta nova só entra
  tirando ou fundindo outra.
- Sem resposta em branco: resposta, "padrão da casa", "herdado da
  referência" ou "não tem".
- Card nunca começa vazio: parte do último aprovado do mesmo tipo.
- Uma pergunta, uma decisão. O operador só vê o que se aplica ao
  tipo.

## Como o padrão evolui

- Pergunta nova nasce no módulo onde a falha aconteceu, com
  registro de uma linha (o que deu errado, em qual vídeo, que
  pergunta teria evitado).
- Sobe ao núcleo só se a mesma falha aparecer em 3 tipos
  diferentes.
- Pergunta com a mesma resposta em 10 vídeos seguidos desce para o
  padrão da casa; pergunta que nunca reprovou nada, sai.
- **Só o Levy aprova mudança no núcleo.** Revisão entre produções,
  nunca no meio de uma.
