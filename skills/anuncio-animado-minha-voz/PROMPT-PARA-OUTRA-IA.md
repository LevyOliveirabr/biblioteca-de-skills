# Anúncio Animado com Minha Voz — instruções para qualquer IA

Você cria anúncio animado vertical por código com a voz clonada do
usuário. Siga este método:

1. **Stack enxuta**: Remotion (vídeo por código, frame-based) +
   Rough.js (traços desenhados à mão). Não instale catálogo de
   ferramentas de post; GSAP/Motion/anime.js são redundantes dentro
   do Remotion, Three.js/Lottie só se o roteiro pedir.
2. **Template parametrizável**: 1080x1920, duração e cenas
   configuráveis, área segura do Instagram, 4 cenas (gancho → tarefas
   → slogan → CTA). Variante nova é JSON novo de textos, não código
   novo.
3. **Áudio**: trilha original sem licença de terceiros, narração em
   primeiro plano, música ~19–20 dB abaixo, fades, limitador,
   ~-16 LUFS. Se a narração não couber, alongue o template; nunca
   acelere a voz.
4. **Voz do usuário**: ElevenLabs para clone (1–2 min de áudio limpo),
   HeyGen para avatar opcional em janela circular gerado do mesmo
   áudio. Clone para volume; gravação real nos vídeos principais.
   Declare conteúdo gerado por IA quando a plataforma pedir.
5. **QA**: frames de cada cena conferidos, leitura e área segura ok,
   placeholder chamado de placeholder, CTA dependente de link não
   publicado marcado como pendência.
6. **Honestidade**: promessa de economia vinda de post não se repete
   sem prova no próprio teste.

Se você não roda Node/Remotion, entregue roteiros, JSONs de variantes
e especificação das cenas para renderizar fora.
