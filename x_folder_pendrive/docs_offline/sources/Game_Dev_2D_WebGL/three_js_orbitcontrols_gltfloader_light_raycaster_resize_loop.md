# three.js — orbitcontrols gltfloader light raycaster resize loop

- Category: Game_Dev_2D_WebGL
- Library ID: /mrdoob/three.js
- Source: Context7 MCP

### Handle window resize

Source: https://github.com/mrdoob/three.js/blob/dev/examples/webgpu_volume_lighting_rectarea.html

Updates camera aspect ratio and renderer size when the window is resized.

```javascript
window.addEventListener( 'resize', onWindowResize );

function onWindowResize() {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize( window.innerWidth, window.innerHeight );
}
```

--------------------------------

### Implement render-on-demand with OrbitControls damping

Source: https://github.com/mrdoob/three.js/blob/dev/manual/examples/render-on-demand-w-damping.html

Initializes a Three.js scene with OrbitControls damping enabled and requests frames only when user interaction or window resize events trigger updates.

```javascript
import * as THREE from 'three'; import { OrbitControls } from 'three/addons/controls/OrbitControls.js'; function main() { const canvas = document.querySelector( '#c' ); const renderer = new THREE.WebGLRenderer( { antialias: true, canvas } ); const fov = 75; const aspect = 2; // the canvas default const near = 0.1; const far = 5; const camera = new THREE.PerspectiveCamera( fov, aspect, near, far ); camera.position.z = 2; const controls = new OrbitControls( camera, canvas ); controls.enableDamping = true; controls.target.set( 0, 0, 0 ); controls.update(); const scene = new THREE.Scene(); { const color = 0xFFFFFF; const intensity = 3; const light = new THREE.DirectionalLight( color, intensity ); light.position.set( - 1, 2, 4 ); scene.add( light ); } const boxWidth = 1; const boxHeight = 1; const boxDepth = 1; const geometry = new THREE.BoxGeometry( boxWidth, boxHeight, boxDepth ); function makeInstance( geometry, color, x ) { const material = new THREE.MeshPhongMaterial( { color } ); const cube = new THREE.Mesh( geometry, material ); scene.add( cube ); cube.position.x = x; return cube; } makeInstance( geometry, 0x44aa88, 0 ); makeInstance( geometry, 0x8844aa, - 2 ); makeInstance( geometry, 0xaa8844, 2 ); function resizeRendererToDisplaySize( renderer ) { const canvas = renderer.domElement; const width = canvas.clientWidth; const height = canvas.clientHeight; const needResize = canvas.width !== width || canvas.height !== height; if ( needResize ) { renderer.setSize( width, height, false ); } return needResize; } let renderRequested = false; function render() { renderRequested = undefined; if ( resizeRendererToDisplaySize( renderer ) ) { const canvas = renderer.domElement; camera.aspect = canvas.clientWidth / canvas.clientHeight; camera.updateProjectionMatrix(); } controls.update(); renderer.render( scene, camera ); } render(); function requestRenderIfNotRequested() { if ( ! renderRequested ) { renderRequested = true; requestAnimationFrame( render ); } } controls.addEventListener( 'change', requestRenderIfNotRequested ); window.addEventListener( 'resize', requestRenderIfNotRequested ); } main();
```

--------------------------------

### Importing OrbitControls, GLTFLoader and MeshoptDecoder from 'three/addons' and wiring them into GLTFLoader

Source: https://github.com/mrdoob/three.js/blob/dev/examples/webgl_loader_gltf_compressed.html

Example module script that imports OrbitControls, GLTFLoader and the MeshoptDecoder from the 'three/addons/' import map, configures the loader with KTX2 + Meshopt decoding (loader.setMeshoptDecoder) and instantiates OrbitControls on the renderer's canvas. Elided lines (// ...) are scene/renderer setup between these blocks.

```javascript
			import * as THREE from 'three';

			import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
			import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
			import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

			import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js';
			import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
			// ...
				const ktx2Loader = new KTX2Loader()
					.detectSupport( renderer );

				const loader = new GLTFLoader().setPath( 'models/gltf/' );
				loader.setKTX2Loader( ktx2Loader );
				loader.setMeshoptDecoder( MeshoptDecoder );
				loader.load( 'coffeemat.glb', function ( gltf ) {
					// ...
				} );

				const controls = new OrbitControls( camera, renderer.domElement );
				controls.addEventListener( 'change', render ); // use if there is no animation loop
				controls.minDistance = 400;
				controls.maxDistance = 1000;
				controls.target.set( 10, 90, - 16 );
				controls.update();
```

--------------------------------

### Configure CSS, import map, and on-demand rendering in Three.js

Source: https://github.com/mrdoob/three.js/blob/dev/manual/examples/render-on-demand.html

Renders the scene only when OrbitControls emits a change event or when the window is resized rather than using a continuous requestAnimationFrame loop.

```css
html, body { height: 100%; margin: 0; } #c { width: 100%; height: 100%; display: block; }
```

```json
{ "imports": { "three": "../../build/three.module.js", "three/addons/": "../../examples/jsm/" } }
```

