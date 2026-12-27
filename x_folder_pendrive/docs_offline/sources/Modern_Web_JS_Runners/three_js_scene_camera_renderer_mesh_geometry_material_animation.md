# three.js — scene camera renderer mesh geometry material animation

- Category: Modern_Web_JS_Runners
- Library ID: /mrdoob/three.js
- Source: Context7 MCP

### Create and animate a basic 3D scene with WebGLRenderer

Source: https://github.com/mrdoob/three.js/blob/dev/README.md

Initializes a scene, perspective camera, box geometry, and WebGL renderer before adding the canvas to document.body and animating the mesh with setAnimationLoop.

```javascript
import * as THREE from 'three';

const width = window.innerWidth, height = window.innerHeight;

// init

const camera = new THREE.PerspectiveCamera( 70, width / height, 0.01, 10 );
camera.position.z = 1;

const scene = new THREE.Scene();

const geometry = new THREE.BoxGeometry( 0.2, 0.2, 0.2 );
const material = new THREE.MeshNormalMaterial();

const mesh = new THREE.Mesh( geometry, material );
scene.add( mesh );

const renderer = new THREE.WebGLRenderer( { antialias: true } );
renderer.setSize( width, height );
renderer.setAnimationLoop( animate );
document.body.appendChild( renderer.domElement );

// animation

function animate( time ) {

	mesh.rotation.x = time / 2000;
	mesh.rotation.y = time / 1000;

	renderer.render( scene, camera );

}
```

--------------------------------

### Initialize mesh with custom BufferAttribute and animation loop

Source: https://github.com/mrdoob/three.js/blob/dev/examples/webgl_custom_attributes.html

Sets up scene, camera, shader material, and dynamic displacement BufferAttribute, then updates and re-renders the displaced geometry on each frame.

```javascript
import \* as THREE from 'three'; import Stats from 'three/addons/libs/stats.module.js'; let renderer, scene, camera, stats; let sphere, uniforms; let displacement, noise; init(); function init() { camera = new THREE.PerspectiveCamera( 30, window.innerWidth / window.innerHeight, 1, 10000 ); camera.position.z = 300; scene = new THREE.Scene(); scene.background = new THREE.Color( 0x050505 ); uniforms = { 'amplitude': { value: 1.0 }, 'color': { value: new THREE.Color( 0xff2200 ) }, 'colorTexture': { value: new THREE.TextureLoader().load( 'textures/water.jpg' ) } }; uniforms\[ 'colorTexture' \].value.wrapS = uniforms\[ 'colorTexture' \].value.wrapT = THREE.RepeatWrapping; const shaderMaterial = new THREE.ShaderMaterial( { uniforms: uniforms, vertexShader: document.getElementById( 'vertexshader' ).textContent, fragmentShader: document.getElementById( 'fragmentshader' ).textContent } ); const radius = 50, segments = 128, rings = 64; const geometry = new THREE.SphereGeometry( radius, segments, rings ); displacement = new Float32Array( geometry.attributes.position.count ); noise = new Float32Array( geometry.attributes.position.count ); for ( let i = 0; i < displacement.length; i ++ ) { noise\[ i \] = Math.random() \* 5; } geometry.setAttribute( 'displacement', new THREE.BufferAttribute( displacement, 1 ) ); sphere = new THREE.Mesh( geometry, shaderMaterial ); scene.add( sphere ); renderer = new THREE.WebGLRenderer(); renderer.setPixelRatio( window.devicePixelRatio ); renderer.setSize( window.innerWidth, window.innerHeight ); renderer.setAnimationLoop( animate ); const container = document.getElementById( 'container' ); container.appendChild( renderer.domElement ); stats = new Stats(); container.appendChild( stats.dom ); // window.addEventListener( 'resize', onWindowResize ); } function onWindowResize() { camera.aspect = window.innerWidth / window.innerHeight; camera.updateProjectionMatrix(); renderer.setSize( window.innerWidth, window.innerHeight ); } function animate() { render(); stats.update(); } function render() { const time = Date.now() \* 0.01; sphere.rotation.y = sphere.rotation.z = 0.01 \* time; uniforms\[ 'amplitude' \].value = 2.5 \* Math.sin( sphere.rotation.y \* 0.125 ); uniforms\[ 'color' \].value.offsetHSL( 0.0005, 0, 0 ); for ( let i = 0; i < displacement.length; i ++ ) { displacement\[ i \] = Math.sin( 0.1 \* i + time ); noise\[ i \] += 0.5 \* ( 0.5 - Math.random() ); noise\[ i \] = THREE.MathUtils.clamp( noise\[ i \], - 5, 5 ); displacement\[ i \] += noise\[ i \]; } sphere.geometry.attributes.displacement.needsUpdate = true; renderer.render( scene, camera ); }
```

