import React from "react";
import {
  AbsoluteFill,
  Img,
  OffthreadVideo,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import rough from "roughjs";

// ---------------------------------------------------------------------------
// Template reutilizável de reel vertical (1080x1920, 30fps)
// Duração e cenas parametrizáveis via props:
//   duracaoSegundos (padrão 12) e limitesCenas em segundos (padrão: tempos do 12s)
//   avatarVideo (opcional): arquivo em public/ com vídeo de avatar (ex.: HeyGen),
//   exibido em janela picture-in-picture no canto inferior direito.
// Troque apenas as props (variants/*.json) para gerar uma nova versão.
// Identidade Comandante de IA: navy + cyan.
// Área segura do Instagram respeitada: conteúdo entre y=240 e y=1580,
// margens laterais de 90px (topo e rodapé livres para a UI do app).
// ---------------------------------------------------------------------------

import brand from "../brand.json";
const NAVY_DARK = brand.cores.fundoEscuro;
const NAVY = brand.cores.fundo;
const CYAN = brand.cores.destaque;
const WHITE = brand.cores.texto;
const SOFT = brand.cores.textoSuave;
const MARCA = brand.marca;
const FONT = "'Noto Sans', 'Liberation Sans', Arial, sans-serif";

// "#rrggbb" + alfa -> "rgba(r,g,b,a)", para os tons translúcidos da cor de destaque
function hexToRgba(hex, alpha) {
  const h = hex.replace("#", "");
  const full = h.length === 3 ? h.split("").map((c) => c + c).join("") : h;
  const n = parseInt(full, 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${alpha})`;
}

// --- Rough.js: traços "desenhados à mão", gerados uma vez com seed fixa ---
const gen = rough.generator();

function roughPaths(drawable) {
  return gen.toPaths(drawable).map((p) => p.d);
}

// Sublinhado do gancho (cena 1)
const UNDERLINE_PATHS = roughPaths(
  gen.line(6, 20, 754, 14, {
    stroke: CYAN,
    strokeWidth: 9,
    roughness: 2.2,
    bowing: 2.5,
    seed: 42,
  })
);

// Elipse ao redor de "{brand.slogan}" (cena 3)
const ELLIPSE_PATHS = roughPaths(
  gen.ellipse(450, 95, 860, 170, {
    stroke: CYAN,
    strokeWidth: 7,
    roughness: 1.8,
    seed: 7,
  })
);

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

function fade(frame, start, end) {
  return interpolate(frame, [start, end], [0, 1], clamp);
}

// Entrada e saída suaves de cada cena (fade + leve deslocamento vertical)
function sceneStyle(frame, start, end) {
  const inP = fade(frame, start, start + 12);
  const outP = interpolate(frame, [end - 10, end], [1, 0], clamp);
  const y = interpolate(frame, [start, start + 14], [46, 0], clamp);
  return { opacity: Math.min(inP, outP), transform: `translateY(${y}px)` };
}

function Background({ frame, totalFrames }) {
  const glowX = interpolate(frame, [0, totalFrames], [180, 900], clamp);
  const glowY = interpolate(frame, [0, totalFrames], [420, 1400], clamp);
  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(165deg, ${NAVY} 0%, ${NAVY_DARK} 62%, #04101f 100%)`,
      }}
    >
      {/* grade de pontos sutil */}
      <AbsoluteFill
        style={{
          backgroundImage:
            `radial-gradient(${hexToRgba(CYAN, 0.13)} 3px, transparent 3.5px)`,
          backgroundSize: "72px 72px",
        }}
      />
      {/* brilho cyan que atravessa a tela ao longo do vídeo */}
      <div
        style={{
          position: "absolute",
          left: glowX - 420,
          top: glowY - 420,
          width: 840,
          height: 840,
          borderRadius: "50%",
          background:
            `radial-gradient(circle, ${hexToRgba(CYAN, 0.2)} 0%, ${hexToRgba(CYAN, 0)} 65%)`,
        }}
      />
    </AbsoluteFill>
  );
}

function Kicker({ children, fontSize = 46 }) {
  return (
    <div
      style={{
        fontFamily: FONT,
        fontSize,
        fontWeight: 800,
        letterSpacing: 7,
        textTransform: "uppercase",
        color: CYAN,
      }}
    >
      {children}
    </div>
  );
}

