# Fonte — Reel do @rodrigogfp (video-to-video)

- **Link:** https://www.instagram.com/reel/DescUe7smhT/
- **Autor:** Rodrigo Gonzaga (@rodrigogfp), criativos, tráfego pago e IA
- **Analisado em:** 12/12/2026, a pedido do Levy ("Como ele criou esse video?")
- **Status:** testado e aprovado — virou a skill `video-com-ia-padrao`

## O que o post mostrava

Um reel de cerca de 25–30 segundos: o autor de terno descendo de um
helicóptero, depois em um iate e em uma mansão com Ferrari, falando
para a câmera o tempo todo. No canto inferior esquerdo, um vídeo
pequeno mostrava a gravação original: ele de roupa casual descendo uma
escada, atravessando um estacionamento e empurrando um carrinho de
compras. A legenda dizia, em resumo, que quem usa IA só para conversar
aproveita muito pouco do que ela pode fazer. A ferramenta não foi
revelada na legenda nem nos comentários.

## O que era verdade

O método é **video-to-video / motion control**: gravar um vídeo comum
andando e falando e transformar trechos dele com IA generativa,
preservando pose, gestos, enquadramento e sincronia da boca. A
correspondência era direta: corrimão virava apoio do helicóptero,
bolsa virava maleta, carrinho virava porta do carro. O áudio era o
original e a montagem final colocava o vídeo verdadeiro pequeno no
canto, como antes e depois.

Também era visível que era IA: mãos deformadas, degrau flutuando no
helicóptero, Ferrari sem maçaneta e com janela sólida. O autor não
escondia isso; a graça do formato é justamente mostrar a
transformação.

## O que foi testado

Em 13/12/2026 o Levy gravou um vídeo de 74,8 segundos andando e
falando, apontando para o nada e anunciando a Estátua da Liberdade, o
maior prédio do mundo e a floresta amazônica, fechando com o convite
para a trilha gratuita do Comandante de IA.

- Transcrição local com tempo por palavra, limpeza de vícios de fala
  ("tá?", "tá vendo?", repetições) e corte em 4 cenas.
- Transformação no **Google Flow** (conta Google AI Pro do Levy):
  terno marinho e cada cenário aparecendo onde o dedo aponta.
  Cena de teste aprovada antes de gerar as demais.
- Montagem de 57,6 segundos com voz original, vídeo original
  pequeno no canto e legendas queimadas. A v2 aprovada como
  propaganda ficou com 56,2 segundos, após cortar a menção às
  crianças da abertura, sem regravar.
- **Custo real: 90 créditos do Flow** (3 créditos/segundo em 720p).
  O restante do processo custou zero.

Alternativas avaliadas no caminho: Runway Aleph funciona, mas a
edição de vídeo só libera em plano pago; Kling Motion Control não
serve para vídeo falando, porque transfere movimento para uma foto e
perde a fala.

## Veredito

**Aprovado pelo Levy em 13/12/2026.** O método virou a skill
`video-com-ia-padrao`, generalizada para qualquer tipo de vídeo, e o
Levy pediu um padrão permanente: todo vídeo que ele mandar segue esse
método. A execução continua na conversa "Vídeo com IA - Motion
Control"; esta biblioteca guarda o método.