--------------------------------

### Initialize Material Browser Scene and Render Loop

Source: https://github.com/mrdoob/three.js/blob/dev/docs/scenes/material-browser.html

Sets up the WebGLRenderer, PerspectiveCamera, DirectionalLight fixtures, and PMREM environment map before creating a TorusKnot mesh and starting the requestAnimationFrame render loop.

```javascript
gui, mesh, material, geometry ); guiMeshNormalMaterial( gui, mesh, material, geometry ); return material; break; case 'LineBasicMaterial' : material = new THREE.LineBasicMaterial( { color: 0x2194CE } ); guiMaterial( gui, mesh, material, geometry ); guiLineBasicMaterial( gui, mesh, material, geometry ); return material; break; } } // const selectedMaterial = window.location.hash.substring( 1 ); if ( THREE\[ selectedMaterial \] !== undefined ) { document.getElementById( 'newWindow' ).href += '#' + selectedMaterial; } const gui = new GUI(); const renderer = new THREE.WebGLRenderer( { antialias: true } ); renderer.setPixelRatio( window.devicePixelRatio ); renderer.setSize( window.innerWidth, window.innerHeight ); document.body.appendChild( renderer.domElement ); const pmremGenerator = new THREE.PMREMGenerator( renderer ); const scene = new THREE.Scene(); scene.background = new THREE.Color( 0x444444 ); scene.environment = pmremGenerator.fromScene( new RoomEnvironment(), 0.04 ).texture; const camera = new THREE.PerspectiveCamera( 70, window.innerWidth / window.innerHeight, 10, 100 ); camera.position.z = 35; const ambientLight = new THREE.AmbientLight( 0x000000 ); scene.add( ambientLight ); const light1 = new THREE.DirectionalLight( 0xffffff, 3 ); light1.position.set( 0, 200, 0 ); scene.add( light1 ); const light2 = new THREE.DirectionalLight( 0xffffff, 3 ); light2.position.set( 100, 200, 100 ); scene.add( light2 ); const light3 = new THREE.DirectionalLight( 0xffffff, 3 ); light3.position.set( - 100, - 200, - 100 ); scene.add( light3 ); guiScene( gui, scene ); const geometry = new THREE.TorusKnotGeometry( 10, 3, 200, 32 ).toNonIndexed(); generateVertexColors( geometry ); const mesh = new THREE.Mesh( geometry ); mesh.material = chooseFromHash( gui, mesh, geometry ); scene.add( mesh ); let prevFog = false; function render() { requestAnimationFrame( render ); mesh.rotation.x += 0.005; mesh.rotation.y += 0.005; if ( prevFog !== scene.fog ) { mesh.material.needsUpdate = true; prevFog = scene.fog; } renderer.render( scene, camera ); } window.addEventListener( 'resize', function () { camera.aspect = window.innerWidth / window.innerHeight; camera.updateProjectionMatrix(); renderer.setSize( window.innerWidth, window.innerHeight ); }, false ); render();
```

--------------------------------

### Static ES-module scene: WebGLRenderer, camera, MeshStandardMaterial, InstancedMesh and resize handling

Source: https://github.com/mrdoob/three.js/blob/dev/examples/webgl_instancing_dynamic.html

Closest full example in the repo to the requested boilerplate: a static ES-module page creating a WebGLRenderer (antialias, pixel ratio, setSize, setAnimationLoop), a PerspectiveCamera, a scene, a physically based MeshStandardMaterial, an InstancedMesh of 10,000 instances, and a resize handler updating camera aspect and renderer size. Lighting is provided via scene.environment (no explicit light objects); the examples contain no disposal or context-loss code.

