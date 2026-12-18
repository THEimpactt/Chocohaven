"use client";

import { ContactShadows, Environment, Lightformer, useGLTF } from "@react-three/drei";
import { Canvas, useFrame } from "@react-three/fiber";
import { useEffect, useRef } from "react";
import * as THREE from "three";
import { SceneErrorBoundary, useWebGLSupport } from "@/components/three/scene-utils";

const MODEL = "/models/cake-lotus-cake.glb";

function LotusModel({ reducedMotion, onReady }: { reducedMotion: boolean; onReady: () => void }) {
  const { scene } = useGLTF(MODEL);
  const group = useRef<THREE.Group>(null);
  useEffect(() => onReady(), [onReady]);
  useFrame((state) => {
    if (!group.current) return;
    const time = state.clock.elapsedTime;
    group.current.rotation.y = reducedMotion ? 0.42 : 0.42 + time * 0.11;
    group.current.position.y = -0.58 + (reducedMotion ? 0 : Math.sin(time * 0.72) * 0.035);
  });
  return (
    <group ref={group} position={[0, -0.58, 0]} rotation={[0, 0.42, 0]} dispose={null}>
      <primitive object={scene} />
    </group>
  );
}

function Scene({ reducedMotion, onReady }: { reducedMotion: boolean; onReady: () => void }) {
  return (
    <>
      <ambientLight intensity={0.85} />
      <directionalLight position={[-3, 5, 4]} intensity={3.2} color="#fff0d8" castShadow />
      <directionalLight position={[4, 2, -3]} intensity={1.1} color="#e6edff" />
      <Environment resolution={128} frames={1}>
        <Lightformer form="rect" intensity={2} position={[0, 5, -5]} scale={[8, 8, 1]} />
        <Lightformer form="rect" intensity={1.4} position={[-5, 1, 2]} scale={[4, 6, 1]} />
      </Environment>
      <LotusModel reducedMotion={reducedMotion} onReady={onReady} />
      <ContactShadows position={[0, -0.6, 0]} scale={8} opacity={0.48} blur={2.6} far={3.2} color="#000000" />
    </>
  );
}

export default function HeroScene({ reducedMotion, onReady, onUnavailable, active }: { reducedMotion: boolean; onReady: () => void; onUnavailable: () => void; active: boolean }) {
  const supported = useWebGLSupport();
  useEffect(() => { if (supported === false) onUnavailable(); }, [supported, onUnavailable]);
  if (supported !== true) return null;
  return (
    <SceneErrorBoundary fallback={null} onError={onUnavailable}>
      <Canvas
        shadows
        dpr={[1, 1.25]}
        frameloop={active && !reducedMotion ? "always" : "demand"}
        camera={{ position: [3.4, 2.0, 4.4], fov: 35, near: 0.01, far: 100 }}
        gl={{ antialias: true, alpha: true, powerPreference: "high-performance", toneMapping: THREE.ACESFilmicToneMapping }}
        style={{ touchAction: "pan-y" }}
      >
        <Scene reducedMotion={reducedMotion} onReady={onReady} />
      </Canvas>
    </SceneErrorBoundary>
  );
}
