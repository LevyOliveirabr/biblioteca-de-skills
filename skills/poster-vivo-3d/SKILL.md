---
name: poster-vivo-3d
description: Transforma foto de produto em pôster animado 3D vertical com tipografia espacial, roteiro de anúncio, narração e legendas. Use ao receber foto de produto para virar anúncio ou reel.
---

# Pôster Vivo 3D — Foto de Produto que Vira Anúncio

## Entender o produto e o objetivo

- Defina produto, público, oferta e CTA antes de desenhar qualquer
  cena. Se o produto ainda não está à venda, o CTA é de teste e isso
  fica dito ao usuário.
- Use foto real do produto quando existir. Sem foto real, gere uma
  foto de produto **sem texto** na embalagem e diga que é fictícia.
- Formato padrão: vertical 1080x1920, 60 fps, para reel/anúncio.

## Preparar as camadas

- Recorte o produto em camada RGBA transparente com conferência
  visual obrigatória: o recorte automático é tentativa, nunca
  verdade. No produto com ervas, os modelos seguros do rembg
  falharam (U²-Net apagou a arruda, ISNet deixou fantasmas,
  BiRefNet estourou a memória) — confira o alfa quadro a quadro e
  corrija na mão, ou use a foto sobre o fundo derivado sem recorte.
- Os arquivos do produto não vêm prontos: gere ou fotografe o
  produto sem texto e salve `assets/foto-produto.png` (foto limpa)
  e `assets/produto-rgba.png` (recorte conferido) na pasta do
  projeto, antes de montar.
- **Confira o recorte visualmente, sempre.** O recorte automático já
  errou feio no teste: descartou um maço de arruda e mordeu a
  embalagem. Corrija o canal alfa manualmente quando ele comer parte
  do produto ou deixar fundo grudado.
- Derive o fundo da própria foto: desfoque + escurecimento + vinheta,
  para o produto saltar sem precisar de inpainting.
- Uma camada de produto gera parallax 2.5D. Se a ferramenta tiver
  decomposição em vários planos de profundidade, use; senão, não
  prometa 3D real.

## Tipografia espacial

- Título principal **atrás** do produto, palavra de apoio **na frente**:
  o efeito sanduíche é a assinatura do formato.
- Confira a leitura em frame parado: título legível, nada cortado nas
  bordas, contraste suficiente contra o fundo.
- Fontes fortes e limpas; no máximo duas famílias.

## Roteiro do anúncio

- Estrutura curta e direta: gancho na dor → apresentação do produto →
  função de cada elemento → preparo/uso → frase de efeito → CTA.
- Tom claro e direto, afirmando a função de cada elemento.

**A regra "nada de 'não promete'", sem ambiguidade:**
- **Proíbe** texto defensivo dentro da peça: "não é milagre", "não
  promete cura", "versão simplificada" — isso enfraquece a peça e
  soa como desculpa.
- **Permite** afirmar a função tradicional de cada elemento
  ("arruda: limpeza e descarrego").
- **Proíbe** diagnosticar a pessoa ("isso é energia parada") ou
  prometer resultado na vida dela ("vai abrir seus caminhos",
  "prosperidade", "cura"). Função da erva pode; efeito garantido
  na pessoa, nunca.
- Escreva o roteiro exato em arquivo próprio, para o usuário gravar ou
  clonar a voz depois sem reescrever nada.

## Render e áudio

- Renderize com parallax/dolly entre fundo, título e produto, produto
  flutuando leve e partículas discretas (poeira dourada no teste).
- Narração placeholder em português enquanto a voz final não vem, com
  trilha original baixa por baixo. Deixe script pronto para trocar a
  narração pelo MP3 do usuário em um comando.
- Legendas queimadas, sincronizadas com a narração cena a cena.
- Versões: curta (7s, uma cena, impacto) e longa (30–40s, roteiro
  completo em 5 cenas) quando o anúncio pede explicação.

## QA antes de entregar

- Extraia frames de cada cena e olhe de verdade: recorte limpo,
  título legível, legenda sem erro, nada cortado.
- Confira duração, resolução, fps e áudio do arquivo final.
- Diga com honestidade o que foi adaptação local e o que a ferramenta
  original faria diferente. Limitação se diz antes, não depois.

## Origem e limites conhecidos

Método replicado localmente a partir do repositório
maobao-ai/banana3-3d-poster (MIT), sem executar script do repo e sem
usar Nano Banana 3, por falta de acesso ao Antigravity. Rodar o repo
original exige Antigravity com Nano Banana 3 ou API paga
(~US$ 0,034/imagem 1K na época do teste) com adaptação. Teste aprovado
pelo Levy em 13/12/2026 com custo zero além de computação local.
