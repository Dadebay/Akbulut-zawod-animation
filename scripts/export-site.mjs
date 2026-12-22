import * as T from 'three';
import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js';
import {createKit} from '../src/industrial/kit.js';
import {buildSite} from '../src/industrial/site.js';
import {buildRail} from '../src/industrial/rail.js';

const status=document.getElementById('status');
const say=message=>{status.textContent=message;console.log(message);};

async function exportSite(){
  const scene=new T.Scene(),kit=createKit(scene);
  say('Building original Three.js factory and railway geometry…');
  buildSite(kit);
  // The still needs the exact rail and train positions; cargo is not visible
  // at this aerial distance, so a lightweight group preserves wagon spacing.
  buildRail(kit,(parent,position)=>kit.group(position,parent));
  say('Merging repeated construction pieces without changing their positions…');
  kit.optimize({preserveRepeated:false});
  const nodes=[];scene.traverse(node=>nodes.push(node));
  for(const node of nodes.reverse())if(node!==scene&&node.isGroup&&node.children.length===0)node.removeFromParent();
  scene.updateMatrixWorld(true);
  const meshes=[];
  scene.traverse(object=>{if(object.isMesh&&object.visible)meshes.push(object);});
  say(`Preparing ${meshes.length} meshes for Blender…`);
  // The GLSL triplanar maps do not transfer through glTF. Export geometry and
  // base colours, then assign physically based surface detail in Blender.
  const simple=new Map();
  for(const object of meshes){
    const source=object.material;
    if(Array.isArray(source))continue;
    if(!simple.has(source)){
      const material=new T.MeshStandardMaterial({
        color:source.color?.clone()??new T.Color('white'),
        metalness:source.metalness??0,
        roughness:source.roughness??.8,
        transparent:source.transparent??false,
        opacity:source.opacity??1,
        side:source.side??T.FrontSide,
      });
      material.name=source.userData?.surface||source.name||`surface-${simple.size}`;
      simple.set(source,material);
    }
    object.material=simple.get(source);
  }
  const binary=await new GLTFExporter().parseAsync(scene,{binary:true,onlyVisible:true});
  say(`Sending ${(binary.byteLength/1048576).toFixed(1)} MiB of exact geometry…`);
  const response=await fetch('http://127.0.0.1:5189/site.glb',{
    method:'POST',headers:{'Content-Type':'application/octet-stream'},body:binary,
  });
  if(!response.ok)throw new Error(`Export receiver returned ${response.status}`);
  say(`DONE: ${meshes.length} meshes, ${simple.size} materials, ${(binary.byteLength/1048576).toFixed(1)} MiB.`);
}
exportSite().catch(error=>{say(`FAILED: ${error.stack||error}`);document.body.dataset.failed='true';});
