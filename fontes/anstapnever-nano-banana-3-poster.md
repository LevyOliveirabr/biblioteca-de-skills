# Fonte — Post do @anstapnever (17 repositórios / Nano Banana 3)

- **Link:** https://x.com/anstapnever/status/2131538516308111434
- **Autor:** anstap (@anstapnever), conta verificada
- **Post de:** 11/12/2026
- **Analisado em:** 12/12/2026, a pedido do Levy
- **Status:** testado e aprovado — o item escolhido virou a skill
  `poster-vivo-3d`

## O que o post prometia

Que um engenheiro do Google teria lançado 17 repositórios no GitHub
que transformam o Nano Banana 3 em um "estúdio de cinema completo"
dentro do Antigravity: cortes, legendas, anúncios, pôsteres 3D e mais,
organizados em tiers.

## O que era verdade

- **Nano Banana 3 é real** (modelo de imagem do Google lançado em
  08/12/2026, com camadas, transparência e SVG) e **Gemini 4 Neon é
  real** (18/11/2026).
- **A embalagem era exagerada**: os 17 repositórios têm donos
  diferentes e a maioria é anterior ao Nano Banana 3 (ex.: Remotion
  Superpowers de fev/2026, ChatCut e AutoBroll de jun/2026, Nano
  Bananary de set/2025). Não foi um lançamento único de um engenheiro
  do Google.
- Só o **maobao-ai/banana3-3d-poster** (MIT, criado em 11/12/2026)
  nasceu depois do modelo. É uma Agent Skill para o Antigravity que
  decompõe foto de produto em camadas RGBA com o Nano Banana 3 e
  renderiza pôster animado a 60 fps com tipografia espacial.
- Na análise, os testes que valiam para o Levy eram ChatCut e o
  3D Poster. Ele escolheu testar o 3D Poster com foto de produto.

## O que foi testado

Sem acesso ao Antigravity/Nano Banana 3, o método do repositório foi
**replicado localmente**: nenhum script do repo foi executado e o Nano
Banana 3 não foi usado. Custo zero além de computação local.

Produto do teste: Kit Banho de Ervas do Toque de Axé, com foto gerada
sem texto (embalagem fictícia).

- **v1 (12/12/2026):** 7s, 1080x1920, 60fps. Recorte RGBA com rembg +
  correção manual do alfa (o recorte automático descartou a arruda e
  mordeu a embalagem), fundo derivado com desfoque/vinheta, "BANHO"
  atrás do produto e "de ervas" na frente, parallax e poeira dourada.
- **v2 (13/12/2026):** 34,6s, 5 cenas (gancho, apresentação,
  arruda/limpeza, alecrim+louro/caminhos, preparo+CTA), narração
  placeholder pt-BR, legendas queimadas e roteiro escrito para o Levy
  gravar ou clonar a voz, com script de mixagem em um comando.

Limitações registradas: uma camada de produto (parallax 2.5D, não
placas 3D de vários planos), foto gerada até existir foto real, CTA
de teste porque o kit ainda não está à venda. Rodar o repo original
exige Antigravity com Nano Banana 3 ou API paga (~US$ 0,034/imagem
1K) com adaptação.

## Veredito

**Aprovado pelo Levy em 13/12/2026** ("ficou muito bom"), com pedido
de versão mais longa e roteiro para gravar — entregue no mesmo dia.
Virou a skill `poster-vivo-3d`, a segunda da biblioteca. Pendências
que não bloqueiam: MP3 da voz do Levy e foto real do kit.