// Cena 1: profissão + dor
function SceneHook({ frame, profissao, gancho, start, end }) {
  if (frame >= end) return null;
  const local = frame - start;
  const draw = fade(local, 26, 58); // sublinhado Rough.js sendo desenhado
  return (
    <AbsoluteFill style={{ padding: "440px 90px 0 90px", ...sceneStyle(frame, start, end) }}>
      <Kicker fontSize={profissao.length > 14 ? 38 : 46}>{profissao}</Kicker>
      <div
        style={{
          marginTop: 56,
          fontFamily: FONT,
          fontSize: 98,
          fontWeight: 900,
          lineHeight: 1.1,
          color: WHITE,
        }}
      >
        {gancho}
      </div>
      <svg
        width="760"
        height="44"
        viewBox="0 0 760 44"
        style={{ marginTop: 34 }}
      >
        {UNDERLINE_PATHS.map((d, i) => (
          <path
            key={i}
            d={d}
            fill="none"
            stroke={CYAN}
            strokeWidth={8}
            strokeLinecap="round"
            pathLength={100}
            strokeDasharray={100}
            strokeDashoffset={100 * (1 - draw)}
          />
        ))}
      </svg>
    </AbsoluteFill>
  );
}

// Cena 2: tarefas para delegar
function SceneTasks({ frame, tarefas, start, end }) {
  if (frame < start || frame >= end) return null;
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ padding: "360px 90px 0 90px", ...sceneStyle(frame, start, end) }}>
      <div
        style={{
          fontFamily: FONT,
          fontSize: 78,
          fontWeight: 900,
          lineHeight: 1.12,
          color: WHITE,
        }}
      >
        {brand.tituloTarefas}
      </div>
      <div style={{ marginTop: 64, display: "flex", flexDirection: "column", gap: 34 }}>
        {tarefas.map((tarefa, i) => {
          const s = spring({
            frame: frame - start - 14 - i * 18,
            fps,
            config: { damping: 16, stiffness: 130, mass: 0.9 },
          });
          const check = fade(frame, start + 26 + i * 18, start + 40 + i * 18);
          return (
            <div
              key={i}
              style={{
                opacity: s,
                transform: `translateX(${interpolate(s, [0, 1], [140, 0])}px)`,
                display: "flex",
                alignItems: "center",
                gap: 32,
                backgroundColor: "rgba(255,255,255,0.07)",
                border: `2px solid ${hexToRgba(CYAN, 0.35)}`,
                borderRadius: 36,
                padding: "42px 44px",
              }}
            >
              <svg width="72" height="72" viewBox="0 0 72 72" style={{ flexShrink: 0 }}>
                <circle cx="36" cy="36" r="31" fill="none" stroke={CYAN} strokeWidth="5" />
                <path
                  d="M22 37 L32 47 L51 26"
                  fill="none"
                  stroke={CYAN}
                  strokeWidth="7"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  pathLength={100}
                  strokeDasharray={100}
                  strokeDashoffset={100 * (1 - check)}
                />
              </svg>
              <div
                style={{
                  fontFamily: FONT,
                  fontSize: 58,
                  fontWeight: 700,
                  lineHeight: 1.18,
                  color: WHITE,
                }}
              >
                {tarefa}
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
}

// Cena 3: marca + slogan
function SceneSlogan({ frame, start, end }) {
  if (frame < start || frame >= end) return null;
  const { fps } = useVideoConfig();
  const pop = spring({
    frame: frame - start - 4,
    fps,
    config: { damping: 13, stiffness: 110, mass: 0.9 },
  });
  const draw = fade(frame, start + 34, start + 66); // elipse Rough.js
  return (
    <AbsoluteFill
      style={{
        padding: "270px 90px 0 90px",
        alignItems: "center",
        ...sceneStyle(frame, start, end),
      }}
    >
      <Img
        src={staticFile("perfil.jpg")}
        alt={MARCA}
        style={{
          width: 500,
          height: 500,
          borderRadius: "50%",
          objectFit: "cover",
          transform: `scale(${interpolate(pop, [0, 1], [0.72, 1])})`,
          opacity: pop,
        }}
      />
      <div
        style={{
          marginTop: 66,
          fontFamily: FONT,
          fontSize: 88,
          fontWeight: 900,
          lineHeight: 1.16,
          textAlign: "center",
          color: WHITE,
        }}
      >
        {brand.fraseMarca}
      </div>
      <div style={{ position: "relative", marginTop: 26, width: 900, height: 190 }}>
        <svg
          width="900"
          height="190"
          viewBox="0 0 900 190"
          style={{ position: "absolute", left: 0, top: 0 }}
        >
          {ELLIPSE_PATHS.map((d, i) => (
            <path
              key={i}
              d={d}
              fill="none"
              stroke={CYAN}
              strokeWidth={7}
              strokeLinecap="round"
              pathLength={100}
              strokeDasharray={100}
              strokeDashoffset={100 * (1 - draw)}
            />
          ))}
        </svg>
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: FONT,
            fontSize: 96,
            fontWeight: 900,
            color: CYAN,
          }}
        >
          {brand.slogan}
        </div>
      </div>
    </AbsoluteFill>
  );
}

// Cena 4: CTA da trilha gratuita
function SceneCta({ frame, start, end }) {
  if (frame < start) return null;
  const { fps } = useVideoConfig();
  const pop = spring({
    frame: frame - start - 30,
    fps,
    config: { damping: 12, stiffness: 120, mass: 0.8 },
  });
  const pulse = 1 + 0.03 * Math.sin(((frame - start) / fps) * Math.PI * 2);
  return (
    <AbsoluteFill
      style={{
        padding: "400px 90px 0 90px",
        alignItems: "center",
        ...sceneStyle(frame, start, end + 30), // sem fade-out: termina no CTA
      }}
    >
      <Kicker>{brand.ctaRotulo}</Kicker>
      <div
        style={{
          marginTop: 48,
          fontFamily: FONT,
          fontSize: 104,
          fontWeight: 900,
          lineHeight: 1.12,
          textAlign: "center",
          color: WHITE,
        }}
      >
        {brand.tituloCta.linha1}
        <br />
        {brand.tituloCta.linha2Antes}<span style={{ color: CYAN }}>{brand.tituloCta.linha2Destaque}</span>
      </div>
      <div
        style={{
          marginTop: 44,
          fontFamily: FONT,
          fontSize: 52,
          fontWeight: 600,
          lineHeight: 1.3,
          textAlign: "center",
          color: SOFT,
        }}
      >
        {brand.subtituloCta.linha1}
        <br />{brand.subtituloCta.linha2}
      </div>
      <div
        style={{
          marginTop: 76,
          opacity: pop,
          transform: `scale(${interpolate(pop, [0, 1], [0.7, 1]) * pulse})`,
          backgroundColor: CYAN,
          color: NAVY_DARK,
          fontFamily: FONT,
          fontSize: 60,
          fontWeight: 900,
          padding: "34px 84px",
          borderRadius: 999,
        }}
      >
        {brand.ctaTexto}
      </div>
      <div
        style={{
          marginTop: 52,
          fontFamily: FONT,
          fontSize: 50,
          fontWeight: 800,
          color: CYAN,
        }}
      >
        {brand.handle}
      </div>
    </AbsoluteFill>
  );
}

// Barra de progresso por cena (acima da área de legenda do Instagram)
function Progress({ frame, bounds }) {
  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        right: 90,
        top: 1640,
        display: "flex",
        gap: 14,
      }}
    >
      {bounds.slice(0, -1).map((b, i) => {
        const p = interpolate(frame, [b, bounds[i + 1]], [0, 1], clamp);
        return (
          <div
            key={i}
            style={{
              flex: 1,
              height: 8,
              borderRadius: 4,
              backgroundColor: "rgba(255,255,255,0.22)",
              overflow: "hidden",
            }}
          >
            <div
              style={{
                width: `${p * 100}%`,
                height: "100%",
                backgroundColor: CYAN,
                borderRadius: 4,
              }}
            />
          </div>
        );
      })}
    </div>
  );
}

