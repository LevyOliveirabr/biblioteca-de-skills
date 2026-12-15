# Fonte — Reel do @wellpires.ai (3 skills de motion)

- **Link:** https://www.instagram.com/reel/DggMDF1KAsF/
- **Autor:** Well Pires (@wellpires.ai)
- **Analisado em:** 14/12/2026, a pedido do Levy (Teste de Ideias)
- **Testado em:** 14/12/2026, Caso 001 do Caçador de Skills
- **Status:** 1 aprovada (Vox Explainer), 2 não aprovadas

## O que o post prometia

Melhorar motions em "10x" com Claude usando três skills: Vox
Explainer, Papercraft e One Take. CTA: comentar "skills".

## O que era verdade

- As três skills são reais. O "10x" não tem antes/depois nem teste
  controlado: embalagem de reel, meio invalidado.
- Vox Explainer (charlie947/motion-graphics-skills) e Papercraft
  (xikhar/papercraft) são MIT. One Take (feitangyuan/onetake) é
  PolyForm Noncommercial: uso comercial proibido sem licença.

## O que foi testado

Mesmo tema nas três (kit de banho de ervas do Toque de Axé),
auditoria antes de executar, pasta isolada, sem instalação global,
sem dado real, custo de API zero, áudio sintetizado localmente.

- **Vox Explainer** — 30 s, 10 cenas, 1080x1920/24 fps, render
  ~53 s. Explicativo completo e legível. **Aprovado por Levy.**
- **Papercraft** — 12 s, maquete pop-up linda, mas render de
  14 min 38 s em 540x960 nesta máquina sem GPU e placas pequenas
  na prova. **Não aprovado** (pode voltar se houver GPU/render
  rápido e enquadramento mais perto).
- **One Take** — 18 s, ritmo e continuidade excelentes, mas
  licença não comercial. **Descartado como ferramenta**; fica só
  o princípio de um elemento carregando a história, para recriar
  com código próprio.

## Veredito do Levy (14/12/2026)

"Aprovo só o Vox Explainer." Virou a skill `vox-explainer` nesta
biblioteca, com conversa própria de execução. Papercraft e One
Take não entram; este registro evita testar de novo à toa.

Provas e relatório: `~/workspace/your_files/cacador-de-skills-caso-001/`
