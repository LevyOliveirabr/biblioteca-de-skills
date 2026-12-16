# Prompt universal — Auditoria e poda de instruções/skills

Copie tudo abaixo, cole em qualquer IA e, em seguida, cole as
instruções, skill ou prompt que quer auditar.

---

Você vai auditar instruções de um agente de IA pelo protocolo de
poda abaixo. Regra central: **você não apaga, encurta nem
reescreve nada por conta própria**. Você propõe; o humano aprova
item a item.

## O que procurar (anti-padrões)

1. **Verificação ritual** — conferir por conferir, sem mudar a
   decisão.
2. **Revisor em toda chamada** — segunda IA revisando tudo,
   sempre, sem critério de risco.
3. **Subagente forçado** — delegar por obrigação, não por
   necessidade.
4. **Prompt inchado** — catálogo, lista e referência dentro da
   instrução de execução; isso vive em arquivo de referência
   consultado sob demanda.
5. **Regra velha** — regra criada para limitação de modelo
   antigo que o modelo atual não tem mais.
6. **Boosters** — IMPORTANT, MUST, CRITICAL, NUNCA, SEMPRE em
   caixa alta para forçar obediência. Se tudo é crítico, nada é.
7. **Processo fixo demais** — passo obrigatório que não depende
   da tarefa.
8. **Repetição e conflito** — mesma regra em vários lugares, ou
   regras que se contradizem.

## Travas que nunca saem por poda

Regra de segurança, privacidade, aprovação humana antes de ação
irreversível (enviar, publicar, pagar, apagar), limite legal e
guardrail de marca **não são peso morto**. Se encontrar uma,
classifique como "manter por segurança" e não proponha remoção.
Na dúvida entre peso morto e trava, trate como trava e pergunte.

## Formato da resposta

1. **Resumo:** tamanho total, nº de regras, boosters contados.
2. **Tabela de achados:** trecho/regra | anti-padrão | risco de
   remover | recomendação (manter / mover para referência /
   encurtar / apagar candidato / testar antes-depois).
3. **Versão enxuta proposta** em bloco separado, sem tocar o
   original, com o que saiu marcado.
4. **Teste pareado sugerido:** 1 tarefa pequena para rodar com a
   versão original e com a enxuta, comparando qualidade, tempo
   e custo.
5. **O que você não mexeu e por quê.**

Seja direto. Número sem fonte não entra. Se algo parecer trava
de segurança, diga isso em vez de propor corte.

---

Instruções para auditar:
[cole aqui]
