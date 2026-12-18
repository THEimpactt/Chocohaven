"use client";

import { ContactShadows, Environment, Lightformer, OrbitControls, useGLTF } from "@react-three/drei";
import { Canvas, useThree } from "@react-three/fiber";
import { Suspense, useEffect, useLayoutEffect, useMemo, type MutableRefObject } from "react";
import * as THREE from "three";
import { clone as cloneSkeleton } from "three/examples/jsm/utils/SkeletonUtils.js";
import type { OrbitControls as OrbitControlsImpl } from "three/examples/jsm/controls/OrbitControls.js";
import { SceneErrorBoundary, useWebGLSupport } from "@/components/three/scene-utils";
import type { MenuItem } from "@/lib/menu";

export type ViewerActions = {
  rotate: (direction: number) => void;
  zoom: (factor: number) => void;
  reset: () => void;
};

function disposeObject(object: THREE.Object3D) {
  object.traverse((child) => {
    if (!(child instanceof THREE.Mesh)) return;
    child.geometry.dispose();
    const materials = Array.isArray(child.material) ? child.material : [child.material];
    materials.forEach((material) => material.dispose());
  });
}

const modelUsers = new Map<string, number>();

function retainModel(url: string) {
  modelUsers.set(url, (modelUsers.get(url) ?? 0) + 1);
}

function releaseModel(url: string, object: THREE.Object3D) {
  const users = Math.max(0, (modelUsers.get(url) ?? 1) - 1);
  if (users > 0) modelUsers.set(url, users);
  else modelUsers.delete(url);
  queueMicrotask(() => {
    if (modelUsers.has(url)) return;
    disposeObject(object);
    useGLTF.clear(url);
  });
}

function Model({ item, onReady }: { item: MenuItem; onReady: () => void }) {
  const gltf = useGLTF(item.model);
  const object = useMemo(() => cloneSkeleton(gltf.scene), [gltf.scene]);
  const camera = useThree((state) => state.camera);
  const controls = useThree((state) => state.controls) as unknown as OrbitControlsImpl | null;

  useMemo(() => {
    object.traverse((child) => {
      if (child instanceof THREE.Mesh) {
        child.castShadow = true;
        child.receiveShadow = true;
        const materials = Array.isArray(child.material) ? child.material : [child.material];
        materials.forEach((material) => { material.envMapIntensity = 0.55; });
      }
    });
    return object;
  }, [object]);

  useLayoutEffect(() => {
    if (!controls) return;
    object.updateMatrixWorld(true);
    const box = new THREE.Box3().setFromObject(object);
    const size = box.getSize(new THREE.Vector3());
    const center = box.getCenter(new THREE.Vector3());
    const maxDimension = Math.max(size.x, size.y, size.z);
    const perspective = camera as THREE.PerspectiveCamera;
    const distance = maxDimension / (2 * Math.tan(THREE.MathUtils.degToRad(perspective.fov / 2))) * 1.25;
    const target = new THREE.Vector3(center.x, center.y * 0.94, center.z);
    const direction = new THREE.Vector3(1.25, 0.78, 1.65).normalize();
    camera.position.copy(target).addScaledVector(direction, distance);
    perspective.near = Math.max(0.01, distance / 100);
    perspective.far = distance * 100;
    perspective.updateProjectionMatrix();
    controls.target.copy(target);
    controls.update();
    controls.saveState();
    onReady();
  }, [object, camera, controls, onReady]);

  useEffect(() => {
    retainModel(item.model);
    return () => releaseModel(item.model, object);
  }, [object, item.model]);

  return <primitive object={object} dispose={null} />;
}

function ControlBridge({ actionsRef }: { actionsRef: MutableRefObject<ViewerActions | null> }) {
  const camera = useThree((state) => state.camera);
  const controls = useThree((state) => state.controls) as unknown as OrbitControlsImpl | null;
  useEffect(() => {
    if (!controls) return;
    actionsRef.current = {
      rotate: (direction) => {
        const offset = camera.position.clone().sub(controls.target);
        offset.applyAxisAngle(new THREE.Vector3(0, 1, 0), direction * Math.PI / 8);
        camera.position.copy(controls.target).add(offset);
        camera.lookAt(controls.target);
        controls.update();
      },
      zoom: (factor) => {
        const offset = camera.position.clone().sub(controls.target);
        const length = THREE.MathUtils.clamp(offset.length() * factor, 1.1, 11);
        offset.setLength(length);
        camera.position.copy(controls.target).add(offset);
        controls.update();
      },
      reset: () => controls.reset(),
    };
    return () => { actionsRef.current = null; };
  }, [camera, controls, actionsRef]);
  return null;
}

function Scene({ item, onReady, actionsRef }: { item: MenuItem; onReady: () => void; actionsRef: MutableRefObject<ViewerActions | null> }) {
  return (
    <>
      <ambientLight intensity={0.8} />
      <directionalLight position={[-3, 5, 4]} intensity={3.1} color="#fff0d8" castShadow shadow-mapSize={[1024, 1024]} />
      <directionalLight position={[4, 2, -3]} intensity={1.0} color="#e6edff" />
      <Environment resolution={128} frames={1}>
        <Lightformer form="rect" intensity={2} position={[0, 5, -5]} scale={[8, 8, 1]} />
        <Lightformer form="rect" intensity={1.3} position={[-5, 1, 2]} scale={[4, 6, 1]} />
      </Environment>
      <Suspense fallback={null}><Model key={item.id} item={item} onReady={onReady} /></Suspense>
      <ControlBridge actionsRef={actionsRef} />
      <OrbitControls makeDefault enableDamping dampingFactor={0.075} minDistance={1.1} maxDistance={11} minPolarAngle={0.12} maxPolarAngle={Math.PI / 2.04} enablePan screenSpacePanning />
      <ContactShadows position={[0, -0.008, 0]} scale={9} opacity={0.42} blur={2.7} far={3.5} color="#3a2415" />
    </>
  );
}

export function ModelViewer({ item, onReady, onUnavailable, actionsRef, active }: {
  item: MenuItem;
  onReady: () => void;
  onUnavailable: () => void;
  actionsRef: MutableRefObject<ViewerActions | null>;
  active: boolean;
}) {
  const supported = useWebGLSupport();
  useEffect(() => { if (supported === false) onUnavailable(); }, [supported, onUnavailable]);
  if (supported !== true) return null;
  return (
    <SceneErrorBoundary fallback={null} onError={onUnavailable}>
      <Canvas
        shadows
        dpr={[1, 1.6]}
        frameloop={active ? "always" : "demand"}
        camera={{ position: [3.4, 2.0, 4.4], fov: 35, near: 0.01, far: 100 }}
        gl={{ antialias: true, alpha: true, powerPreference: "high-performance", toneMapping: THREE.ACESFilmicToneMapping }}
        onCreated={({ gl }) => { gl.toneMappingExposure = 1.03; }}
      >
        <Scene item={item} onReady={onReady} actionsRef={actionsRef} />
      </Canvas>
    </SceneErrorBoundary>
  );
}
