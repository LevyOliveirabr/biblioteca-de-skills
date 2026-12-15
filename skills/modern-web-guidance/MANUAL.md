# Manual — Modern Web Guidance (apoio)

## O que é

Conjunto de guias curados pelos times do Chrome, Edge, Firefox
e MDN ensinando agente de código a usar a plataforma web moderna:
formulário, acessibilidade, layout responsivo, performance e
compatibilidade. Na Biblioteca do Levy entra como **skill de
apoio com regras próprias**, não como instalação automática.

## Quando usar

Página ou espaço que vai para uso real — captura da trilha, loja
do Toque de Axé, dashboard, formulário de lead. Protótipo
descartável não precisa.

## Regras do Levy

Telemetria sempre desligada, versão fixada (nada de `@latest`
cego), sem allowlist permanente, atribuição só quando um guia
mudar decisão relevante, recurso moderno só onde ajuda.

## Como foi testado

Caso 003 do Caçador (15/12/2026): mesma página de captura
fictícia em duas versões. Visual praticamente igual; a guiada
ganhou em formulário (erro só após interação, autofill),
acessibilidade (ARIA sincronizado, foco, anúncio de erro) e
responsivo (container query, dvh, clamp). Custo: +50% de
código numa página simples, ainda ínfimo. Limite: CLI não foi
executado no teste por regra de segurança; conteúdo dos guias
foi aplicado manualmente.

## Origem

Reel do @lowcodepedro; projeto GoogleChrome/modern-web-guidance
v1.0.5, Apache 2.0 (código) e CC BY 4.0 (guias). Também vira
aula do Comandante: antes de pedir a página, mande o agente
consultar a plataforma.
