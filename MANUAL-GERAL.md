# Manual Geral da Biblioteca de Skills

## Como criar uma skill nova a partir de um post

1. **Registrar a fonte** em `fontes/<autor>-<tema>.md`: link, autor, data
   do post, o que ele prometia.
2. **Analisar o que é verdade**: conferir a afirmação na fonte primária
   (empresa, documentação, repositório oficial). Separar fato de
   embalagem: muita coisa é real, mas o post exagera no título.
3. **Testar de verdade**: montar o menor teste prático que prova ou
   reprova a técnica, com as melhores ferramentas disponíveis. Anotar
   custo real, tempo e limitações encontradas.
4. **Veredito do Levy**: ele julga pelo resultado visível. Aprovou,
   vira skill. Não aprovou, a fonte fica registrada como testada e
   descartada, com o motivo.
5. **Escrever a skill** em `skills/<nome>/`:
   - `SKILL.md` — o método, em formato Agent Skills (frontmatter com
     `name` e `description`, depois instruções claras e acionáveis).
   - `MANUAL.md` — para o Levy: o que faz, para que serve, como
     trabalhar com ela, o que precisa, custos reais do teste e como
     instalar em outra IA.
   - `references/` — prompts, modelos e material de apoio.
   - `scripts/` — scripts reutilizáveis, quando houver.
   - `PROMPT-PARA-OUTRA-IA.md` — versão em texto puro do método, para
     IAs que não aceitam skills.
6. **Atualizar o índice** no `README.md` e o espaço "Biblioteca de
   Skills" no Muse, na mesma entrega.

## Padrão de qualidade

- Só entra skill **testada de verdade e aprovada pelo Levy**.
- O manual diz o custo real do teste, não estimativa de marketing.
- Limitação de acesso ou adaptação local é dita antes, não depois:
  se o teste replicou o método por outro caminho, isso fica escrito.
- Nada de promessa que a ferramenta não cumpre. Se depende de plano
  pago, o manual diz qual plano e quanto custou no teste.

## Como instalar uma skill em outra IA

### Claude (claude.ai ou aplicativo)
1. Compacte a pasta da skill em ZIP (a pasta com `SKILL.md` dentro).
2. Ative a execução de código em Configurações > Capacidades.
3. Vá em Personalizar > Skills, clique em +, depois em Criar skill.
4. Escolha Enviar uma skill e selecione o ZIP.
5. Deixe a skill ativada. Ela entra sozinha quando o assunto aparecer.

### Claude Code
Copie a pasta da skill para `~/.claude/skills/` (todos os projetos) ou
para `.claude/skills/` dentro de um projeto.

### ChatGPT
Não aceita skill nesse formato. Crie um GPT personalizado ou um Projeto
e cole o conteúdo de `PROMPT-PARA-OUTRA-IA.md` nas instruções. Anexe os
arquivos de `references/` como conhecimento, se quiser.

### Gemini
Crie um Gem e cole o conteúdo de `PROMPT-PARA-OUTRA-IA.md` nas
instruções do Gem.

### Qualquer outra IA
Cole `PROMPT-PARA-OUTRA-IA.md` no início da conversa ou nas instruções
permanentes.

## Observação honesta

A skill é o método, não a ferramenta. Se o método depende de um serviço
externo (gerador de vídeo, API, assinatura), a outra IA precisa ter
acesso a ele ou entregar o material pronto para gerar. Cada `MANUAL.md`
diz exatamente o que a skill precisa para funcionar.
