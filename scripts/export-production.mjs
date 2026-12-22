import * as T from 'three';
import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js';
import {createKit} from '../src/industrial/kit.js';
import {buildProduction} from '../src/industrial/production.js';
import {prepareCadInteriors} from '../src/industrial/cadInteriors.js';

const button=document.getElementById('export');
const status=document.getElementById('status');
const say=text=>{status.textContent=text;};

button.addEventListener('click',async()=>{
  button.disabled=true;
  try{
    say('Building the exact Three.js production geometry…');
    const scene=new T.Scene();
    const kit=createKit(scene);
    const production=buildProduction(kit);
    production.root.position.set(8,0,-25);
    const cad=prepareCadInteriors(kit,production.root);
    await new Promise((resolve,reject)=>cad.load(resolve,reject));
    let meshes=0,triangles=0;
    production.root.traverse(object=>{
      if(!object.isMesh||!object.visible)return;
      meshes++;
      triangles+=(object.geometry.index?.count??object.geometry.attributes.position.count)/3;
    });
    say(`Exporting ${meshes} visible meshes, ${Math.round(triangles)} triangles…`);
    const bytes=await new GLTFExporter().parseAsync(production.root,{binary:true,onlyVisible:true});
    const url=URL.createObjectURL(new Blob([bytes],{type:'model/gltf-binary'}));
    const link=document.createElement('a');
    link.href=url;link.download='akbulut-production-exact.glb';link.click();
    setTimeout(()=>URL.revokeObjectURL(url),60000);
    say(`Exported ${meshes} visible meshes, ${Math.round(triangles)} triangles, ${(bytes.byteLength/1048576).toFixed(1)} MiB.`);
  }catch(error){say(`Export failed: ${error.stack||error}`);}
  finally{button.disabled=false;}
});