// Janela opcional de avatar (ex.: vídeo do HeyGen em public/avatar.mp4).
// Só aparece se a prop avatarVideo for informada; o áudio do avatar é
// ignorado aqui — a narração entra na mixagem final (scripts/mixar-audio.sh).
function AvatarPip({ avatarVideo }) {
  if (!avatarVideo) return null;
  return (
    <div
      style={{
        position: "absolute",
        right: 64,
        bottom: 310,
        width: 320,
        height: 320,
        borderRadius: "50%",
        overflow: "hidden",
        border: `6px solid ${CYAN}`,
        boxShadow: "0 18px 50px rgba(0,0,0,0.45)",
      }}
    >
      <OffthreadVideo
        src={staticFile(avatarVideo)}
        muted
        style={{ width: "100%", height: "100%", objectFit: "cover" }}
      />
    </div>
  );
}

export const Reel = ({
  profissao,
  gancho,
  tarefas,
  duracaoSegundos = 12,
  limitesCenas,
  avatarVideo,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const totalFrames = Math.round(duracaoSegundos * fps);
  // Limites padrão = tempos originais da versão de 12s (em segundos).
  const limites = limitesCenas || [0, 100 / 30, 205 / 30, 290 / 30, 12];
  const bounds = limites.map((s) => Math.round(s * fps));
  return (
    <AbsoluteFill style={{ backgroundColor: NAVY_DARK }}>
      <Background frame={frame} totalFrames={totalFrames} />
      <SceneHook frame={frame} profissao={profissao} gancho={gancho} start={bounds[0]} end={bounds[1]} />
      <SceneTasks frame={frame} tarefas={tarefas} start={bounds[1]} end={bounds[2]} />
      <SceneSlogan frame={frame} start={bounds[2]} end={bounds[3]} />
      <SceneCta frame={frame} start={bounds[3]} end={bounds[4]} />
      <AvatarPip avatarVideo={avatarVideo} />
      <Progress frame={frame} bounds={bounds} />
    </AbsoluteFill>
  );
};
