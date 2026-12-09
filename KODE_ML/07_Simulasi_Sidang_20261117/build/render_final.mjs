import fs from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
const root='C:/Users/ACER/Documents/ChatGPT/Project Skripsi/output/simulasi_sidang_20261117';
const runtime='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1112-737-0_26.1112.737.0_x64__3k8sg7r9htsxt/dependencies';
const {PresentationFile,FileBlob}=await import(pathToFileURL(runtime+'/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').href);
const p=await PresentationFile.importPptx(await FileBlob.load(root+'/presentasi/Simulasi_Sidang_Marvel_20261117_v2.pptx'));
for(const i of [22,24]){
  const blob=await p.export({slide:p.slides.getItem(i),format:'png',scale:1});
  await fs.writeFile(root+'/build/final-slide-'+(i+1)+'.png',new Uint8Array(await blob.arrayBuffer()));
}
console.log('Exact final PPTX imported and changed slides rendered.');
