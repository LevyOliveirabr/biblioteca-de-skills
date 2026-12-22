# Biblioteca de Skills do Levy

Repositório público com as skills (métodos reutilizáveis para IA) que o
Levy aprovou. Cada skill nasceu de um post real (X, Instagram etc.)
e foi analisada antes de entrar. Aprovada não quer dizer testada por
completo: veja a situação real de cada uma em
"Selos: aprovada × testada", mais abaixo.

**Nunca usou? Comece pelo [COMECE-AQUI.md](COMECE-AQUI.md)** — guia
simples, sem precisar saber programar nem ter conta no GitHub.

## Como funciona o fluxo

1. **Post** — o Levy traz um post prometendo alguma técnica ou ferramenta.
2. **Análise** — separamos o que é verdade do que é exagero de embalagem,
   indo direto à fonte quando possível.
3. **Teste real** — montamos um teste prático com as melhores ferramentas
   disponíveis. Análise sem teste não fecha decisão.
4. **Veredito do Levy** — se o teste funciona e ele aprova, vira skill
   nesta biblioteca, com manual próprio e fonte registrada.
5. **Descartado também fica registrado** — post que não funcionou entra em
   `fontes/` como testado e descartado, para não testar de novo à toa.

## Estrutura

- `skills/<nome-da-skill>/` — uma pasta por skill, com `SKILL.md`,
  `MANUAL.md`, `references/` e `scripts/` quando houver.
- `fontes/` — registro de cada post analisado: link, autor, data, o que
  prometia, o que era verdade, o que foi testado e o veredito.
- `MANUAL-GERAL.md` — como criar uma skill nova a partir de um post, como
  instalar uma skill em outra IA e o padrão de qualidade.

## Selos: aprovada × testada (são duas coisas diferentes)

- **Aprovada** = o Levy decidiu que a skill entra na Biblioteca.
- **Testada** = o método rodou de verdade, com resultado medido.

Estado atual das 10 aprovadas: **7 testadas completas** (Vídeo com
IA Padrão, Pôster Vivo 3D, Anúncio Animado, Vox Explainer, Loop
Honesto, Modern Web Guidance, Protocolo de Poda), **1 testada
parcial** (Padrão Universal — núcleo e módulo receita testados;
demais módulos em desenho inicial) e **2 ainda não testadas**
(Comunicação Estratégica — falta um uso real em conversa difícil;
Ganchos que Param o Dedo — falta um teste de ponta a ponta com
critério prévio e resultado medido).

## Índice de skills

| Skill | O que faz | Nasceu de | Status |
|---|---|---|---|
| [video-com-ia-padrao](skills/video-com-ia-padrao/MANUAL.md) | Transcreve, limpa a fala, usa auto-editor local calibrado e MediaPipe para reenquadramento/legenda, corta cenas e transforma qualquer vídeo com IA mantendo rosto, gestos, lábios e voz original. Executa a edição; a pré-produção é da skill padrao-universal-video-ia | Reel do @rodrigogfp (Instagram); melhoria local do carrossel/PDF do @eduardocavalcanti | Testada e aprovada em 13/12/2026; auto-editor + MediaPipe aprovados em 15/12/2026 |
| [poster-vivo-3d](skills/poster-vivo-3d/MANUAL.md) | Foto de produto que vira anúncio: pôster animado 3D vertical com tipografia espacial, roteiro, narração e legendas | Post do @anstapnever (X), repo maobao-ai/banana3-3d-poster | Testada e aprovada em 13/12/2026 |
| [anuncio-animado-minha-voz](skills/anuncio-animado-minha-voz/MANUAL.md) | Anúncio animado vertical por código (Remotion) com a voz clonada do Levy e avatar opcional, variações por profissão via JSON | Post do @0xCarrera (X), 14 repos de motion design por código | Testada e aprovada em 13/12/2026 |
| [vox-explainer](skills/vox-explainer/MANUAL.md) | Vídeo explicativo documental/colagem estilo Vox, 100% em código, uma frase por cena com legenda e trilha de impactos | Reel do @wellpires.ai, skill de Charlie Hills (MIT) | Testada e aprovada em 14/12/2026 |
| [loop-honesto](skills/loop-honesto/MANUAL.md) | Roteiro curto em 4 passos — risco real, pergunta específica, finta honesta, fechamento com entrega — sem clickbait | Reel do @heliocosta.jr (Story Loop), método recriado próprio | Testada e aprovada em 15/12/2026 |
| [modern-web-guidance](skills/modern-web-guidance/MANUAL.md) | Skill de apoio: guias modernos de plataforma web para página/espaço de uso real, telemetria desligada e versão fixada | Reel do @lowcodepedro, projeto GoogleChrome (Apache 2.0/CC BY 4.0) | Testada e aprovada em 15/12/2026 |
| [protocolo-de-poda](skills/protocolo-de-poda/MANUAL.md) | Skill de apoio: auditar instruções/skills e propor poda de regra velha, booster e inchaço, sem apagar sem aprovação; manual para qualquer IA | Reel do @arthurdiniztv, "Unhobbling agent harnesses" (Anthropic) | Testada e aprovada em 16/12/2026 |
| [comunicacao-estrategica-cnv-poder](skills/comunicacao-estrategica-cnv-poder/MANUAL.md) | Conversas difíceis com CNV + leitura estratégica de poder: leitura da situação, mensagem reescrita suave/firme e estratégia, sem manipulação | Prompt que o próprio Levy trouxe | Registrada e aprovada em 16/12/2026; ainda não testada em situação real |
| [ganchos-que-param-o-dedo](skills/ganchos-que-param-o-dedo/MANUAL.md) | Criar e testar ganchos fortes: dissecar mecanismo, verdade × exagero, ângulos prontos e teste com critério prévio — exagero de forma, nunca de fato | Teste de Ganchos do Levy + sequência Toque de Axé | Registrada e aprovada em 19/12/2026; método ainda não testado de ponta a ponta |
| [padrao-universal-video-ia](skills/padrao-universal-video-ia/MANUAL.md) (SK07) | Pré-produção de qualquer vídeo com IA: núcleo de 25 perguntas em 4 camadas, cena-herói e portões de aprovação antes de gerar. Decide e aprova; a edição é da video-com-ia-padrao | Método próprio do Levy, revisões do Claude (Fable), piloto parmegiana | Testada e aprovada em 21/12/2026; só o módulo receita testado, demais em desenho inicial |

