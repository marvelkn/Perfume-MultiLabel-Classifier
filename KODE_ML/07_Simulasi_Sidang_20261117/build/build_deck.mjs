import fs from 'node:fs/promises';

const ROOT='C:/Users/ACER/Documents/ChatGPT/Project Skripsi/output/simulasi_sidang_20261117';
const REPORT='C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael';
const ML='C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier';
const APP='C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Essenza_Frontend';
const C={ink:'#193D33',green:'#236E58',gold:'#AF8445',muted:'#586E63',paper:'#F7F7F2',pale:'#E7EEE8',grid:'#D6DFD8',white:'#FFFFFF',orange:'#AF651F',blue:'#2F668F'};
const FONT='Segoe UI';
const fmt=(v,n=6)=>v.toFixed(n).replace('.',',');
const line={fill:'none',width:0};
let slideIndex=[];

function txt(sl,text,x,y,w,h,size=27,color=C.ink,bold=false,align='left'){
  const sh=sl.shapes.add({geometry:'textbox',name:`text-${sl.shapes.items.length}`,position:{left:x,top:y,width:w,height:h},fill:'none',line});
  sh.text=text;
  sh.text.style={fontSize:size,typeface:FONT,color,bold,alignment:align,verticalAlignment:'top',insets:0,autoFit:'none',wrap:'square'};
  return sh;
}
function note(sl,body,sources){
  sl.speakerNotes.text=body+'\n\nSUMBER\n'+sources.join('\n');
}
function slide(p,title,source,notes='',backup=false){
  const sl=p.slides.add({width:1280,height:720});sl.background.fill=C.paper;sl.hidden=backup;
  const number=p.slides.items.length;
  txt(sl,title,64,45,1150,86,40,C.ink,true);
  txt(sl,source,64,669,1080,27,15,C.muted);
  txt(sl,String(number).padStart(2,'0'),1160,667,56,28,17,C.muted,false,'right');
  note(sl,notes,[`${REPORT}/src/2.Isi/Bab${source.match(/Bab (I{1,3}|IV|V)/)?.[1]==='I'?1:source.includes('Bab III')?3:source.includes('Bab IV')?4:source.includes('Bab V')?5:2}.tex`]);
  slideIndex.push({number,title,backup});return sl;
}
function lines(sl,items,x=72,y=175,w=1120,size=30,gap=99){
  items.forEach((t,i)=>txt(sl,t,x,y+i*gap,w,gap-15,size));
}
function table(sl,values,x,y,w,h,widths,size=24,highlight=[]){
  const tb=sl.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width:w,height:h,values,columnWidths:widths});
  tb.styleOptions={headerRow:true,bandedRows:false};tb.borders.assign({fill:C.grid,width:0.7,style:'solid'});
  for(let r=0;r<values.length;r++)for(let c=0;c<values[0].length;c++){
    const cell=tb.getCell(r,c);cell.fill=r===0?C.ink:highlight.includes(r)?C.pale:C.white;
    cell.text.style={fontSize:size,typeface:FONT,color:r===0?C.white:C.ink,bold:r===0||highlight.includes(r),insets:10,verticalAlignment:'middle'};
  }
  return tb;
}
function box(sl,text,x,y,w,h,size=26,fill=C.pale){
  const sh=sl.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{fill:C.green,width:1.2}});
  sh.text=text;sh.text.style={fontSize:size,typeface:FONT,color:C.ink,bold:false,alignment:'center',verticalAlignment:'middle',insets:12,wrap:'square',autoFit:'none'};return sh;
}
function connect(sl,a,b,vertical=false){sl.shapes.connect(a,b,{kind:'straight',fromSide:vertical?'bottom':'right',toSide:vertical?'top':'left',line:{fill:C.green,width:2},tail:{type:'arrow',width:'med',length:'med'}});}
function chart(sl,type,categories,series,x,y,w,h,opt={}){
  return sl.charts.add(type,{position:{left:x,top:y,width:w,height:h},categories,series,hasLegend:series.length>1,
    chartFill:'none',plotAreaFill:'none',chartLine:line,plotAreaLine:line,
    legend:{position:'bottom',textStyle:{typeface:FONT,fontSize:20,fill:C.ink}},
    barOptions:{direction:'column',grouping:'clustered',gapWidth:65},
    xAxis:{textStyle:{typeface:FONT,fontSize:20,fill:C.ink},majorGridlines:null},
    yAxis:{min:0,max:.35,majorUnit:.1,numberFormatCode:'0.00',textStyle:{typeface:FONT,fontSize:19,fill:C.muted},majorGridlines:{fill:C.grid,width:1}},
    dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.000',textStyle:{typeface:FONT,fontSize:18,fill:C.ink}},...opt});
}
async function image(sl,path,alt,x,y,w,h){
  const bytes=await fs.readFile(path);sl.images.add({dataUrl:'data:image/png;base64,'+bytes.toString('base64'),contentType:'image/png',alt,fit:'contain',position:{left:x,top:y,width:w,height:h}});
}

export async function build(p){
  if(p.slides.items.length)throw Error('Expected empty bound presentation');
  p.theme.defaultFont=FONT;
  const facts=JSON.parse(await fs.readFile(ROOT+'/build/facts.json','utf8'));
  const by=Object.fromEntries(facts.candidates.map(c=>[c.key,c]));
  const curvePath='C:/Users/ACER/Documents/ChatGPT/Project Skripsi/Learning_Curve_Kampus/learning_curve_hasil/learning_curve_hasil/learning_curve_summary.json';
  const curves=JSON.parse(await fs.readFile(curvePath,'utf8'));
  if(curves.status!=='complete'||curves.label_count!==109||curves.seed!==42||curves.test_targets_loaded!==false)throw Error('Curve scope mismatch');
  for(const key of Object.keys(by)){
    const rows=curves.rows.filter(r=>r.candidate===key).sort((a,b)=>a.iteration-b.iteration);
    if(Math.abs(rows.at(-1).validation_macro_ap-by[key].per_seed['42'])>1e-8)throw Error('Curve endpoint mismatch');
  }
  // Original title and identity come from settings.tex.
  let s=p.slides.add({width:1280,height:720});s.background.fill=C.ink;
  txt(s,'SIDANG SKRIPSI',72,72,1000,36,23,'#D7BE8D',true);
  txt(s,'Komparasi XGBoost dan LightGBM\ndengan Optimasi Optuna untuk\nKlasifikasi Multi-Label Aroma Molekul\ndalam Konteks Parfum',72,155,1140,300,46,C.white,true);
  txt(s,'Marvel Kevin Nathanael\n00000108042 · Informatika\nUniversitas Multimedia Nusantara · 2026',76,501,1050,112,25,'#DBE6DF');
  note(s,'Buka dengan masalah bahwa satu molekul dapat memiliki beberapa catatan aroma. Fokus penelitian adalah komparasi model berbasis struktur. Waktu latihan yang disarankan sekitar 18–22 menit untuk slide 1–26. Slide cadangan disembunyikan pada slide show dan dapat dibuka saat tanya jawab.',[REPORT+'/settings.tex',REPORT+'/src/2.Isi/Bab1.tex']);
  slideIndex.push({number:1,title:'Judul dan identitas',backup:false});

  s=slide(p,'Tantangan klasifikasi aroma molekul','Bab I · Latar belakang',
    'Jelaskan bahwa data menggambarkan catatan aroma, bukan percobaan sensori baru. Satu struktur dapat mempunyai beberapa label, sedangkan jumlah anotasi antarlab el sangat tidak seimbang. Hubungkan masalah ini dengan kebutuhan komparasi yang menjaga data dan evaluasi sama.');
  txt(s,'Satu molekul dapat mempunyai\nbeberapa karakter aroma',72,170,740,115,40,C.green,true);
  lines(s,['Catatan aroma berbeda format dan istilah antar-sumber','Label positif jarang dan tidak merata','Perubahan fitur serta tuning perlu dinilai pada prosedur yang sama'],76,333,1120,29,91);

  s=slide(p,'Posisi terhadap penelitian terdahulu','Bab II · Penelitian terdahulu',
    'Gunakan studi terdahulu untuk menerangkan pilihan, bukan mengklaim semua alternatif sudah dikalahkan. Suh menguji tiga representasi terpisah. Saini memberi konteks multi-label, sedangkan Tyagi memberi konteks fitur fisikokimia. Perbedaan data dan metrik membatasi pembandingan skor langsung.');
  table(s,[['Studi','Pijakan','Posisi penelitian ini'],['Suh et al. (2025)','Morgan dan 8 deskriptor diuji terpisah','Menguji tambahan deskriptor pada Morgan dan Optuna'],['Saini & Ramanathan (2022)','Prediksi aroma secara multi-label','Menerapkan Binary Relevance pada dua boosting'],['Tyagi et al. (2024)','Fitur fisikokimia dan XGBoost','Menguji paket deskriptor sebagai pelengkap struktur']],64,156,1152,345,[280,405,467],24);
  txt(s,'Kontribusi: perbandingan delapan kandidat pada kohort dan split yang sama,\nserta integrasi model asli melalui Essenza',73,545,1135,82,29,C.green,true);
  note(s,'Gap bersifat spesifik pada perbandingan terhadap studi yang dipakai. Jangan mengatakan penggabungan fitur atau Optuna merupakan hal yang pertama kali dilakukan secara global. Rincian studi mengikuti Bab II. Skor micro-F1 Saini tidak setara dengan macro-F1 penelitian ini.',[REPORT+'/src/2.Isi/Bab2.tex','https://www.nature.com/articles/s42004-025-01651-7','https://www.nature.com/articles/s41598-022-18086-y','https://doi.org/10.1080/07391102.2023.2258415']);

  s=slide(p,'Rumusan masalah dan tujuan','Bab I · Rumusan masalah dan tujuan',
    'Sebutkan dua pertanyaan dalam bentuk ringkas. Tunjukkan bahwa eksperimen menjawab implementasi dan evaluasi, sedangkan Essenza mendukung tujuan implementasi. Hindari mereduksi tujuan ilmiah menjadi membuat aplikasi.');
  txt(s,'01',72,178,90,65,48,C.gold,true);txt(s,'Implementasi',197,174,980,55,33,C.green,true);
  txt(s,'Mengimplementasikan XGBoost dan LightGBM dengan Morgan,\ntambahan delapan deskriptor RDKit, dan optimasi Optuna',197,239,970,105,29);
  txt(s,'02',72,399,90,65,48,C.gold,true);txt(s,'Evaluasi komparatif',197,398,980,55,33,C.green,true);
  txt(s,'Mengevaluasi kinerja kedua algoritma pada setiap kondisi\nfitur dan optimasi berdasarkan validasi dan test',197,463,970,100,29);

  s=slide(p,'Cakupan penelitian','Bab I · Batasan permasalahan',
    'Tekankan unit satu molekul. Model belum menilai formula parfum, konsentrasi, stabilitas, keamanan, atau manfaat pengguna. Catatan aroma yang tidak tersedia bukan bukti negatif sensori. Aplikasi dioperasikan secara lokal melalui PC.');
  txt(s,'Masukan',73,175,480,50,31,C.green,true);txt(s,'Keluaran',681,175,480,50,31,C.green,true);
  txt(s,'SMILES satu molekul terhubung\nStruktur senyawa diketahui\nLima sumber arsip Pyrfume',73,244,500,180,30);
  txt(s,'109 skor label aroma\nKeputusan pada ambang 0,5\nRiwayat hasil pada Android',681,244,500,180,30);
  txt(s,'Batas evaluasi: campuran, intensitas, keamanan, manfaat pengguna,\ndan kesiapan produksi memerlukan data serta pengujian tersendiri',73,498,1138,114,28,C.muted);

  s=slide(p,'Alur penelitian','Bab III · Rancangan penelitian',
    'Diagram ini menyederhanakan lima fase pada diagram LaTeX aktif. Validasi menentukan kandidat sebelum refit/test tahap akhir. Seluruh delapan kandidat tetap mendapat evaluasi test. Riwayat akses test terdahulu tidak dihapus oleh urutan tahap akhir tersebut.');
  const phaseTexts=['1. Kumpulkan\n5 sumber dan\ncocokkan identitas','2. Kurasi, kelompok,\nsplit, target,\ndan fitur','3. Optuna C/D\nValidasi 8 kandidat\nPilih dari mean AP','4. Latih ulang\n8 kandidat pada\nseluruh training','5. Test kandidat\nIntegrasi dan uji\nteknis Essenza'];
  let phase=phaseTexts.map((t,i)=>box(s,t,64+i*235,208,210,206,25));for(let i=0;i<4;i++)connect(s,phase[i],phase[i+1]);
  txt(s,'Keputusan pemilihan memakai validasi. Evaluasi akhir tetap eksploratori\nkarena test pernah diperiksa dalam pengembangan sebelumnya.',73,488,1135,108,29,C.green,true);
  note(s,'Lima fase mengikuti diagram aktif assets/tex/alur_penelitian_lima_sumber_terperinci.tex. Aset PDF alur lama grouped-v6 tidak digunakan.',[REPORT+'/src/2.Isi/Bab3.tex',REPORT+'/assets/tex/alur_penelitian_lima_sumber_terperinci.tex']);

  s=slide(p,'Kurasi lima sumber data','Bab IV · Jumlah baris sumber sebelum penggabungan',
    'Jelaskan perbedaan satuan baris dan molekul. Alasan penolakan pertama menghindari penghitungan ganda. Identitas, fragmen, catatan kosong, dan label tidak terpetakan menjelaskan 1.560 penolakan. Union label dilakukan pada struktur kanonik yang sama.');
  table(s,[['Sumber','Baris awal','Diterima'],['GoodScents','4.626','4.104'],['IFRA 2019','1.146','1.118'],['Leffingwell','3.522','3.408'],['Arctander 1960','3.102','2.440'],['Sigma-Aldrich 2014','941','707'],['Total','13.337','11.777']],64,150,1152,358,[612,270,270],25,[6]);
  const a=box(s,'11.777 baris diterima',84,544,410,75,29);const b=box(s,'6.686 molekul unik',751,544,435,75,29);connect(s,a,b);
  txt(s,'Gabungkan struktur sama\ndan satukan label',505,537,232,89,22,C.muted,false,'center');

  s=slide(p,'Seleksi label dan ketidakseimbangan','Bab III–IV · Target dan distribusi label training',
    'Kamus 184 istilah berasal dari arsip IFRA. Label dipilih hanya dari training dengan minimal 30 positif dan dua negatif. Frekuensi minimum yang benar-benar terpilih adalah 32, tetapi aturan seleksi tetap minimal 30. Ada 66 label di bawah 120 positif. Nol adalah label tidak tercatat, bukan negatif sensori.');
  chart(s,'bar',['30–59','60–119','120–239','240–479','480–959','960–1.919','1.920–3.839'],[{name:'Jumlah label',values:[24,42,20,13,5,4,1],fill:C.green}],64,185,775,410,{yAxis:{min:0,max:50,majorUnit:10,numberFormatCode:'0',textStyle:{typeface:FONT,fontSize:20,fill:C.muted},majorGridlines:{fill:C.grid,width:1}},xAxis:{title:{text:'Positif pada training',textStyle:{typeface:FONT,fontSize:20}},textStyle:{typeface:FONT,fontSize:18,fill:C.ink}},dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0',textStyle:{typeface:FONT,fontSize:22,fill:C.ink}}});
  txt(s,'184 istilah\n109 label terpilih',887,196,320,125,35,C.green,true);
  txt(s,'Seleksi hanya dari training\n\n66 label memiliki\nkurang dari 120 positif\n\n0 = tidak tercatat',887,366,323,232,26);

  s=slide(p,'Representasi struktur dan sifat molekul','Bab II–III · Morgan dan delapan deskriptor',
    'Morgan radius 2 tanpa kiralitas memetakan lingkungan atom ke bit melalui hashing. Satu bit tidak identik dengan satu gugus unik karena collision. Delapan deskriptor dihitung dari struktur yang sama. Contoh vanilin mempunyai 25 bit aktif. Deskriptor digunakan langsung tanpa scaling karena pemisahan pohon bekerja per fitur.');
  const f1=box(s,'SMILES kanonik',64,153,265,90,28);const f2=box(s,'RDKit\nMorgan radius 2',500,153,284,90,26);const f3=box(s,'2.048 bit + 8 nilai\n2.056 fitur float32',945,153,270,90,26);connect(s,f1,f2);connect(s,f2,f3);
  table(s,[['Deskriptor','Informasi','Deskriptor','Informasi'],['MolWt','Massa molekul','TPSA','Luas polar topologis'],['MolLogP','Partisi lemak/air','NumRotatableBonds','Ikatan dapat berotasi'],['NumHDonors','Donor ikatan H','HeavyAtomCount','Atom selain H'],['NumHAcceptors','Akseptor ikatan H','RingCount','Jumlah cincin']],64,295,1152,283,[242,300,310,300],23);
  txt(s,'Morgan tidak memasukkan kiralitas. Manfaat setiap deskriptor belum diuji terpisah.',73,610,1120,39,24,C.muted);

  s=slide(p,'Pembagian berdasarkan kelompok molekul','Bab III–IV · Pembagian data dan validasi',
    'Kelompok terbentuk berdasarkan struktur tanpa stereo atau fingerprint historis 1.024 identik, dengan hubungan berantai. GroupShuffleSplit seed42 memisahkan 20% kelompok ke test. Seluruh kandidat memakai split sama. Inner folds bersifat per label, bukan satu tabel fold multilabel global yang sama untuk semua label.');
  const gt=box(s,'6.686 molekul\n5.363 kelompok',420,155,440,100,31);
  const tr=box(s,'Training: 5.353 molekul\nSeleksi label dan validasi',88,352,480,121,29);
  const te=box(s,'Test: 1.333 molekul\nEvaluasi model hasil refit',712,352,480,121,29);
  s.shapes.connect(gt,tr,{kind:'elbow',fromSide:'bottom',toSide:'top',line:{fill:C.green,width:2},head:{type:'arrow'}});
  s.shapes.connect(gt,te,{kind:'elbow',fromSide:'bottom',toSide:'top',line:{fill:C.green,width:2},head:{type:'arrow'}});
  txt(s,'Tidak ada overlap kelompok atau Morgan identik antarpartisi.\nKemiripan parsial dan scaffold sama masih dapat melintasi split.',85,533,1100,87,28,C.muted);

  s=slide(p,'Delapan kandidat eksperimen','Bab III · Kondisi eksperimen',
    'Empat kondisi berlaku untuk dua algoritma. B-A mengisolasi paket deskriptor pada baseline tetap. C-A dan D-B membandingkan hasil pencarian terhadap baseline pada representasi tetap. D-C dapat mencampur perubahan fitur dan parameter terpilih, terutama LightGBM. Semua kondisi menggunakan RDKit.');
  table(s,[['Kondisi','Representasi','Dimensi','Pengaturan'],['A','Morgan','2.048','Baseline 100 pohon'],['B','Morgan + 8 deskriptor','2.056','Baseline 100 pohon'],['C','Morgan','2.048','Optuna, 8 jam'],['D','Morgan + 8 deskriptor','2.056','Optuna, 8 jam']],64,170,1152,335,[150,420,180,402],27);
  txt(s,'Dua algoritma × empat kondisi = delapan kandidat\nKohort, label, dan fold pada seed yang sama tetap konsisten',73,555,1130,80,29,C.green,true);

  s=slide(p,'Pemodelan dengan Binary Relevance','Bab II–III · Model dan pembobotan',
    'Setiap label memakai satu klasifier biner. Balanced sample weight N/(2Nc) dihitung pada training setiap fold, lalu pada seluruh training untuk final. XGBoost min_child_weight membatasi Hessian, bukan jumlah sampel. Kedua algoritma memakai enam thread CPU dan random_state42. Tidak ada GPU pada eksperimen skripsi ini.');
  table(s,[['Aspek','XGBoost','LightGBM'],['Konfigurasi','tree_method = hist','boosting_type = gbdt'],['Kendali kompleksitas','max_depth, min_child_weight, gamma','max_depth, num_leaves, min_child_samples'],['Baseline','100 pohon, learning_rate 0,3','100 pohon, learning_rate 0,1'],['Komputasi','CPU, 6 thread, seed model 42','CPU, 6 thread, seed model 42']],64,165,1152,310,[230,448,474],24);
  txt(s,'109 model biner per kandidat\nBobot kelas dihitung hanya dari bagian pelatihan label terkait',73,536,1120,94,31,C.green,true);

  s=slide(p,'Rancangan dan biaya optimasi Optuna','Bab III–IV · Model dan hasil optimasi',
    'Satu recipe dipakai untuk seluruh 109 label dalam satu trial, dievaluasi pada lima fold. Anggaran sama tidak menyamakan jumlah trial atau kapasitas. TPE memiliki 10 startup trial, sehingga best XGBoost trial2 berasal dari fase awal. Tidak ada early stopping/pruning atau kontrol strategi pencarian lain.');
  table(s,[['Studi','Trial selesai','Best trial','AP tuning'],['XGBoost C','12','2','0,267352'],['XGBoost D','12','2','0,298033'],['LightGBM C','104','56','0,270096'],['LightGBM D','74','73','0,301979']],64,165,1152,290,[320,235,220,377],26);
  txt(s,'8 jam per studi. Satu trial selesai menilai 109 label × 5 fold.\nBest XGBoost berasal dari fase awal 10 trial. Indeks trial mulai dari nol.',73,509,1135,119,28,C.muted);

  s=slide(p,'Validasi, pemilihan, dan evaluasi akhir','Bab III–IV · Alur perataan AP',
    'Tuning memakai seed fold42. Sesudah recipe tetap, semua kandidat dievaluasi pada seed7,21,42,84,100 dengan model random_state42. Rata-rata validasi bukan AP atas pooled OOF. Setelah pilih, seluruh kandidat direfit pada seluruh training. Test AP dihitung per label kemudian dirata-rata tanpa CV. Hasil tetap eksploratori dan bukan nestedCV.');
  let av=[box(s,'Rata-rata\n5 AP fold\nuntuk satu label',64,179,307,160,29),box(s,'Rata-rata\n109 label\nuntuk satu seed',486,179,307,160,29),box(s,'Rata-rata\n5 seed\nuntuk satu kandidat',907,179,307,160,29)];connect(s,av[0],av[1]);connect(s,av[1],av[2]);
  const sel=box(s,'Pilih kandidat\ndari mean AP validasi',64,438,307,117,27);const refit=box(s,'Refit 8 kandidat\npada seluruh training',486,438,307,117,27);const test=box(s,'Evaluasi test\nRata-rata 109 label',907,438,307,117,27);connect(s,sel,refit);connect(s,refit,test);
  txt(s,'Validasi menentukan pilihan. Test menilai model hasil pelatihan ulang.',73,605,1135,39,26,C.muted);

  s=slide(p,'LightGBM D terpilih berdasarkan validasi','Bab IV · Macro AP validasi lima pengulangan',
    'Gunakan grafik untuk pola delapan kandidat, kemudian sebut angka tepat D. Mean LightGBM D0,299731 SD0,001360; XGB D0,296959 SD0,001128. Selisih0,002772 positif pada lima seed. SD deskriptif, bukan CI. Nilai semua mean dan SD tersedia pada slide cadangan27. Tidak ada uji signifikansi.');
  chart(s,'bar',['A','B','C','D'],[{name:'XGBoost',values:'ABCD'.split('').map(k=>by['xgb_'+k].cv_ap_mean),fill:C.blue},{name:'LightGBM',values:'ABCD'.split('').map(k=>by['lgbm_'+k].cv_ap_mean),fill:C.orange}],64,160,1152,370);
  txt(s,'LightGBM D: mean 0,299731, SD 0,001360\nSelisih mean terhadap XGBoost D: +0,002772',73,552,1125,83,30,C.green,true);
  txt(s,'Mean lima seed. SD pada tabel cadangan. Perbedaan belum diuji signifikan.',73,634,1130,28,19,C.muted);

  s=slide(p,'Hasil test delapan kandidat','Bab IV · Metrik utama test, threshold 0,5',
    'Seluruh label mempunyai kedua kelas pada test, sehingga cakupan metrik sama109 label. Angka AP dan AUROC berasal dari skor, P/R/F1 dari keputusan threshold0,5. D terbaik AP/AUROC, B terbaik precision/F1, C terbaik recall. Jangan memilih ulang model dari test.');
  const results=[['Kandidat','AP','AUROC','Precision','Recall','Macro F1']];
  for(const c of facts.candidates)results.push([c.key.replace('xgb_','XGB ').replace('lgbm_','LGBM '),...['auprc','auroc','precision','recall','macro_f1_0_5'].map(k=>fmt(c[k],4))]);
  table(s,results,64,155,1152,411,[218,176,188,194,181,195],23,[6,8]);
  txt(s,'D tertinggi pada AP dan AUROC. B tertinggi pada F1 di threshold 0,5.',73,606,1140,42,26,C.green,true);

  s=slide(p,'AP lebih tinggi, F1 pada 0,5 lebih rendah','Bab IV · LightGBM B dan D pada test',
    'Kontras D-B: AP +0,014152, F1 -0,027565. AP menilai ranking pada rentang threshold; F1 menilai keputusan satu threshold. D recall0,515089 lebih tinggi dari B0,368496, precision0,213862 lebih rendah dari B0,298800. Model tetap D karena pilihan berdasarkan AP validasi yang dibekukan.');
  chart(s,'bar',['AP','Precision','Recall','F1'],[{name:'LightGBM B',values:['auprc','precision','recall','macro_f1_0_5'].map(k=>by.lgbm_B[k]),fill:C.blue},{name:'LightGBM D',values:['auprc','precision','recall','macro_f1_0_5'].map(k=>by.lgbm_D[k]),fill:C.orange}],64,173,1152,363,{yAxis:{min:0,max:.6,majorUnit:.2,numberFormatCode:'0.0',textStyle:{typeface:FONT,fontSize:20,fill:C.muted},majorGridlines:{fill:C.grid,width:1}}});
  txt(s,'AP menilai pemeringkatan skor. F1 menilai keputusan pada satu ambang.\nThreshold 0,5 adalah aturan tetap yang belum dikalibrasi atau dioptimalkan.',73,564,1135,90,28,C.green,true);

  s=slide(p,'Dampak fitur dan tuning pada test','Bab IV · Kontras antar-kondisi',
    'Tunjukkan bahwa fitur B-A dan D-C menaikkan AP/F1 secara agregat, sedangkan tuning C-A dan D-B menaikkan AP tetapi menurunkan F1. Recall tidak selalu ikut naik setelah deskriptor. D-C LightGBM tidak mengisolasi fitur karena recipe berbeda. Selisih adalah skor absolut, bukan persen relatif.');
  const cats=['B−A','D−C','C−A','D−B'];const pairs=[['B','A'],['D','C'],['C','A'],['D','B']];
  for(const [j,key,title]of [[0,'auprc','Perubahan macro AP'],[1,'macro_f1_0_5','Perubahan macro F1']]){
    txt(s,title,72+j*594,151,560,45,28,C.green,true);
    const ser=['xgb','lgbm'].map((alg,i)=>({name:i?'LightGBM':'XGBoost',values:pairs.map(([a,b])=>by[alg+'_'+a][key]-by[alg+'_'+b][key]),fill:i?C.orange:C.blue}));
    chart(s,'bar',cats,ser,64+j*594,211,558,338,{yAxis:{min:-.04,max:.06,majorUnit:.02,numberFormatCode:'0.00',textStyle:{typeface:FONT,fontSize:18,fill:C.muted},majorGridlines:{fill:C.grid,width:1}},dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.000',textStyle:{typeface:FONT,fontSize:15,fill:C.ink}}});
  }
  txt(s,'B−A memakai parameter baseline tetap. D−C dapat melibatkan parameter berbeda.\nTuning C−A dan D−B meningkatkan AP sekaligus menurunkan F1 pada 0,5.',73,574,1135,78,26,C.muted);

  function curveChart(sl,key,x,y,w,h){
    const rows=curves.rows.filter(r=>r.candidate===key).sort((a,b)=>a.iteration-b.iteration);
    const chartObj=chart(sl,'scatter',[],[{name:'Training',xValues:rows.map(r=>r.iteration),values:rows.map(r=>r.train_macro_ap),line:{fill:C.blue,width:3},marker:{symbol:'none'}},{name:'Validasi',xValues:rows.map(r=>r.iteration),values:rows.map(r=>r.validation_macro_ap),line:{fill:C.orange,width:3,style:'dashed'},marker:{symbol:'circle',size:4,fill:C.orange}}],x,y,w,h,{
      scatterOptions:{style:'lineWithMarkers'},dataLabels:{showValue:false},
      xAxis:{min:0,max:rows.at(-1).iteration,numberFormatCode:'0',majorUnit:key.endsWith('A')?25:300,title:{text:'Jumlah pohon',textStyle:{typeface:FONT,fontSize:20}},textStyle:{typeface:FONT,fontSize:19,fill:C.muted},majorGridlines:null},
      yAxis:{min:0,max:1,majorUnit:.25,numberFormatCode:'0.00',title:{text:'Macro AP',textStyle:{typeface:FONT,fontSize:20}},textStyle:{typeface:FONT,fontSize:19,fill:C.muted},majorGridlines:{fill:C.grid,width:1}}});
    return chartObj;
  }
  s=slide(p,'Kurva terhadap jumlah pohon','Bab IV · Learning curve LightGBM, seed 42',
    'Dua panel dipilih dari delapan kandidat untuk memperlihatkan baseline dan model terpilih. Data titik aktual berasal dari learning_curve_summary.json yang juga menjadi sumber gambar laporan. A training0,919137 validation0,250249 pada100. D training sekitar0,815 validation0,301979 pada1100, puncak terekam850. Sumbu x berbeda batas sesuai jumlah pohon aktual, sumbu y sama. Bukan ukuran sampel; bukan early stopping; tidak memilih ulang recipe.');
  txt(s,'LightGBM A: baseline',72,145,550,44,29,C.green,true);txt(s,'LightGBM D: hasil Optuna',678,145,540,44,29,C.green,true);
  curveChart(s,'lgbm_A',63,201,551,346);curveChart(s,'lgbm_D',667,201,551,346);
  txt(s,'Gap training–validasi tetap terlihat. Baseline menunjukkan indikasi overfitting.\nLima fold, 109 label, satu seed. Kurva tidak digunakan untuk memilih ulang model.',73,576,1135,78,26,C.muted);
  note(s,'Data actual checkpoint, tidak diinterpolasi sebagai hasil baru. Garis menghubungkan titik tercatat. Endpoint validasi setiap kandidat dicocokkan dengan skor seed42 pada artefak hasil. Kurva merupakan diagnostik tersimpan dan tidak memakai test.',[REPORT+'/src/2.Isi/Bab4.tex',REPORT+'/scripts/build_learning_curves.py',curvePath]);

  s=slide(p,'Kinerja per label perlu dibaca bersama support','Bab IV · Contoh label LightGBM D pada test',
    'Contoh label mengikuti tabel BabIV, tidak hanya menampilkan label berhasil. Popcorn AP tinggi dengan tiga positif belum bukti stabil. Tea dan narcissus menunjukkan kesulitan label tertentu. Semua AP per label ada pada lampiran. Label macro bobot sama tidak berarti ketidakpastian sama.');
  const labels=['fruity','floral','vanilla','tea','narcissus','popcorn'];const lt=[['Label','Positif test','AP','F1 pada 0,5']];
  for(const label of labels){const r=facts.labels.find(r=>r.label===label);lt.push([label,String(r.positives),fmt(r.ap),fmt(r.f1)]);}
  table(s,lt,64,162,1152,344,[370,240,270,272],27);
  txt(s,'Popcorn: AP 0,916667 berasal dari hanya tiga contoh positif.\nSkor tinggi pada sampel kecil belum menunjukkan kinerja yang stabil.',73,550,1135,91,28,C.green,true);

  s=slide(p,'Perbandingan kontekstual dengan Suh','Bab IV · Hasil pada kondisi masing-masing studi',
    'Suh data8681 sepuluh sumber100 label, penelitian6686 lima sumber109 label. AUPRC Suh dan AP proyek belum terbukti identik rumus/averaging. Data, label, kurasi, split, tuning dan threshold berbeda. Jangan kurangkan angka lintas studi sebagai peningkatan atau efek Optuna. Bukti manfaat perubahan metode berasal dari kontras internal.');
  table(s,[['Studi dan konfigurasi','AUROC','AUPRC / macro AP'],['Suh: XGBoost, Morgan','0,828','0,237'],['Suh: LightGBM, Morgan','0,810','0,228'],['Penelitian ini: XGBoost A','0,809232','0,249043'],['Penelitian ini: LightGBM A','0,809417','0,252837'],['Penelitian ini: LightGBM D','0,842985','0,310531']],64,162,1152,324,[628,220,304],25);
  txt(s,'Data, label, split, konfigurasi, dan definisi AUPRC/AP berbeda.\nAngka tidak menjadi dasar klaim superioritas antarpenelitian.',73,541,1135,95,30,C.green,true);
  note(s,'Suh Tabel2 melaporkan Morgan-XGB AUROC0.828 AUPRC0.237 dan Morgan-LGBM0.810/0.228. Angka penelitian berasal dari test tersimpan. Presisi sengaja mengikuti sumber. Baseline A bukan replikasi persis konfigurasi Suh.',[REPORT+'/src/2.Isi/Bab4.tex','https://www.nature.com/articles/s42004-025-01651-7',ML+'/KODE_ML/04_Hasil/comparison_all.csv']);

  s=slide(p,'Arsitektur lokal Essenza','Bab III–IV · Implementasi melalui komputer dan Android',
    'Android tidak memuat runtime inferensi model. USB adb reverse menghubungkan localhostHP ke API komputer. PC memvalidasi satu struktur, menghitung fitur, memuat109model asli, mengirim109skor. Frontend memeriksa kontrak dan menyimpan hasil pada perangkat. Prediksi baru membutuhkan PC dan layanan aktif.');
  const ar1=box(s,'Android\nPilih satu struktur\nKirim SMILES',65,208,248,181,27);
  const ar2=box(s,'PC: FastAPI + RDKit\nValidasi struktur\nHitung 2.056 fitur',365,208,248,181,27);
  const ar3=box(s,'PC: LightGBM asli\n109 model biner\nHasilkan skor',665,208,248,181,27);
  const ar4=box(s,'Android\nTampilkan hasil\nSimpan Riwayat',965,208,248,181,27);
  connect(s,ar1,ar2);connect(s,ar2,ar3);connect(s,ar3,ar4);
  txt(s,'USB',310,172,60,35,20,C.muted);txt(s,'USB',909,172,60,35,20,C.muted);
  txt(s,'Model dan preprocessing berjalan pada komputer lokal.\nHasil tersimpan dapat dibuka pada HP tanpa prediksi baru.',73,498,1135,103,32,C.green,true);
  note(s,'Arsitektur aktif native LightGBM, tanpa ONNX/TFLite Android. Gunakan adb reverse untuk127.0.0.1:8000. Katalog lokal, layanan eksternal mati secara default. Diagram mengikuti batas proses pada laporan aktif.',[REPORT+'/src/2.Isi/Bab3.tex',APP+'/AGENTS.md',APP+'/docs/LOCAL_DEVELOPMENT.md']);

  s=slide(p,'Pemilihan struktur dan hasil prediksi','Bab IV · Antarmuka Essenza',
    'Screenshot asli laporan. C2H6O menghasilkan kandidat dimetil eter COC dan etanol CCO; pengguna konfirmasi satu. Hasil etanol mempunyai7label positif termasuk Ethereal95,3%. Tangkapan menunjukkan awal daftar, tidak seluruh label. Persen merupakan skor yang belum dikalibrasi, bukan intensitas. Screenshot merupakan bukti tersimpan.');
  await image(s,REPORT+'/assets/pics/essenza_pemilihan_struktur.png','Antarmuka asli pemilihan struktur C2H6O',69,151,229,496);
  await image(s,REPORT+'/assets/pics/essenza_hasil_etanol.png','Antarmuka asli hasil prediksi etanol',339,151,229,496);
  txt(s,'C2H6O mempunyai\nlebih dari satu struktur',637,190,550,100,35,C.green,true);
  txt(s,'Konfirmasi struktur sebelum prediksi\n\nEtanol: 7 label pada threshold 0,5\nEthereal: skor model 95,3%\n\nSkor belum dikalibrasi sebagai\npeluang persepsi manusia',637,337,550,270,27);
  note(s,'Dua screenshot digunakan tanpa mengganti isi atau mengarang tampilan. Gambar berasal dari naskah sumber dan bukan tangkapan layar pengujian baru pada pekerjaan ini.',[REPORT+'/src/2.Isi/Bab4.tex',REPORT+'/assets/pics/essenza_pemilihan_struktur.png',REPORT+'/assets/pics/essenza_hasil_etanol.png']);

  s=slide(p,'Bukti pengujian implementasi','Bab IV · Verifikasi dan pengujian fungsional',
    'Bedakan sumber tiap bukti. Parity34×109 menguji kesamaan terhadap model sumber, bukan akurasi100%.82tesUI menggunakan tiruan pada alur,18tesAPI terdiri14endpoint4integritas. Perangkat fisik SamsungSM-G990E pada bukti lama. Ini tidak menggantikan evaluasi dataset atau sensori.');
  table(s,[['Pemeriksaan','Bukti tersimpan','Arti hasil'],['Integritas dan prediksi','109 model; 34 input; 3.706 skor','Maksimum selisih 0, keputusan berbeda 0 pada cakupan uji'],['Logika dan antarmuka','82 tes JavaScript lulus','Alur aplikasi dalam skenario uji'],['API dan model','18 tes endpoint/integritas lulus','Kontrak dan jalur layanan yang diperiksa'],['Android fisik','Prediksi contoh dan penyimpanan','Fungsi yang diuji pada Samsung SM-G990E']],64,166,1152,360,[300,352,500],24);
  txt(s,'Kesamaan implementasi tidak membuktikan generalisasi, validasi sensori,\natau manfaat pengguna.',73,565,1135,83,28,C.green,true);
  note(s,'Bukti pengujian sebelumnya, tidak dijalankan ulang di sini.18tes =14endpoint+4integritas.32vektortrainingbeku+vanilin+etanol. Skenario HP termasuk penolakan input, Riwayat/Koleksi dan pemulihan layanan.',[REPORT+'/src/2.Isi/Bab4.tex',APP+'/docs/MIGRATION_FULL_LOCAL_20261107.md','C:/Users/ACER/Documents/ChatGPT/Project Skripsi/output/full_local_20261106/native-parity.json']);

  s=slide(p,'Keterbatasan dan arah pengembangan','Bab IV–V · Keterbatasan dan saran',
    'Prioritaskan kelemahan yang mengubah simpulan. Test pernah diakses dan CV tidak nested. Alias/anotasi belum tervalidasi sensori. Grup identik bukan scaffold split;616kelompok1474molekul fitur gabungan identik target berbeda. Usulan bukan hasil yang sudah dilakukan.');
  table(s,[['Keterbatasan','Arah evaluasi berikutnya'],['Test pernah diakses, CV belum nested','Data eksternal baru dan pemisahan seleksi–evaluasi'],['Anotasi tidak lengkap, alias belum ditinjau ahli','Tinjauan pakar dan audit definisi target'],['Fitur mengabaikan chirality, grup belum scaffold','Uji representasi stereokimia dan scaffold split'],['Belum mengisolasi fitur/bobot/strategi pencarian','Ablasi dan kontrol eksperimen yang sesuai'],['Aplikasi bergantung PC, manfaat belum dievaluasi','Pengujian pengguna serta operasional terukur']],64,162,1152,401,[545,607],25);
  txt(s,'Hasil bersifat eksploratori. Selisih belum diuji signifikan secara statistik.',73,606,1135,44,27,C.green,true);

  s=slide(p,'Simpulan','Bab V · Simpulan dan kontribusi',
    'Tutup dengan jawaban tujuan. LightGBMD terpilih menurut meanAPvalidasi, bukan semua metrik. Tambahan deskriptor dan hasilOptuna menaikkanAP, tuning menurunkanF1pada0,5. Integrasi model asli berjalan pada cakupan uji teknis. Sampaikan eksploratori tanpa melemahkan bukti internal yang memang tersedia.');
  lines(s,['LightGBM D terpilih dengan mean macro AP validasi 0,299731','Tambahan deskriptor dan optimasi meningkatkan AP,\ndengan manfaat yang tidak merata pada metrik dan label','Essenza mengintegrasikan RDKit dan model asli pada PC lokal','Hasil menjadi bukti empiris eksploratori pada data yang diperiksa'],73,162,1135,31,111);

  // Hidden slides preserve detailed evidence for questions during the defense.
  s=slide(p,'Cadangan: mean dan SD AP validasi','Bab IV dan lampiran · Lima pengulangan',
    'Gunakan angka tepat ketika ditanya selisih kecil. SD sampel dihitung dengan ddof1. Antarseed bukan data independen. Seleksi tetap meanAP. Tabel per seed tersedia pada lampiran asli.',true);
  table(s,[['Kandidat','Mean AP validasi','SD sampel'],...facts.candidates.map(c=>[c.key.replace('xgb_','XGBoost ').replace('lgbm_','LightGBM '),fmt(c.cv_ap_mean),fmt(c.cv_ap_sd)])],64,160,1152,432,[480,360,312],26,[8]);

  s=slide(p,'Cadangan: parameter hasil Optuna','Bab IV · Parameter terpilih untuk pelatihan akhir',
    'Desimal dibulatkan untuk presentasi. Fitting asli memakai presisi penuh tersimpan. XGBoost C/Drecipe sama pada runini, tetapi studi terpisah. LightGBMC/D berbeda, sehingga D-C tidak mengisolasi fitur.',true);
  table(s,[['Parameter','XGB C / D','LGBM C','LGBM D'],['n_estimators','1.200','400','1.100'],['learning_rate','0,005394','0,028581','0,007598'],['max_depth','8','6','7'],['colsample_bytree','0,882710','0,740236','0,393844'],['subsample','0,684936','0,875156','0,896796'],['reg_alpha','0,000019','0,092028','0,000038'],['reg_lambda','0,008261','5,274218','0,267942'],['min_child_samples','—','16','41'],['num_leaves','—','29','75']],64,153,1152,456,[420,244,244,244],23);
  txt(s,'XGB: min_child_weight 2,814509; gamma 2,623782. LGBM: subsample_freq 1.',73,629,1135,30,20,C.muted);

  s=slide(p,'Cadangan: ruang pencarian hiperparameter','Bab III · Konfigurasi pencarian Optuna',
    'Rentang numerik keputusan eksperimen, bukan batas baku library atau optimum. LR,alpha,lambda log. XGBminchildweight1–30log gamma0–5. LGBMnumleaves8–min128,2^d dan minchildsamples10–150. Subsamplefreq1tetap. Baseline tidak seluruhnya di dalam ruang pencarian.',true);
  table(s,[['Parameter bersama','Rentang'],['n_estimators','100–1.600, langkah 100'],['learning_rate','0,005–0,20, skala log'],['max_depth','3–8'],['colsample_bytree','0,30–1,00'],['subsample','0,60–1,00'],['reg_alpha','10⁻⁶–10, skala log'],['reg_lambda','10⁻³–100, skala log']],64,156,1152,358,[535,617],26);
  txt(s,'Tambahan XGB: min_child_weight dan gamma\nTambahan LGBM: min_child_samples dan num_leaves; subsample_freq tetap 1',73,558,1135,88,26,C.muted);

  s=slide(p,'Cadangan: definisi dan agregasi metrik','Bab II–III · Evaluasi ranking dan keputusan',
    'AP pada penelitian adalah noninterpolated averageprecision bukan trapezoidPR-AUC. MacroF1 bukan F1 dari meanprecision/recall. AP/AUROCscore based, F1thresholdbased. Pada validasi fold-label-seed masingmasingbobot sama. Pada test cukup label setelah refit. Rumus ditampilkan dalam teks agar editable.',true);
  table(s,[['Ukuran','Operasi utama'],['AP satu label','Σ (kenaikan recall × precision)'],['Macro AP','Rata-rata AP seluruh label'],['Precision / recall','TP / (TP + FP)   dan   TP / (TP + FN)'],['F1 per label','2TP / (2TP + FP + FN)'],['Macro F1','Rata-rata F1 tiap label'],['Validasi penelitian','Mean fold, kemudian mean label, kemudian mean seed']],64,160,1152,370,[360,792],27);
  txt(s,'AP bergantung pada urutan skor. Mengganti threshold keputusan saja\ntidak mengubah AP atau AUROC.',73,567,1135,80,28,C.green,true);
  note(s,'Definisi mengikuti BabII/III dan sklearnaverage_precision_score. RumusAPtidak memakai interpolasi trapesium. Tidak ada latihan angka sintetis yang dicampurkan sebagai hasil penelitian.',[REPORT+'/src/2.Isi/Bab2.tex',REPORT+'/src/2.Isi/Bab3.tex','https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.average_precision_score.html']);

  s=slide(p,'Cadangan: confusion matrix dan accuracy','Bab IV · Hitungan gabungan pada test, threshold 0,5',
    'Total pasangan1333×109=145297. Hitungan adalah gabungan seluruhlabel. F1 dari hitungan gabungan merupakan micro, tidak sama macro. Allnegative TN139626 FN5671 TP0FP0, accuracy0.960970. Nol target=tidaktercatat. FPtidak otomatis kesalahansensori.',true);
  const conf=[['Kandidat','TP','TN','FP','FN']];for(const key of ['lgbm_B','lgbm_D']){const c=by[key];conf.push([key.replace('lgbm_','LightGBM '),...['tp','tn','fp','fn'].map(k=>c.confusion[k].toLocaleString('id-ID'))]);}
  conf.push(['Semua negatif','0','139.626','0','5.671']);
  table(s,conf,64,168,1152,251,[360,198,198,198,198],27);
  txt(s,'145.297 pasangan molekul–label\nAccuracy D: 0,923660. Semua negatif: 0,960970.\nSemua negatif mempunyai recall dan F1 nol.',73,472,1135,137,30,C.green,true);

  s=slide(p,'Cadangan: kurva XGBoost A dan D','Bab IV · Learning curve, lima fold seed 42',
    'Dua panel dari data diagnostik asli. XGBAvalidationpuncak30kemudianturunhingga100. XGBDterusnaiksampai1200titikterakhir. Itu belummenjaminjumlahpohonoptimalatauplateau. Seed42kurvatidakmenggantikanmean5seed. Ysam a0–1, xmax100vs1200.',true);
  txt(s,'XGBoost A: baseline',72,145,550,44,29,C.green,true);txt(s,'XGBoost D: hasil Optuna',678,145,540,44,29,C.green,true);
  curveChart(s,'xgb_A',63,201,551,346);curveChart(s,'xgb_D',667,201,551,346);
  txt(s,'Validation D masih meningkat sampai batas 1.200 pohon yang diperiksa.\nPola tersebut belum membuktikan titik optimum global.',73,576,1135,78,26,C.muted);
  note(s,'Titik aktual dari artefak diagnostik. Endpoint cocok dengan validasi asli seed42. Lihat seluruh8kurva pada grafik laporan.',[REPORT+'/src/2.Isi/Bab4.tex',curvePath]);

  s=slide(p,'Cadangan: referensi utama','Bab II–III · Rujukan metode dan komparasi',
    'Daftar singkat ini bukan pengganti33entri bibliografi skripsi. Catatan sumber rinci terdapat pada notes tiap slide dan peta sumber materi.',true);
  lines(s,['Suh, Hong, & Park (2025). Communications Chemistry, 8, 278.','Chen & Guestrin (2016). XGBoost. KDD.','Ke et al. (2017). LightGBM. NeurIPS.','Akiba et al. (2019). Optuna. KDD.','Dokumentasi scikit-learn 1.6.1: Average Precision dan grouped CV','Dokumentasi Optuna 4.5.0: TPESampler'],73,159,1135,28,76);
  note(s,'Referensi aktif dari pustaka.bib. Situs resmi dicantumkan untuk penelusuran konsep. Hindari mengasumsikan detail parameter Suh yang tidak dilaporkan.',[REPORT+'/pustaka.bib','https://www.nature.com/articles/s42004-025-01651-7','https://doi.org/10.1145/2939672.2939785','https://doi.org/10.1145/3292500.3330701','https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.average_precision_score.html','https://optuna.readthedocs.io/en/v4.5.0/reference/samplers/generated/optuna.samplers.TPESampler.html']);

  await fs.writeFile(ROOT+'/build/slide_index.json',JSON.stringify(slideIndex,null,2));
  return {slides:p.slides.items.length,mainSlides:26,backupSlides:p.slides.items.length-26};
}
