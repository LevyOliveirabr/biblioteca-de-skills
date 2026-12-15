# Caso 003 — Modern Web Guidance

Origem: reel do @lowcodepedro (CTA "comenta SITE" — não comentamos).
Projeto: GoogleChrome/modern-web-guidance, versão 1.0.5,
commit f86bda7 de 14/12/2026, mantido por Chrome, Edge, Firefox
e MDN + comunidade. Custo do teste: R$ 0. Nada publicado.

## Auditoria

- **O que é:** skill + CLI que busca guias curados de plataforma
  web moderna (284 recursos, 212 casos de uso no README atual;
  242 arquivos de guia no checkout) e injeta o guia certo no
  contexto do agente antes de ele escrever HTML/CSS/JS.
- **Licenças:** código Apache 2.0; guias CC BY 4.0. Confirmado no
  README e no LICENSE.
- **Node:** >= 22 (aqui temos 24). CLI zero-dependência, busca
  local offline depois de cacheado.
- **Telemetria:** anônima por padrão quando online — contagem de
  instalação, nome do agente, IDs de guias e consultas de busca
  do agente; prompts crus não são coletados, segundo o README.
  Opt-out oficial: `--telemetry=false`, `"telemetry": false` no
  `.mwgrc` ou `DISABLE_TELEMETRY=1`. **No nosso uso: sempre desligada.**
- **SKILL.md:** manda buscar primeiro em toda tarefa de UI, rodar
  via `npx -y modern-web-guidance@latest` e até pede allowlist do
  comando e menção de atribuição na resposta. É instrução
  comportamental forte: adotar como está significa o agente
  consultar a ferramenta em toda página/espaço. Isso custa tempo
  e tokens em tarefa trivial.
- **Benchmark do fabricante:** 54%→93% e 55%→92% em tarefas
  próprias. Direção plausível e repetida; número exato não é
  auditoria independente.
- **Limite do teste:** por regra de segurança do ambiente, não
  executei o CLI nem instalei nada; auditei o texto (README,
  SKILL.md, licenças, guias) e apliquei manualmente os guias
  relevantes à versão guiada. Ou seja: testei o **conteúdo** dos
  guias, não a experiência de instalação/busca automática.

## Teste: mesma página, duas versões

Briefing idêntico: captura fictícia da trilha gratuita "Comande a
IA em 7 Dias", mesmo conteúdo, sem depoimento inventado, sem
publicar. Arquivos ao lado deste relatório:
`baseline-captura.html` e `guiada-captura.html` — abra os dois e
compare, inclusive no celular e só com teclado (Tab).

| Critério | Baseline (jeito rápido) | Guiada (guias aplicados) |
|---|---|---|
| Visual | navy/ciano, limpo | praticamente idêntico |
| Peso | 3.887 bytes | 5.826 bytes (+50%, ainda ínfimo) |
| JS | 16 linhas, validação manual | 29 linhas, ponte ARIA |
| Semântica | divs | main/section/aria-labelledby |
| Formulário | placeholder, erro só no envio, alert | required + :user-invalid (erro só após interação), autocomplete, inputmode, enterkeyhint |
| Acessibilidade | label ok; sem foco visível próprio, erro só visual | aria-invalid sincronizado, erro anunciado (aria-live), foco no 1º campo inválido, :focus-visible, erro com ícone+texto |
| Responsivo | media query 820px, vh, px fixo | container query, dvh, clamp() com zoom até 200% |
| Extras nativos | nenhum | details/summary FAQ, color-scheme, oklch, text-wrap balance, reduced-motion |

Guias aplicados na versão guiada: `required-field-feedback`,
`accessible-error-announcement`, `responsive-design`,
`autofill-sign-up-form` (princípios), lidos no checkout.

## Leitura honesta

- O ganho real não é visual: é **formulário e acessibilidade**.
  Erro que só aparece depois da interação, leitor de tela
  avisado, autofill funcionando e teclado bem tratado são coisas
  que agente escrevendo rápido costuma pular — eu pulei no
  baseline de propósito, e é o padrão que vejo em página gerada.
- O custo também é real: +50% de código numa página simples e
  mais tempo/tokens consultando guias. Em página descartável,
  não compensa. Em página de captura que vai receber tráfego
  pago, compensa fácil: cada campo maltratado é lead perdido.
- Não resolve marca, copy, oferta nem conversão. "Acabou web
  designer / nunca mais gastar com site" segue meio invalidado.
- Para os espaços do Muse, o valor é o mesmo: formulário, foco,
  responsivo e fallback corretos sem eu lembrar de tudo de cabeça.

## Recomendação

**Adotar como skill de apoio com regras nossas**, não como está:

1. Consultar só em página/espaço/formulário que vai para uso real
   (captura, loja, dashboard), não em protótipo descartável.
2. Telemetria sempre desligada (`DISABLE_TELEMETRY=1`).
3. Versão fixada, nada de `@latest` cego nem allowlist permanente
   sem auditoria de atualização.
4. Sem menção obrigatória de atribuição em toda resposta; citar
   quando o guia mudar uma decisão relevante.
5. Vira aula do Comandante: "antes de pedir a página, mande o
   agente consultar a plataforma" — mesmo princípio do Caçador.

Se Levy aprovar, registro na Biblioteca como skill de apoio
(checklist de uso + regras acima) e crio conversa de execução
para páginas. Nada registrado ainda.
