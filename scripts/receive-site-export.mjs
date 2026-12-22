import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';

const destination=path.resolve('output/blender-exterior/akbulut-site-exact.glb');
fs.mkdirSync(path.dirname(destination),{recursive:true});
const server=http.createServer((request,response)=>{
  response.setHeader('Access-Control-Allow-Origin','http://127.0.0.1:5178');
  response.setHeader('Access-Control-Allow-Methods','POST, OPTIONS');
  response.setHeader('Access-Control-Allow-Headers','Content-Type');
  if(request.method==='OPTIONS'){response.writeHead(204);response.end();return;}
  if(request.method!=='POST'||request.url!=='/site.glb'){response.writeHead(404);response.end();return;}
  const output=fs.createWriteStream(destination);
  request.pipe(output);
  output.on('finish',()=>{
    response.writeHead(200,{'Content-Type':'text/plain'});response.end('saved');
    console.log(`${destination} ${fs.statSync(destination).size} bytes`);
    server.close();
  });
  output.on('error',error=>{response.writeHead(500);response.end(error.message);server.close();});
});
server.listen(5189,'127.0.0.1',()=>console.log(`Receiving GLB at ${destination}`));