## Testados e guardados como referência

Não são skills aprovadas e não têm conversa de execução. Ficam
registrados para revisitar sem retestar do zero:

- **Game-Anything** (reel do @radaropensource, Caso 004, 15/12/2026)
  — agente que transforma tema em jogo de navegador; projeto novo e
  pesado, sem prova independente. Esqueleto de jogo testado e
  reutilizável guardado em
  [fontes/radaropensource-game-anything.md](fontes/radaropensource-game-anything.md).
- **Papercraft** e **One Take** (Caso 001, 14/12/2026) — testados e
  descartados: render pesado nesta máquina e licença não comercial,
  respectivamente. Veredito em
  [fontes/wellpires-motion-skills.md](fontes/wellpires-motion-skills.md).
- **Prompt "Melhorar" — retrospectiva do Claude Code** (reel do
  @orafaelscosta, Teste de Ideias, 21/12/2026) — referência
  guardada, não é skill. Teste na ponte achou amostra fina (9
  sessões orquestradas, nenhum trabalho interativo); aguardando o
  Levy rodar no Claude Code dele e trazer o relatório. Prompt
  corrigido completo e estado do teste em
  [fontes/orafaelscosta-melhorar-retrospectiva-claude-code.md](fontes/orafaelscosta-melhorar-retrospectiva-claude-code.md).
- **Protótipo Comentário→DM sem ManyChat** (reel do @maxcarrau.ia,
  Caso 008, 17/12/2026) — protótipo local provado na API oficial da
  Meta, nenhuma DM real. Guardar até ter volume, por decisão do
  Levy. **Critério exato de reativação:** dezenas de comentários
  com palavra-chave por semana OU o ManyChat virando custo real.
  Limites técnicos já testados: 1 resposta privada por comentário
  em até 7 dias; continuação só se a pessoa responder (janela de
  24h); teto de 750 respostas/hora. Registro em
  [fontes/maxcarrau-comentario-dm.md](fontes/maxcarrau-comentario-dm.md).
- **Tabela de métricas pós-publicação** (da descartada Instagram
  Agent Skill, Caso 005, 15/12/2026) — a skill foi descartada, mas
  a tabela de leitura de resultado fica como referência, sem
  ressuscitar a skill: **múltiplo sobre a mediana da própria conta**
  (resultado do post ÷ mediana do formato), **retenção de 3s**,
  **envios por alcance** e **seguidores por alcance**. Sem mediana,
  sem conclusão. Registro em
  [fontes/devaprender-instagram-agent-skill.md](fontes/devaprender-instagram-agent-skill.md).
- **Didática do curso Comandante de IA** — mora no repositório
  privado `comandante-ia`, em `formatos/trilha-gratuita-7-dias/`.
  A Biblioteca só aponta para lá, sem duplicar o conteúdo.
- **Recorte Estúdio de Vídeo Curto** (post no X de Yuanye, Caso 007,
  17/12/2026) — Cinematic Video Master, Motion Design LottieFiles e
  librosa testados; ganho de direção provado, mas os princípios já
  cabem nas skills de vídeo existentes. Guardado tudo como
  referência, sem skill nova, por decisão do Levy: já temos muita
  coisa, manter no simples. Registro em
  [fontes/yuanye-estudio-video-curto.md](fontes/yuanye-estudio-video-curto.md).
- **Instagram Agent Skill** (reel do @devaprender, Caso 005,
  15/12/2026) — recorte ig-viral/ig-audit/ig-profile/ig-human
  testado e descartado por decisão do Levy: não adaptar e não
  guardar como referência. Registro em
  [fontes/devaprender-instagram-agent-skill.md](fontes/devaprender-instagram-agent-skill.md).

## Regras

- Só entra skill testada de verdade e aprovada pelo Levy.
- Toda skill tem fonte registrada em `fontes/`.
- Toda skill nova ou mudança de status atualiza este repositório e o
  espaço "Biblioteca de Skills" no Muse, juntos.
