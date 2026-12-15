# Manual — Pôster Vivo 3D

Foto de produto que vira anúncio.

## O que faz

Pega uma foto de produto e entrega um pôster animado 3D vertical
(1080x1920, 60 fps): título atrás do produto, palavra na frente,
produto flutuando com parallax, roteiro de anúncio narrado e legendas
queimadas. Pronto para postar como reel ou rodar como anúncio.

Duas versões no mesmo método:

- **Curta (7s)** — uma cena, impacto visual, para chamar atenção.
- **Longa (30–40s)** — roteiro completo em cenas: gancho, apresentação,
  função de cada elemento, preparo/uso e CTA.

## Para que serve

- Anunciar produto sem gravar vídeo: kit, guia, curso, item de loja.
- Testar criativo de anúncio rápido antes de investir em produção.
- Dar movimento e presença para foto parada de catálogo.

## Como trabalhar com ela

- Mande a foto do produto (real, de preferência) e diga o que é, para
  quem é e qual o CTA. Sem foto, a IA gera uma de teste sem texto na
  embalagem — e avisa que é fictícia.
- Aprove o roteiro antes da narração final: ele fica escrito em
  arquivo próprio para você gravar ou clonar sua voz.
- Quando seu MP3 de voz estiver pronto, a troca da narração é um
  comando só (`scripts/mixar-voz-levy.sh`).

## O que precisa

- Nada pago no caminho local: Python (PIL, rembg), FFmpeg e fontes.
  Foi assim que o teste rodou, com custo zero.
- O repositório original (maobao-ai/banana3-3d-poster) roda dentro do
  Google Antigravity com Nano Banana 3, ao qual não temos acesso; via
  API paga sairia ~US$ 0,034 por imagem 1K, com adaptação. Não é
  necessário para usar esta skill.

## Custos reais do teste (12–13/12/2026)

Kit Banho de Ervas do Toque de Axé, foto gerada:

- v1: 7s, 1080x1920, 60fps — aprovada pelo Levy ("ficou muito bom").
- v2: 34,6s, 5 cenas (gancho, kit, arruda/limpeza,
  alecrim+louro/caminhos, preparo+CTA), narração placeholder pt-BR e
  legendas queimadas, com roteiro escrito para a voz do Levy.
- **Custo: zero**, só computação local. Nenhum script do repositório
  foi executado e o Nano Banana 3 não foi usado — o método foi
  replicado localmente.

## Limitações honestas

- Uma camada de produto: o efeito é parallax 2.5D, não as placas 3D
  de vários planos do método original.
- O recorte automático erra: no teste ele descartou a arruda e mordeu
  a embalagem, e foi corrigido à mão. Foto real com fundo complexo
  pode dar mais retrabalho.
- Foto gerada por IA até existir foto real do produto.
- O CTA do teste é fictício: o kit ainda não está oficialmente à
  venda.

## Pendências que não bloqueiam

- MP3 da voz do Levy para a mixagem final.
- Foto real do kit quando existir.

## Como instalar em outra IA

- **Claude**: compacte esta pasta em ZIP e envie em
  Personalizar > Skills (passo a passo no `MANUAL-GERAL.md`).
- **Claude Code**: copie a pasta para `~/.claude/skills/`.
- **ChatGPT / Gemini / outra IA**: cole o `PROMPT-PARA-OUTRA-IA.md`
  nas instruções do GPT, Gem ou Projeto.

Observação honesta: a skill é o método. A outra IA precisa conseguir
rodar código (recorte, render, FFmpeg) ou entregar roteiro e camadas
prontos para montar.

## Origem

Nasceu do post do @anstapnever no X (11/12/2026) listando 17
repositórios para transformar o Nano Banana 3 em estúdio de cinema.
Fonte registrada em `fontes/anstapnever-nano-banana-3-poster.md`.
Testada com o kit de banho de ervas e aprovada pelo Levy em
13/12/2026.
