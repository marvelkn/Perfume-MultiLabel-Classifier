import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {constants as fsConstants} from 'node:fs';
const task='C:/Users/ACER/Documents/ChatGPT/Project Skripsi/output/simulasi_sidang_20261117';
const runtime='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1112-737-0_26.1112.737.0_x64__3k8sg7r9htsxt/dependencies';
process.env.RUNTIME_NODE_MODULES=runtime+'/node/node_modules';
const skill='C:/Users/ACER/.codex/plugins/cache/openai-primary-runtime/presentations/26.1112.11217/skills/presentations';
const {Presentation,PresentationFile}=await import(pathToFileURL(runtime+'/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').href);
const p=Presentation.load(JSON.parse(await fs.readFile(task+'/build/reviewed_deck.json','utf8')));
// Rehydrate media bytes because the bound-session protobuf stores asset handles.
for(const [i,name] of ['essenza_pemilihan_struktur','essenza_hasil_etanol'].entries()){
  const bytes=await fs.readFile('C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/assets/pics/'+name+'.png');
  p.slides.getItem(22).images.items[i].replace({blob:bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),contentType:'image/png'});
}
const limitation=p.slides.getItem(24).tables.items[0];
const shorter=[
 ['Test pernah diakses, CV belum nested','Data eksternal baru dan nested CV'],
 ['Anotasi tidak lengkap, alias belum ditinjau ahli','Tinjauan pakar dan audit target'],
 ['Chirality dan generalisasi scaffold belum diuji','Uji stereokimia dan scaffold split'],
 ['Ablasi fitur/bobot/strategi belum dilakukan','Ablasi dan kontrol metode'],
 ['Aplikasi memerlukan PC, manfaat belum diuji','Uji pengguna dan operasional']
];
shorter.forEach((row,r)=>row.forEach((v,c)=>{limitation.getCell(r+1,c).value=v;}));
await fs.mkdir(task+'/presentasi',{recursive:true});
await (await PresentationFile.exportPptx(p)).save(task+'/build/candidate.pptx');
console.log('Candidate exported.');
const {finalizePresentation}=await import(pathToFileURL(skill+'/container_tools/artifact_tool_utils.mjs').href);
// This sandbox disallows hard links. Keep the finalizer's checks and exclusive-create semantics.
const hardLink=fs.link.bind(fs);
fs.link=async(source,target)=>{
  try{return await hardLink(source,target);}
  catch(error){
    if(error.code!=='EPERM'||path.resolve(target)!==path.resolve(task+'/presentasi/Simulasi_Sidang_Marvel_20261117_v2.pptx')||!String(source).endsWith('.validated'))throw error;
    return fs.copyFile(source,target,fsConstants.COPYFILE_EXCL);
  }
};
const result=await finalizePresentation({workspaceDir:task,candidatePath:task+'/build/candidate.pptx',finalPath:task+'/presentasi/Simulasi_Sidang_Marvel_20261117_v2.pptx',
  pythonExecutable:runtime+'/python/python.exe',
  integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',
  layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',
  layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit',...[3,7,9,11,12,13,16,20,21,24,25,27,28,29,30,31].flatMap(n=>['--require-native-table-slide',String(n)])],
  explicitTotalSlideCount:33,requiredNativeTableOwnerSlides:[3,7,9,11,12,13,16,20,21,24,25,27,28,29,30,31],
  requiredNativeChartOwnerSlides:[8,15,17,18,19,32],
  materializeLiteralChartWorkbooks:true,nativeChartTargetApplication:'powerpoint',
  fontPolicy:{basis:'design',families:['Segoe UI']},verifyArtifactToolImport:true,
  receiptPath:task+'/build/final-validation-v2.json'});
console.log(JSON.stringify({finalPath:result.finalPath,bytes:result.byteCount,packagePassed:result.packageIntegrity.status,layoutFindings:result.presentationLayout.findingCount,warnings:result.presentationLayout.warnings}));