```javascript
				renderer = new THREE.WebGLRenderer( { antialias: true } );
				renderer.setPixelRatio( window.devicePixelRatio );
				renderer.setSize( window.innerWidth, window.innerHeight );
				renderer.toneMapping = THREE.NeutralToneMapping;
				renderer.setAnimationLoop( animate );
				document.body.appendChild( renderer.domElement );

				camera = new THREE.PerspectiveCamera( 60, window.innerWidth / window.innerHeight, 0.1, 100 );
				camera.position.set( 10, 10, 10 );
				camera.lookAt( 0, 0, 0 );

				const pmremGenerator = new THREE.PMREMGenerator( renderer );

				scene = new THREE.Scene();
				scene.background = new THREE.Color( 0xadd8e6 );
				scene.environment = pmremGenerator.fromScene( new RoomEnvironment(), 0.04 ).texture;
// ...
				const geometry = new THREE.BoxGeometry();
				const material = new THREE.MeshStandardMaterial( { map: texture } );

				mesh = new THREE.InstancedMesh( geometry, material, count );
				mesh.instanceMatrix.setUsage( THREE.DynamicDrawUsage ); // will be updated every frame
				scene.add( mesh );
// ...
			function onWindowResize() {

				camera.aspect = window.innerWidth / window.innerHeight;
				camera.updateProjectionMatrix();

				renderer.setSize( window.innerWidth, window.innerHeight );

			}
```

--------------------------------

### Construct and animate Three.js scene geometry with render pipeline

Source: https://github.com/mrdoob/three.js/blob/dev/examples/webgpu_postprocessing_ca.html

Populates scene groups with outer mesh rings and random particle positions, updates camera projection and renderer dimensions on resize, and manages per-frame transform animations before calling renderPipeline.render().

```javascript
geometries\[ i % geometries.length \], materials\[ i % materials.length \] ); mesh.position.set( Math.cos( angle ) \* radius, 0, Math.sin( angle ) \* radius ); mesh.scale.setScalar( 0.5 ); centralGroup.add( mesh ); shapes.push( mesh ); } mainGroup.add( centralGroup ); shapes.push( centralGroup ); // Create outer ring of shapes const numShapes = 12; const outerRadius = 15; for ( let i = 0; i < numShapes; i ++ ) { const angle = ( i / numShapes ) \* Math.PI \* 2; const shapesGroup = new THREE.Group(); const geometry = geometries\[ i % geometries.length \]; const material = materials\[ i % materials.length \]; const mesh = new THREE.Mesh( geometry, material ); mesh.castShadow = true; mesh.receiveShadow = true; shapesGroup.add( mesh ); shapesGroup.position.set( Math.cos( angle ) \* outerRadius, Math.sin( i \* 0.5 ) \* 2, Math.sin( angle ) \* outerRadius ); mainGroup.add( shapesGroup ); shapes.push( shapesGroup ); } // Add floating particles const particlesGeometry = new THREE.BufferGeometry(); const particlesCount = 200; const positions = new Float32Array( particlesCount \* 3 ); for ( let i = 0; i < particlesCount \* 3; i += 3 ) { const radius = 25 + Math.random() \* 10; const theta = Math.random() \* Math.PI \* 2; const phi = Math.random() \* Math.PI; positions\[ i \] = radius \* Math.sin( phi ) \* Math.cos( theta ); positions\[ i + 1 \] = radius \* Math.cos( phi ); positions\[ i + 2 \] = radius \* Math.sin( phi ) \* Math.sin( theta ); } particlesGeometry.setAttribute( 'position', new THREE.BufferAttribute( positions, 3 ) ); const particlesMaterial = new THREE.PointsMaterial( { color: 0xffffff, size: 0.5, sizeAttenuation: true } ); const particles = new THREE.Points( particlesGeometry, particlesMaterial ); mainGroup.add( particles ); } function onWindowResize() { camera.aspect = window.innerWidth / window.innerHeight; camera.updateProjectionMatrix(); renderer.setSize( window.innerWidth, window.innerHeight ); } function animate() { timer.update(); const time = timer.getElapsed(); controls.update(); if ( params.animated ) { // Animate individual shapes mainGroup.children.forEach( ( child, index ) => { if ( child.children.length > 0 ) { // Central group child.rotation.y = time \* 0.5; child.children.forEach( ( subChild, subIndex ) => { if ( subChild.geometry ) { subChild.rotation.x = time \* ( 1 + subIndex \* 0.1 ); subChild.rotation.z = time \* ( 1 - subIndex \* 0.1 ); } } ); } else if ( child.type === 'Group' ) { // Outer shapes child.rotation.x = time \* 0.5 + index; child.rotation.y = time \* 0.3 + index; child.position.y = Math.sin( time + index ) \* 2; } } ); } renderPipeline.render(); }
```
