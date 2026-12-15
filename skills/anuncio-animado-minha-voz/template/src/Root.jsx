import React from "react";
import { Composition } from "remotion";
import { Reel } from "./Reel.jsx";

const FPS = 30;

export const RemotionRoot = () => {
  return (
    <Composition
      id="ReelComandante"
      component={Reel}
      // A duração real vem da prop duracaoSegundos (padrão 12s);
      // calculateMetadata ajusta durationInFrames a cada render.
      durationInFrames={12 * FPS}
      fps={FPS}
      width={1080}
      height={1920}
      calculateMetadata={({ props }) => ({
        durationInFrames: Math.round((props.duracaoSegundos || 12) * FPS),
      })}
      defaultProps={{
        profissao: "Contador",
        gancho: "Fechamento do mês tomando suas noites?",
        tarefas: [
          "Resumir documentos",
          "Organizar dados em planilha",
          "Rascunhar e-mails a clientes",
        ],
        duracaoSegundos: 12,
      }}
    />
  );
};