```javascript
import * as THREE from 'three'; import { OrbitControls } from 'three/addons/controls/OrbitControls.js'; function main() { const canvas = document.querySelector( '#c' ); const renderer = new THREE.WebGLRenderer( { antialias: true, canvas } ); const fov = 75; const aspect = 2; // the canvas default const near = 0.1; const far = 5; const camera = new THREE.PerspectiveCamera( fov, aspect, near, far ); camera.position.z = 2; const controls = new OrbitControls( camera, canvas ); controls.target.set( 0, 0, 0 ); controls.update(); const scene = new THREE.Scene(); { const color = 0xFFFFFF; const intensity = 3; const light = new THREE.DirectionalLight( color, intensity ); light.position.set( - 1, 2, 4 ); scene.add( light ); } const boxWidth = 1; const boxHeight = 1; const boxDepth = 1; const geometry = new THREE.BoxGeometry( boxWidth, boxHeight, boxDepth ); function makeInstance( geometry, color, x ) { const material = new THREE.MeshPhongMaterial( { color } ); const cube = new THREE.Mesh( geometry, material ); scene.add( cube ); cube.position.x = x; return cube; } makeInstance( geometry, 0x44aa88, 0 ); makeInstance( geometry, 0x8844aa, - 2 ); makeInstance( geometry, 0xaa8844, 2 ); function resizeRendererToDisplaySize( renderer ) { const canvas = renderer.domElement; const width = canvas.clientWidth; const height = canvas.clientHeight; const needResize = canvas.width !== width || canvas.height !== height; if ( needResize ) { renderer.setSize( width, height, false ); } return needResize; } function render() { if ( resizeRendererToDisplaySize( renderer ) ) { const canvas = renderer.domElement; camera.aspect = canvas.clientWidth / canvas.clientHeight; camera.updateProjectionMatrix(); } renderer.render( scene, camera ); } render(); controls.addEventListener( 'change', render ); window.addEventListener( 'resize', render ); // note: this is a workaround for an OrbitControls issue // in an iframe. Will remove once the issue is fixed in // three.js window.addEventListener( 'mousedown', ( e ) => { e.preventDefault(); window.focus(); } ); window.addEventListener( 'keydown', ( e ) => { e.preventDefault(); } ); } main();
```

--------------------------------

### Load and animate glTF model with GLTFAnimationPointerExtension

Source: https://github.com/mrdoob/three.js/blob/dev/examples/webgl_loader_gltf_animation_pointer.html

Sets up the Three.js WebGLRenderer, OrbitControls, and RoomEnvironment, registers GLTFAnimationPointerExtension with GLTFLoader, and drives playback using AnimationMixer and THREE.Timer.

```javascript
import \* as THREE from 'three'; import Stats from 'three/addons/libs/stats.module.js'; import { OrbitControls } from 'three/addons/controls/OrbitControls.js'; import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'; import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'; import { DRACOLoader, DRACO\_GLTF\_CONFIG } from 'three/addons/loaders/DRACOLoader.js'; import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js'; import { GLTFAnimationPointerExtension } from '@needle-tools/three-animation-pointer'; let mixer; const timer = new THREE.Timer(); timer.connect( document ); const container = document.getElementById( 'container' ); const stats = new Stats(); container.appendChild( stats.dom ); const renderer = new THREE.WebGLRenderer( { antialias: true } ); renderer.setPixelRatio( window.devicePixelRatio ); renderer.setSize( window.innerWidth, window.innerHeight ); container.appendChild( renderer.domElement ); const pmremGenerator = new THREE.PMREMGenerator( renderer ); const scene = new THREE.Scene(); scene.background = new THREE.Color( 0xbfe3dd ); scene.environment = pmremGenerator.fromScene( new RoomEnvironment(), 0.04 ).texture; const camera = new THREE.PerspectiveCamera( 40, window.innerWidth / window.innerHeight, .2, 100 ); camera.position.set( - 3, 2, 6 ); const controls = new OrbitControls( camera, renderer.domElement ); controls.target.set( 0, 0.5, 0 ); controls.update(); controls.enablePan = false; controls.enableDamping = true; const dracoLoader = new DRACOLoader(); dracoLoader.setDecoderPath( DRACO\_GLTF\_CONFIG ); const ktx2Loader = new KTX2Loader() .detectSupport( renderer ); const loader = new GLTFLoader(); loader.setDRACOLoader( dracoLoader ); loader.setKTX2Loader( ktx2Loader ); loader.register( p => { return new GLTFAnimationPointerExtension( p ); } ); loader.load( 'https://cloud.needle.tools/-/assets/Z23hmXB27L6Db-optimized/file', function ( gltf ) { const model = gltf.scene; scene.add( model ); mixer = new THREE.AnimationMixer( model ); mixer.clipAction( gltf.animations\[ 0 \] ).play(); renderer.setAnimationLoop( animate ); }, undefined, function ( e ) { console.error( e ); } ); window.onresize = function () { camera.aspect = window.innerWidth / window.innerHeight; camera.updateProjectionMatrix(); renderer.setSize( window.innerWidth, window.innerHeight ); }; function animate() { timer.update(); const delta = timer.getDelta(); mixer.update( delta ); controls.update(); stats.update(); renderer.render( scene, camera ); }
```
