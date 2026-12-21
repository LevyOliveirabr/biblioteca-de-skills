# Fonte — Prompt "Melhorar" (retrospectiva do Claude Code)

- **Link:** https://www.instagram.com/reel/DhL7h6ziFUi/
- **Autor:** Rafael Costa (@orafaelscosta)
- **Triado em:** 21/12/2026, no Teste de Ideias
- **Status:** **referência guardada** — não é skill, não entra na
  contagem de aprovadas. Aguardando o Levy rodar no Claude Code
  dele e trazer o relatório.

## O que é

O prompt "MELHORAR" manda o Claude Code ler as próprias sessões
(arquivos .jsonl em `~/.claude/projects/`, últimos 30 dias) e
apontar: erros repetidos, explicações repetidas que deveriam virar
CLAUDE.md, pedidos vagos que geraram retrabalho e tarefas manuais
repetidas. Ao final propõe 3–5 skills e **para sem criar nada**,
aguardando aprovação item a item.

## Triagem

- Mecanismo real e útil: retrospectiva com evidência do histórico,
  não opinião.
- "Melhora sozinho" é exagero do título: sem aprovação do Levy,
  nada muda — o próprio método para e espera o ok item a item.
- Risco: propor skill duplicada. Por isso a checagem contra a
  Biblioteca de Skills e as skills existentes é parte do método,
  não etapa opcional.

## Teste rodado (21/12/2026, ponte Falar com o Claude)

Relatório: `~/workspace/falar-com-claude/melhorar-test/relatorio-final.md`

- **Amostra fina, dito com honestidade:** só 9 sessões, de 15 a
  21/12/2026, todas disparadas pela ponte (testes orquestrados) e
  nenhuma de trabalho interativo do Levy. Por isso nenhum erro
  repetido ou correção real foi encontrado — não havia material
  para encontrar.
- **Achado real 1:** não existe CLAUDE.md para o Claude Code da
  ponte. As 3 regras candidatas do Levy — anúncio só com aprovação
  dele, nunca inventar fato de copy, manter o conjunto simples —
  vivem só na memória do Muse. Criar o CLAUDE.md aguarda aprovação
  item a item do Levy.
- **Achado real 2 (receita de execução que funcionou):**
  `claude --add-dir ~/.claude/projects --add-dir ~/.claude/skills --add-dir ~/workspace/biblioteca-de-skills`,
  com stdin vindo de `/dev/null`. Sem isso, a leitura não
  interativa é negada.
- **Propostas do Claude:** 2 skills (retrospectiva-de-sessoes e
  teste-de-ideia). **Veredito do Muse: criar nenhuma agora** — a
  primeira precisa de histórico real (~30 dias de uso interativo) e
  a segunda duplica o fluxo Teste de Ideias/Caçador que o Levy já
  tem.

## Próximo passo (decisão do Levy, 21/12/2026)

Levy vai rodar o prompt no **próprio Claude Code dele**, onde está
o histórico interativo real, e trazer o relatório para a ponte
Falar com o Claude, para o Muse conferir contra a Biblioteca e as
regras dele. Versão corrigida e pronta para colar:
`~/workspace/your_files/melhorar-no-meu-claude/` (`prompt-melhorar.txt`
+ `como-usar.md`). Ele pode demorar — este registro existe para o
assunto não se perder.

Não criar skill, não criar CLAUDE.md e não agendar rodada mensal:
nada disso foi aprovado.

## Prompt pronto (versão corrigida, com as travas do Levy)

> Quero que você melhore o jeito como eu trabalho com você, a partir do nosso histórico.
>
> 1. LEIA O HISTÓRICO — Leia as minhas sessões do Claude Code dos últimos 30 dias em ~/.claude/projects/ (no Windows: %USERPROFILE%\.claude\projects\). Cada projeto tem uma pasta e cada sessão é um arquivo .jsonl. Use só leitura. Primeiro faça o inventário: quantas sessões existem no total, quantas por projeto e o período coberto. Se forem muitas, comece pelas mais recentes e me diga quantas leu de verdade.
>
> 2. ME MOSTRE ONDE ESTAMOS ERRANDO — Erros que você repetiu (algo que eu tive que corrigir mais de uma vez), com 1 exemplo real de cada; coisas que eu expliquei mais de uma vez (stack, regras, preferências, caminhos de pasta) e que deveriam estar no CLAUDE.md; pedidos meus que geraram retrabalho por estarem vagos, e como eu deveria ter pedido.
>
> 3. ME MOSTRE O QUE EU FAÇO NA MÃO — Liste as tarefas que eu repito (mesmo tipo de pedido em dias diferentes), quantas vezes apareceram e uma estimativa de tempo por semana.
>
> 4. PROPONHA AS SKILLS — Só proponha skill para tarefa que apareceu de verdade no histórico, com o número de ocorrências como evidência. Se a evidência sustentar menos de 3 propostas, proponha menos — não invente demanda para completar número. Para cada uma: nome em kebab-case, quando usar, o que ela faz passo a passo e qual comando eu digito. Diga também se alguma pode rodar sozinha num horário fixo.
>
> 5. ESPERE MEU OK — Me mostre tudo isso como um relatório curto e pare. Não crie nem altere nada.
>
> REGRAS OBRIGATÓRIAS DESTA RODADA:
> - SÓ LEITURA E RELATÓRIO. Não crie skill, não edite nem crie CLAUDE.md, não altere nem apague arquivo nenhum. Se o sistema pedir permissão para ler alguma pasta, peça e espere eu aprovar — não desista nem pule a pasta em silêncio: diga no relatório qual pasta ficou de fora e o que isso muda na análise.
> - Declare na primeira seção: quantas sessões existem, quantas você leu, o período real coberto e quantos projetos diferentes aparecem. Se a amostra for pequena ou pouco representativa, diga isso explicitamente em vez de inflar as conclusões.
> - NÃO reproduza no relatório nenhum segredo, token, senha, chave ou dado pessoal que apareça nos arquivos .jsonl. Refira-se só ao tipo de conteúdo (ex.: "uma chave de API num trecho de código"), nunca ao valor.
> - Antes de propor qualquer skill, confira o que já existe: as pastas em ~/.claude/skills/ e no .claude/skills/ deste projeto, e os arquivos CLAUDE.md (~/.claude/CLAUDE.md e o deste projeto). NÃO proponha skill que duplique uma existente; se uma tarefa repetida já é coberta por algo que existe, diga o quê, em vez de propor outra.
> - Escreva o relatório em português (pt-BR), curto e direto, com estas seções: Amostra lida / Onde estamos errando / O que eu faço na mão / Skills propostas / Limites desta análise.
