import React, { useEffect, useRef } from 'react';
import * as THREE from 'three';

function DJStage() {
  const canvasRef = useRef(null);

  useEffect(() => {
    // 初始化Three.js场景
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
    const renderer = new THREE.WebGLRenderer({ canvas: canvasRef.current });

    // 创建DJ模型
    const geometry = new THREE.BoxGeometry();
    const material = new THREE.MeshBasicMaterial({ color: 0x00ff00 });
    const djCube = new THREE.Mesh(geometry, material);
    scene.add(djCube);

    camera.position.z = 5;

    // 动画循环
    function animate() {
      requestAnimationFrame(animate);
      djCube.rotation.x += 0.01;
      djCube.rotation.y += 0.01;
      renderer.render(scene, camera);
    }
    animate();

    // 清理函数
    return () => {
      // 在组件卸载时清理Three.js资源
    };
  }, []);

  return <canvas ref={canvasRef} />;
}

export default DJStage;
