/**
 * CarBot 3D Vehicle Graphics Engine
 * Built with Three.js for interactive WebGL automotive inspection.
 * Owner: Arshid Ahmad Malik
 */

(function() {
  'use strict';

  let scene, camera, renderer, carGroup;
  let targetRotationY = 0;
  let isDragging = false;
  let previousMouseX = 0;
  let animationFrameId;

  // Hotspot Camera Targets [x, y, z, lookAtX, lookAtY, lookAtZ]
  const HOTSPOTS = {
    overview: { cam: [0, 2.2, 5.8], look: [0, 0.4, 0], desc: "Full aerodynamic profile overview." },
    engine: { cam: [0, 1.8, 2.8], look: [0, 0.5, 1.2], desc: "Twin-turbocharged powertrain bay & cooling system." },
    wheels: { cam: [2.8, 0.8, 1.5], look: [1.2, 0.4, 1.2], desc: "Cross-drilled carbon ceramic brakes & alloy rims." },
    aero: { cam: [0, 2.0, -4.5], look: [0, 0.6, -1.5], desc: "Carbon fiber active aerodynamic spoiler & rear diffuser." },
    cockpit: { cam: [1.5, 1.8, 0.2], look: [0, 0.7, 0], desc: "Telemetry heads-up display & digital instrument cluster." }
  };

  let currentCamTarget = HOTSPOTS.overview.cam;
  let currentLookTarget = HOTSPOTS.overview.look;

  function init3DCar() {
    const container = document.getElementById('cb-3d-canvas-container');
    if (!container) return;

    // Check WebGL Support
    if (!window.WebGLRenderingContext) {
      showFallback();
      return;
    }

    try {
      // 1. Scene
      scene = new THREE.Scene();
      scene.fog = new THREE.FogExp2(0x080c14, 0.04);

      // 2. Camera
      const width = container.clientWidth || window.innerWidth;
      const height = container.clientHeight || window.innerHeight;
      camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 100);
      camera.position.set(currentCamTarget[0], currentCamTarget[1], currentCamTarget[2]);

      // 3. Renderer
      renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
      renderer.setSize(width, height);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      renderer.shadowMap.enabled = true;
      renderer.shadowMap.type = THREE.PCFSoftShadowMap;
      container.appendChild(renderer.domElement);

      // 4. Lighting Rig
      const ambientLight = new THREE.AmbientLight(0xffffff, 0.8);
      scene.add(ambientLight);

      const mainLight = new THREE.DirectionalLight(0x00e5ff, 2.2);
      mainLight.position.set(5, 8, 5);
      mainLight.castShadow = true;
      mainLight.shadow.mapSize.width = 1024;
      mainLight.shadow.mapSize.height = 1024;
      scene.add(mainLight);

      const rimLight = new THREE.DirectionalLight(0x0070f3, 2.0);
      rimLight.position.set(-6, 4, -5);
      scene.add(rimLight);

      const groundLight = new THREE.DirectionalLight(0xffffff, 0.4);
      groundLight.position.set(0, -3, 0);
      scene.add(groundLight);

      // 5. Ground Grid & Shadow Plane
      const groundGeo = new THREE.PlaneGeometry(30, 30);
      const groundMat = new THREE.MeshStandardMaterial({
        color: 0x070b12,
        roughness: 0.8,
        metalness: 0.2
      });
      const ground = new THREE.Mesh(groundGeo, groundMat);
      ground.rotation.x = -Math.PI / 2;
      ground.position.y = -0.05;
      ground.receiveShadow = true;
      scene.add(ground);

      const gridHelper = new THREE.GridHelper(24, 24, 0x00e5ff, 0x162235);
      gridHelper.position.y = -0.04;
      scene.add(gridHelper);

      // 6. Build High-End Procedural PBR Sports Vehicle
      buildCarModel();

      // 7. Event Listeners
      setupInteraction(container);

      // 8. Start Render Loop
      animate();

    } catch (err) {
      console.warn("3D WebGL initialization error:", err);
      showFallback();
    }
  }

  function buildCarModel() {
    carGroup = new THREE.Group();

    // Automotive Paint Material (Electric Cyan with metallic clearcoat)
    const paintMat = new THREE.MeshStandardMaterial({
      color: 0x00d2f0,
      metalness: 0.88,
      roughness: 0.16
    });

    const carbonMat = new THREE.MeshStandardMaterial({
      color: 0x121720,
      metalness: 0.4,
      roughness: 0.5
    });

    const glassMat = new THREE.MeshStandardMaterial({
      color: 0x081324,
      metalness: 0.9,
      roughness: 0.05,
      transparent: true,
      opacity: 0.72
    });

    const chromeMat = new THREE.MeshStandardMaterial({
      color: 0xffffff,
      metalness: 0.98,
      roughness: 0.1
    });

    const tireMat = new THREE.MeshStandardMaterial({
      color: 0x181818,
      roughness: 0.9,
      metalness: 0.1
    });

    const headlightMat = new THREE.MeshBasicMaterial({ color: 0x80f5ff });
    const taillightMat = new THREE.MeshBasicMaterial({ color: 0xff2a45 });

    // Lower Chassis
    const chassisGeo = new THREE.BoxGeometry(2.1, 0.42, 4.4);
    const chassis = new THREE.Mesh(chassisGeo, paintMat);
    chassis.position.y = 0.45;
    chassis.castShadow = true;
    chassis.receiveShadow = true;
    carGroup.add(chassis);

    // Sculpted Hood & Nose
    const noseGeo = new THREE.CylinderGeometry(0.95, 1.05, 1.2, 16, 1, false, -Math.PI / 2, Math.PI);
    const nose = new THREE.Mesh(noseGeo, paintMat);
    nose.rotation.z = Math.PI / 2;
    nose.rotation.y = Math.PI;
    nose.position.set(0, 0.45, 2.1);
    nose.castShadow = true;
    carGroup.add(nose);

    // Cabin & Roof
    const cabinGeo = new THREE.BoxGeometry(1.68, 0.55, 2.1);
    const cabin = new THREE.Mesh(cabinGeo, paintMat);
    cabin.position.set(0, 0.85, -0.15);
    cabin.castShadow = true;
    carGroup.add(cabin);

    // Windshield (Front)
    const windshieldGeo = new THREE.PlaneGeometry(1.6, 0.65);
    const windshield = new THREE.Mesh(windshieldGeo, glassMat);
    windshield.rotation.x = -Math.PI / 3.6;
    windshield.position.set(0, 0.88, 0.95);
    carGroup.add(windshield);

    // Rear Window
    const rearWindowGeo = new THREE.PlaneGeometry(1.5, 0.65);
    const rearWindow = new THREE.Mesh(rearWindowGeo, glassMat);
    rearWindow.rotation.x = Math.PI / 3.4;
    rearWindow.rotation.y = Math.PI;
    rearWindow.position.set(0, 0.88, -1.25);
    carGroup.add(rearWindow);

    // Side Windows
    const sideWinGeo = new THREE.PlaneGeometry(1.85, 0.45);
    const sideWinL = new THREE.Mesh(sideWinGeo, glassMat);
    sideWinL.rotation.y = Math.PI / 2;
    sideWinL.position.set(-0.85, 0.85, -0.15);
    carGroup.add(sideWinL);

    const sideWinR = sideWinL.clone();
    sideWinR.rotation.y = -Math.PI / 2;
    sideWinR.position.set(0.85, 0.85, -0.15);
    carGroup.add(sideWinR);

    // Front Aerodynamic Splitter (Carbon)
    const splitterGeo = new THREE.BoxGeometry(2.15, 0.08, 0.6);
    const splitter = new THREE.Mesh(splitterGeo, carbonMat);
    splitter.position.set(0, 0.18, 2.2);
    carGroup.add(splitter);

    // Rear Carbon Spoiler Wing
    const spoilerGeo = new THREE.BoxGeometry(2.0, 0.06, 0.35);
    const spoiler = new THREE.Mesh(spoilerGeo, carbonMat);
    spoiler.position.set(0, 1.25, -2.15);
    carGroup.add(spoiler);

    const spoilerStandL = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.3, 0.15), carbonMat);
    spoilerStandL.position.set(-0.65, 1.1, -2.15);
    carGroup.add(spoilerStandL);

    const spoilerStandR = spoilerStandL.clone();
    spoilerStandR.position.x = 0.65;
    carGroup.add(spoilerStandR);

    // Headlights (LED Neon)
    const headlightGeo = new THREE.BoxGeometry(0.35, 0.12, 0.15);
    const hlLeft = new THREE.Mesh(headlightGeo, headlightMat);
    hlLeft.position.set(-0.75, 0.52, 2.2);
    carGroup.add(hlLeft);

    const hlRight = hlLeft.clone();
    hlRight.position.x = 0.75;
    carGroup.add(hlRight);

    // Taillights (Neon Red Bar)
    const taillightGeo = new THREE.BoxGeometry(1.8, 0.1, 0.1);
    const taillight = new THREE.Mesh(taillightGeo, taillightMat);
    taillight.position.set(0, 0.55, -2.2);
    carGroup.add(taillight);

    // 4 Wheels (Tire + Chrome Rim + Blue Caliper)
    const wheelPositions = [
      [-1.12, 0.38, 1.35],
      [1.12, 0.38, 1.35],
      [-1.12, 0.38, -1.35],
      [1.12, 0.38, -1.35]
    ];

    wheelPositions.forEach(pos => {
      const wheelGroup = new THREE.Group();
      wheelGroup.position.set(pos[0], pos[1], pos[2]);

      // Tire
      const tireGeo = new THREE.CylinderGeometry(0.38, 0.38, 0.28, 24);
      const tire = new THREE.Mesh(tireGeo, tireMat);
      tire.rotation.z = Math.PI / 2;
      tire.castShadow = true;
      wheelGroup.add(tire);

      // Rim
      const rimGeo = new THREE.CylinderGeometry(0.24, 0.24, 0.29, 12);
      const rim = new THREE.Mesh(rimGeo, chromeMat);
      rim.rotation.z = Math.PI / 2;
      wheelGroup.add(rim);

      // Brake Disc
      const discGeo = new THREE.CylinderGeometry(0.2, 0.2, 0.05, 16);
      const disc = new THREE.Mesh(discGeo, chromeMat);
      disc.rotation.z = Math.PI / 2;
      wheelGroup.add(disc);

      carGroup.add(wheelGroup);
    });

    scene.add(carGroup);
  }

  function setupInteraction(container) {
    // Mouse Drag Rotation
    container.addEventListener('mousedown', (e) => {
      isDragging = true;
      previousMouseX = e.clientX;
    });

    window.addEventListener('mouseup', () => {
      isDragging = false;
    });

    window.addEventListener('mousemove', (e) => {
      if (!isDragging) return;
      const deltaX = e.clientX - previousMouseX;
      targetRotationY += deltaX * 0.008;
      previousMouseX = e.clientX;
    });

    // Touch Support for Mobile
    container.addEventListener('touchstart', (e) => {
      if (e.touches.length === 1) {
        isDragging = true;
        previousMouseX = e.touches[0].clientX;
      }
    });

    window.addEventListener('touchend', () => {
      isDragging = false;
    });

    window.addEventListener('touchmove', (e) => {
      if (!isDragging || e.touches.length !== 1) return;
      const deltaX = e.touches[0].clientX - previousMouseX;
      targetRotationY += deltaX * 0.008;
      previousMouseX = e.touches[0].clientX;
    });

    // Window Resize
    window.addEventListener('resize', onWindowResize);

    // Hotspot Buttons
    const buttons = document.querySelectorAll('.cb-hotspot-btn');
    buttons.forEach(btn => {
      btn.addEventListener('click', () => {
        buttons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const key = btn.dataset.hotspot;
        if (HOTSPOTS[key]) {
          currentCamTarget = HOTSPOTS[key].cam;
          currentLookTarget = HOTSPOTS[key].look;
          const statusText = document.getElementById('cb-3d-hotspot-status');
          if (statusText) statusText.textContent = HOTSPOTS[key].desc;
        }
      });
    });
  }

  function onWindowResize() {
    const container = document.getElementById('cb-3d-canvas-container');
    if (!container || !renderer || !camera) return;
    const width = container.clientWidth;
    const height = container.clientHeight;
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    renderer.setSize(width, height);
  }

  function animate() {
    animationFrameId = requestAnimationFrame(animate);

    if (carGroup) {
      // Auto-rotation when user is not dragging
      if (!isDragging) {
        targetRotationY += 0.003;
      }
      carGroup.rotation.y += (targetRotationY - carGroup.rotation.y) * 0.08;
    }

    if (camera) {
      // Smooth camera interpolation towards target
      camera.position.x += (currentCamTarget[0] - camera.position.x) * 0.05;
      camera.position.y += (currentCamTarget[1] - camera.position.y) * 0.05;
      camera.position.z += (currentCamTarget[2] - camera.position.z) * 0.05;
      camera.lookAt(currentLookTarget[0], currentLookTarget[1], currentLookTarget[2]);
    }

    renderer.render(scene, camera);
  }

  function showFallback() {
    const fallback = document.getElementById('cb-webgl-fallback');
    if (fallback) fallback.style.display = 'block';
  }

  // Initialize once DOM is ready and Three.js is loaded
  function loadAndInit() {
    if (window.THREE) {
      init3DCar();
    } else {
      // Load Three.js dynamically if not present in head
      const script = document.createElement('script');
      script.src = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
      script.onload = () => init3DCar();
      script.onerror = () => showFallback();
      document.head.appendChild(script);
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', loadAndInit);
  } else {
    loadAndInit();
  }

})();
