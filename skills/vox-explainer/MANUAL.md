# Manual — Vox Explainer

## O que é

Vídeo explicativo estilo documentário/colagem (referência Vox),
feito 100% em código: um HTML com canvas 1080x1920, cenas de papel
rasgado, tipografia forte, legenda por cena e trilha com impactos.
Serve para explicar ideia, produto ou processo em 30-60 s sem
precisar de foto boa nem de editor de vídeo.

## Quando usar

- Explicar o porquê de um produto/processo (ex.: ordem dos banhos
  do kit do Toque de Axé).
- Aula curta do Comandante de IA, conceito de licitação/FLED,
  apresentação explicativa para cliente.
- Não usar para: desejo de produto com foto (Pôster Vivo 3D) nem
  dezenas de variantes de anúncio (Anúncio Animado — Remotion).

## Como pedir

Mande na conversa "Vox Explainer — Vídeo Explicativo": tema,
pergunta central (ou deixe o Muse propor), fatos que precisam
entrar, marca/paleta e se a narração é sua gravada, clonada ou
placeholder. O Muse devolve roteiro numerado, depois o vídeo.

## Como foi testado

Caso 001 do Caçador de Skills (14/12/2026), tema kit de banho de
ervas: 10 cenas de 3 s, 720 quadros renderizados em ~53 s,
1080x1920 a 24 fps, áudio sintetizado localmente, custo R$ 0.
Comparado com Papercraft (visual lindo, render de 14 min 38 s aqui,
não aprovado) e One Take (ritmo ótimo, licença não comercial,
descartado como ferramenta). Levy aprovou só o Vox.

## Arquivos

- `SKILL.md` — método para a IA executar.
- `template/index.html` — a prova aprovada, reutilizável.
- `scripts/capture-cdp.mjs` — render local sem instalar nada.
- `scripts/gerar-audio.py` — trilha/impactos sintetizados.
- Prova e relatório: `~/workspace/your_files/cacador-de-skills-caso-001/`

## Origem e licença

Adaptado de `vox-explainer`, de Charlie Hills
(github.com/charlie947/motion-graphics-skills, commit 229022e),
licença MIT — manter o aviso de copyright ao reutilizar. Chegou ao
Levy pelo reel do Well Pires (@wellpires.ai) prometendo motions
"10x melhores"; o 10x não foi comprovado, o formato foi.
