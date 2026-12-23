/* ================= CORE ================= */
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function h(tag,a={},...kids){const e=document.createElement(tag);for(const k in a){const v=a[k];if(v==null||v===false)continue;if(k==='class')e.className=v;else if(k==='style'&&typeof v==='object')Object.assign(e.style,v);else if(k==='html')e.innerHTML=v;else if(k==='text')e.textContent=v;else if(k.startsWith('on'))e.addEventListener(k.slice(2),v);else e.setAttribute(k,v===true?'':v);}for(const c of kids.flat()){if(c==null||c===false)continue;e.append(c.nodeType?c:document.createTextNode(c));}return e;}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const fmtBytes=n=>n<1024?n+' B':n<1048576?(n/1024).toFixed(1)+' KB':(n/1048576).toFixed(2)+' MB';
const extOf=n=>{const m=/\.([^.\/]+)$/.exec(n||'');return m?m[1].toLowerCase():''};
const baseName=n=>(n||'document').replace(/\.[^.]+$/,'');
const toU8=b=>b instanceof Uint8Array?b:new Uint8Array(b);
const dec=(u,enc='utf-8')=>{try{return new TextDecoder(enc).decode(u)}catch{return new TextDecoder().decode(u)}};
const u16=(b,o)=>b[o]|(b[o+1]<<8), u32=(b,o)=>(b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24))>>>0;
const be16=(b,o)=>(b[o]<<8)|b[o+1], be32=(b,o)=>((b[o]<<24)|(b[o+1]<<16)|(b[o+2]<<8)|b[o+3])>>>0;
const lsGet=(k,d)=>{try{const v=localStorage.getItem('folio.'+k);return v==null?d:JSON.parse(v)}catch{return d}};
const lsSet=(k,v)=>{try{localStorage.setItem('folio.'+k,JSON.stringify(v));return true}catch{return false}};

/* ---- library loader ---- */
const CDN='https://cdn.jsdelivr.net/npm/';
const LIBS={
 jszip:['jszip@3.10.1/dist/jszip.min.js'],
 pdfjs:['pdfjs-dist@3.11.174/build/pdf.min.js','pdfjs-dist@3.11.174/build/pdf.worker.min.js'],
 pdflib:['pdf-lib@1.17.1/dist/pdf-lib.min.js'],
 mammoth:['mammoth@1.8.0/mammoth.browser.min.js'],
 xlsx:['xlsx@0.18.5/dist/xlsx.full.min.js'],
 marked:['marked@12.0.2/marked.min.js'],
 purify:['dompurify@3.5.1/dist/purify.min.js'],
 turndown:['turndown@7.2.5/dist/turndown.js'],
 yaml:['js-yaml@4.1.1/dist/js-yaml.min.js'],
 pako:['pako@2.1.0/dist/pako.min.js'],
 katex:['katex@0.16.11/dist/katex.min.css','katex@0.16.11/dist/katex.min.js','katex@0.16.11/dist/contrib/auto-render.min.js'],
 html2pdf:['html2pdf.js@0.10.1/dist/html2pdf.bundle.min.js'],

 cm:['codemirror@5.65.16/lib/codemirror.css','codemirror@5.65.16/lib/codemirror.js','codemirror@5.65.16/addon/search/searchcursor.js','codemirror@5.65.16/addon/mode/simple.js','codemirror@5.65.16/addon/mode/overlay.js','codemirror@5.65.16/addon/mode/multiplex.js','codemirror@5.65.16/addon/edit/matchbrackets.js','codemirror@5.65.16/addon/edit/closebrackets.js','codemirror@5.65.16/addon/fold/foldcode.js','codemirror@5.65.16/addon/fold/foldgutter.js','codemirror@5.65.16/addon/fold/foldgutter.css','codemirror@5.65.16/addon/fold/brace-fold.js','codemirror@5.65.16/addon/fold/xml-fold.js','codemirror@5.65.16/addon/fold/indent-fold.js','codemirror@5.65.16/addon/fold/markdown-fold.js','codemirror@5.65.16/mode/xml/xml.js','codemirror@5.65.16/mode/javascript/javascript.js','codemirror@5.65.16/mode/css/css.js','codemirror@5.65.16/mode/htmlmixed/htmlmixed.js','codemirror@5.65.16/mode/markdown/markdown.js','codemirror@5.65.16/mode/yaml/yaml.js','codemirror@5.65.16/mode/stex/stex.js','codemirror@5.65.16/mode/python/python.js','codemirror@5.65.16/mode/sql/sql.js','codemirror@5.65.16/mode/shell/shell.js','codemirror@5.65.16/mode/clike/clike.js','codemirror@5.65.16/mode/properties/properties.js','codemirror@5.65.16/mode/toml/toml.js','codemirror@5.65.16/mode/rst/rst.js','codemirror@5.65.16/mode/php/php.js','codemirror@5.65.16/mode/ruby/ruby.js','codemirror@5.65.16/mode/go/go.js','codemirror@5.65.16/mode/rust/rust.js','codemirror@5.65.16/mode/powershell/powershell.js','codemirror@5.65.16/mode/diff/diff.js']
};
const _loaded={};
function loadOne(path){return _loaded[path]||(_loaded[path]=new Promise((res,rej)=>{const u=CDN+path;let e;if(path.endsWith('.css')){e=h('link',{rel:'stylesheet',href:u});e.onload=res;e.onerror=res;}else{e=h('script',{src:u});e.onload=res;e.onerror=()=>{delete _loaded[path];rej(new Error('Could not load a component ('+path.split('/')[0]+'). Check your connection.'))};}document.head.appendChild(e);}));}
async function need(...names){for(const n of names)for(const p of LIBS[n])await loadOne(p);}

/* ---- UI helpers ---- */
function toast(msg,kind){const lt=$('#toasts').lastElementChild;if(lt&&lt.textContent===msg)lt.remove();const t=h('div',{class:'toast'+(kind==='err'?' err':''),text:msg});$('#toasts').append(t);setTimeout(()=>t.remove(),kind==='err'?6000:3200);}
let busyN=0;function busy(on,msg){busyN+=on?1:-1;if(busyN<0)busyN=0;$('#busy').classList.toggle('on',busyN>0);if(msg)$('#busy span').textContent=msg;else if(on)$('#busy span').textContent='Working…';}
async function withBusy(msg,fn){busy(true,msg);await sleep(20);try{return await fn()}catch(e){console.error(e);toast(e.message||String(e),'err')}finally{busy(false)}}
function modal({title,body,buttons=[{label:'Close',value:null}],wide,onOpen}){return new Promise(res=>{const w=$('#modalwrap');w.innerHTML='';const mb=h('div',{class:'mb'});if(typeof body==='string')mb.innerHTML=body;else if(body)mb.append(body);
 const close=v=>{w.classList.remove('on');w.innerHTML='';document.removeEventListener('keydown',kd);res(v)};
 const mf=h('div',{class:'mf'},buttons.map(b=>h('button',{class:'btn'+(b.primary?' primary':''),onclick:()=>close(typeof b.value==='function'?b.value(mb):b.value),text:b.label})));
 const m=h('div',{class:'modal'+(wide?' wide':''),role:'dialog','aria-modal':'true'},h('h2',{text:title}),mb,mf);w.append(m);w.classList.add('on');
 const kd=e=>{if(e.key==='Escape')close(null);if(e.key==='Enter'&&e.target.tagName!=='TEXTAREA'&&buttons.some(b=>b.primary)){e.preventDefault();const b=buttons.find(b=>b.primary);close(typeof b.value==='function'?b.value(mb):b.value)}};
 document.addEventListener('keydown',kd);w.onclick=e=>{if(e.target===w)close(null)};onOpen&&onOpen(mb,close);setTimeout(()=>{const f=mb.querySelector('input,select,textarea');f&&f.focus()},30);});}
function ask(title,fields,okLabel='OK'){const f=h('form',{onsubmit:e=>e.preventDefault()});for(const d of fields){const id='f_'+d.name;if(d.type==='checkbox'){f.append(h('label',{class:'chk'},h('input',{type:'checkbox',id,checked:d.value?true:null}),d.label));continue}
 f.append(h('label',{for:id,text:d.label}));let el;if(d.type==='select'){el=h('select',{id},d.options.map(o=>{const[v,l]=Array.isArray(o)?o:[o,o];return h('option',{value:v,selected:String(v)===String(d.value)?true:null,text:l})}))}else if(d.type==='textarea'){el=h('textarea',{id});el.value=d.value??''}else{el=h('input',{id,type:d.type||'text',value:d.value??'',min:d.min,max:d.max,step:d.step,placeholder:d.placeholder||null,accept:d.accept||null})}f.append(el)}
 return modal({title,body:f,buttons:[{label:'Cancel',value:null},{label:okLabel,primary:true,value:mb=>{const o={};for(const d of fields){const el=mb.querySelector('#f_'+d.name);o[d.name]=d.type==='checkbox'?el.checked:d.type==='number'?parseFloat(el.value):d.type==='file'?el.files[0]:el.value}return o}}]});}
const confirmBox=(msg,ok='OK')=>modal({title:'Please confirm',body:h('p',{text:msg}),buttons:[{label:'Cancel',value:false},{label:ok,primary:true,value:true}]});
function ctxMenu(x,y,items){$$('.ctx').forEach(e=>e.remove());const m=h('div',{class:'ctx'},items.map(it=>it==='-'?h('hr',{style:'border:0;border-top:1px solid var(--line);margin:3px'}):h('button',{onclick:()=>{m.remove();it[2]()}},h('i',{class:it[0]}),it[1])));document.body.append(m);const r=m.getBoundingClientRect();m.style.left=Math.min(x,innerWidth-r.width-8)+'px';m.style.top=Math.min(y,innerHeight-r.height-8)+'px';setTimeout(()=>document.addEventListener('mousedown',function f(e){if(!m.contains(e.target)){m.remove();document.removeEventListener('mousedown',f)}}),0);}
function pickFile(accept,multiple){return new Promise(res=>{const i=h('input',{type:'file',accept:accept||null,multiple:multiple||null});i.onchange=()=>res(multiple?[...i.files]:i.files[0]);i.click();});}
const readAsDataURL=b=>new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)});

/* ---- ribbon builders ---- */
function rb(icon,title,fn,label){const b=h('button',{class:'rb',title,'aria-label':label&&!title.toLowerCase().includes(String(label).toLowerCase())?label+': '+title:title,type:'button'},h('i',{class:icon}),label?h('span',{text:label}):null);b.addEventListener('mousedown',e=>e.preventDefault());b.onclick=fn;return b;}
function grp(...k){return h('div',{class:'grp'},...k)}
function rsel(opts,fn,title,val){const s=h('select',{title,'aria-label':title},opts.map(o=>{const[v,l]=Array.isArray(o)?o:[o,o];return h('option',{value:v,text:l,selected:String(v)===String(val)?true:null})}));s.onchange=()=>fn(s.value,s);return s;}
function rcolor(icon,title,init,fn){const w=h('span',{class:'cpick',title});const b=h('span',{class:'rb',style:'--c:'+init},h('i',{class:icon}));const i=h('input',{type:'color',value:init,'aria-label':title});i.oninput=()=>{b.style.setProperty('--c',i.value)};i.onchange=()=>fn(i.value);w.append(b,i);w.apply=()=>fn(i.value);return w;}

/* ---- save / download ---- */
const DL_OK=new Set('gif png jpg jpeg webp mp4 webm txt json md docx pptx epub csv ttf html svg pdf xlsx zip fig ics mp3 m4a tif tiff otf woff2 psd ai sketch'.split(' '));
let _dl=null,DL_HOST=false;function getDL(){if(_dl)return _dl;_dl=(async()=>{try{if(!window.claude||!window.claude.use)return null;const d=await Promise.race([window.claude.use('downloads'),sleep(8000).then(()=>null)]);DL_HOST=!!d;return d}catch{return null}})();return _dl;}
const inFrame=(()=>{try{return window.top!==window}catch{return true}})();
const dlZipped=ext=>DL_HOST&&!DL_OK.has(ext);
async function toPngBlob(blob){try{const bm=await createImageBitmap(blob);const c=document.createElement('canvas');c.width=bm.width;c.height=bm.height;c.getContext('2d').drawImage(bm,0,0);return await new Promise(r=>c.toBlob(r,'image/png'))}catch{return null}}
async function saveFile(name,data,mime){let blob=data instanceof Blob?data:new Blob([data],{type:mime||'application/octet-stream'});const ext=extOf(name);const dl=await getDL();
 if(dl){const errOf=e=>(e&&e.code)||'unavailable';
  const done=(e)=>{const c=errOf(e);if(c==='declined'){toast('Save cancelled');return false}if(c==='rate_limited'){toast('Another save is waiting for your answer','err');return false}if(c==='host_unavailable'){toast('This app cannot save files. Open AnyDocument in a browser (anydocument.vercel.app) to download.','err');return false}if(c==='too_large'){toast('That file is too large to save here.','err');return false}return null};
  try{await dl.save({filename:name,data:blob});toast('Saved '+name);return true}catch(e){const c=errOf(e);
   if(c!=='rejected_extension'&&c!=='extension_not_enabled'){const r=done(e);if(r!==null)return r;console.warn('download host error',e)}
   else{
    // Images: convert to PNG rather than zipping
    if(/^image\//.test(blob.type)||/^(bmp|ico|cur|heic|heif|avif|jfif|pjpeg|pjp|apng|tga|jxl)$/.test(ext)){const png=await toPngBlob(blob);if(png){const n2=baseName(name)+'.png';try{await dl.save({filename:n2,data:png});toast('Saved as '+n2+' — this viewer cannot save .'+ext+' files');return true}catch(e2){const r=done(e2);if(r!==null)return r}}}
    // Anything else: deliver the exact file inside a .zip
    try{await need('jszip');const z=new JSZip();z.file(name,blob);const zb=await z.generateAsync({type:'blob',compression:'DEFLATE'});await dl.save({filename:name+'.zip',data:zb});toast(name+' saved inside a .zip — this viewer only hands out common file types. For direct .'+ext+' downloads use anydocument.vercel.app');return true}catch(e3){const r=done(e3);if(r!==null)return r;console.warn(e3)}
   }}}
 const a=h('a',{href:URL.createObjectURL(blob),download:name});document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},4000);toast('Downloaded '+name);return true;}
async function copyText(t){try{await navigator.clipboard.writeText(t);toast('Copied to clipboard')}catch{toast('Copy was blocked by the browser','err')}}

/* ---- binary / xml helpers ---- */
function parseXML(s){if(typeof s!=='string')s=dec(s);s=s.replace(/^﻿/,'');const d=new DOMParser().parseFromString(s,'application/xml');const er=d.getElementsByTagName('parsererror')[0];if(er&&!d.documentElement.childElementCount){const d2=new DOMParser().parseFromString(s,'text/html');d2._html=true;return d2}return d;}
const xall=(el,n)=>el?[...el.getElementsByTagNameNS('*',n)]:[];
const x1=(el,n)=>el?el.getElementsByTagNameNS('*',n)[0]||null:null;
const kids=(el,n)=>el?[...el.children].filter(c=>!n||c.localName===n):[];
const kid=(el,n)=>el?[...el.children].find(c=>c.localName===n)||null:null;
function at(el,n){if(!el||!el.attributes)return null;for(const a of el.attributes)if(a.localName===n||a.name===n)return a.value;return null;}
function resolvePath(base,rel){if(!rel)return base;rel=decodeURIComponent(rel.split('#')[0]);if(rel.startsWith('/'))return rel.slice(1);const parts=base.split('/');parts.pop();for(const p of rel.split('/')){if(p==='..')parts.pop();else if(p!=='.'&&p!=='')parts.push(p)}return parts.join('/');}
function zfile(zip,path){if(!path)return null;path=path.replace(/^\//,'');let f=zip.file(path);if(f)return f;const lo=path.toLowerCase();return zip.file(new RegExp('^'+lo.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'$','i'))[0]||null;}
async function ztext(zip,path){const f=zfile(zip,path);return f?await f.async('string'):null}
async function zbin(zip,path){const f=zfile(zip,path);return f?await f.async('uint8array'):null}
function sniffMime(b,name){if(b[0]===0xFF&&b[1]===0xD8)return'image/jpeg';if(b[0]===0x89&&b[1]===0x50)return'image/png';if(b[0]===0x47&&b[1]===0x49)return'image/gif';if(b[0]===0x42&&b[1]===0x4D)return'image/bmp';if(b[8]===0x57&&b[9]===0x45&&b[10]===0x42)return'image/webp';const e=extOf(name||'');return{svg:'image/svg+xml',emf:'image/emf',wmf:'image/wmf',tif:'image/tiff',tiff:'image/tiff',jpg:'image/jpeg',jpeg:'image/jpeg',png:'image/png',gif:'image/gif'}[e]||(b[0]===0x3C?'image/svg+xml':'application/octet-stream');}
const blobURL=(b,mime)=>URL.createObjectURL(new Blob([b],{type:mime||sniffMime(b)}));
function u8ToB64(b){let s='';for(let i=0;i<b.length;i+=0x8000)s+=String.fromCharCode.apply(null,b.subarray(i,i+0x8000));return btoa(s);}
function b64ToU8(s){const bin=atob(s.replace(/[^A-Za-z0-9+/=]/g,''));const u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);return u;}
const dataURL=(b,mime)=>'data:'+(mime||sniffMime(b))+';base64,'+u8ToB64(b);
function extractStrings(b,min=4){const out=[];let cur='';const flush=()=>{if(cur.trim().length>=min)out.push({o:0,s:cur.trim()});cur=''};
 // UTF-16LE runs
 const u16r=[];let s16='';for(let i=0;i+1<b.length;i+=2){const c=b[i]|(b[i+1]<<8);if((c>=32&&c<0xD800&&c!==0xFFFF)||c===9||c===10||c===13){s16+=String.fromCharCode(c)}else{if(s16.replace(/\s/g,'').length>=min&&/[\p{L}]{2}/u.test(s16))u16r.push(s16);s16=''}}if(s16.length>=min)u16r.push(s16);
 for(let i=0;i<b.length;i++){const c=b[i];if((c>=32&&c<127)||c===9||c===10||c===13||c>=0xA0)cur+=String.fromCharCode(c);else flush()}flush();
 const a8=out.map(x=>x.s).filter(s=>/[A-Za-z]{3}/.test(s)&&(s.match(/[A-Za-z ]/g)||[]).length/s.length>.7);
 const t16=u16r.filter(s=>{const l=(s.match(/[\p{L}\s.,]/gu)||[]).length;return l/s.length>.75});
 return {utf16:t16,ascii:a8};}
function carveImages(b,max=60){const out=[];for(let i=0;i<b.length-8&&out.length<max;i++){if(b[i]===0xFF&&b[i+1]===0xD8&&b[i+2]===0xFF&&(b[i+3]&0xF0)===0xE0||b[i]===0xFF&&b[i+1]===0xD8&&b[i+2]===0xFF&&b[i+3]===0xDB){let j=i+2,ok=false;while(j<b.length-1){if(b[j]!==0xFF){j++;continue}const m=b[j+1];if(m===0xD9){ok=true;j+=2;break}if(m===0xD8||m===0x01||(m>=0xD0&&m<=0xD7)||m===0xFF||m===0){j++;continue}const len=be16(b,j+2);if(m===0xDA){j+=2+len;while(j<b.length-1&&!(b[j]===0xFF&&b[j+1]!==0&&!(b[j+1]>=0xD0&&b[j+1]<=0xD7)))j++;continue}j+=2+len}if(ok&&j-i>800){out.push({mime:'image/jpeg',data:b.slice(i,j)});i=j-1}}
 else if(b[i]===0x89&&b[i+1]===0x50&&b[i+2]===0x4E&&b[i+3]===0x47){let j=i+8,ok=false;while(j+8<=b.length){const len=be32(b,j);const t=String.fromCharCode(b[j+4],b[j+5],b[j+6],b[j+7]);j+=12+len;if(t==='IEND'){ok=true;break}if(len>b.length)break}if(ok&&j-i>300){out.push({mime:'image/png',data:b.slice(i,j)});i=j-1}}}return out;}
function readCFB(buf){const c=XLSX.CFB.read(toU8(buf),{type:'array'});const m=new Map();c.FileIndex.forEach((f,i)=>{if(f.type===2&&f.content){const p=c.FullPaths[i].replace(/^[^\/]*\//,'');m.set(p.toLowerCase(),toU8(f.content))}});m.find=n=>{n=n.toLowerCase();if(m.has(n))return m.get(n);for(const[k,v]of m)if(k===n||k.endsWith('/'+n))return v;return null};m.paths=[...m.keys()];return m;}
const isCFB=b=>b[0]===0xD0&&b[1]===0xCF&&b[2]===0x11&&b[3]===0xE0;
const isZip=b=>b[0]===0x50&&b[1]===0x4B&&(b[2]===3||b[2]===5||b[2]===7);
function cssLen(v,def=0){if(v==null||v==='')return def;const m=/^(-?[\d.]+)\s*(cm|mm|in|pt|pc|px|em)?/.exec(String(v).trim());if(!m)return def;const n=parseFloat(m[1]);return n*({cm:37.795,mm:3.7795,in:96,pt:96/72,pc:16,px:1,em:16}[m[2]||'px']);}

/* ---- tabs ---- */
const S={tabs:[],active:null,seq:0};
function newTab({name,ext,icon}){const id='t'+(++S.seq);const t={id,name,ext:ext||extOf(name),icon:icon||iconFor(ext||extOf(name)),exports:[],dirty:false,status:{}};
 t.view=h('section',{class:'view',id:'v-'+id});t.bar=h('div',{class:'ribbon',role:'toolbar'});t.body=h('div',{style:'min-height:0;position:relative'});t.view.append(t.bar,t.body);$('#main').append(t.view);
 t.tabBtn=h('button',{class:'tl',role:'tab','aria-keyshortcuts':'Delete',id:'tab-'+id,'aria-selected':'false','aria-controls':'v-'+id,tabindex:-1,title:name,onclick:()=>activate(t)},h('i',{class:t.icon,'aria-hidden':'true'}),h('span',{text:name}));t.view.setAttribute('role','tabpanel');t.view.setAttribute('aria-labelledby','tab-'+id);t.tabEl=h('div',{class:'tab',role:'none',onauxclick:e=>{if(e.button===1)closeTab(t)}},t.tabBtn,h('button',{class:'x',title:'Close '+name+' (Delete)',tabindex:-1,'aria-hidden':'true',onclick:e=>{e.stopPropagation();closeTab(t)}},h('i',{class:'ri-close-line','aria-hidden':'true'})));
 $('#tabs').append(t.tabEl);S.tabs.push(t);activate(t);return t;}
function activate(t){document.querySelectorAll('.show').forEach(o=>o.__end&&o.__end());S.active=t;$$('.view').forEach(v=>v.classList.toggle('on',v===(t?t.view:$('#home'))));$$('.tab').forEach(e=>e.classList.toggle('on',t&&e===t.tabEl));S.tabs.forEach(x=>{x.tabBtn.setAttribute('aria-selected',String(x===t));x.tabBtn.tabIndex=x===t?0:-1});if(t){t.tabEl.scrollIntoView({block:'nearest',inline:'nearest'});document.title=t.name+' — AnyDocument';t.onActivate&&t.onActivate()}else document.title='AnyDocument';updateStatus();}
async function closeTab(t){if(t.dirty&&!(await confirmBox('“'+t.name+'” has unsaved changes. Close it anyway?','Close')))return;t.onClose&&t.onClose();t.view.remove();t.tabEl.remove();const i=S.tabs.indexOf(t);S.tabs.splice(i,1);activate(S.tabs[i]||S.tabs[i-1]||null);}
function setDirty(t,v=true){if(t.dirty===v)return;t.dirty=v;t.tabEl.classList.toggle('dirty',v);}
function renameTab(t,name){t.name=name;t.tabEl.querySelector('span').textContent=name;t.tabBtn.title=name;t.tabEl.querySelector('.x').title='Close '+name+' (Delete)';if(S.active===t)document.title=name+' — AnyDocument';}
function updateStatus(){const t=S.active;if(!t){$('#st-left').textContent='Ready — open or drop a file to begin';$('#st-right').textContent='';return}const s=t.status||{};$('#st-left').innerHTML=esc((t.kindLabel||t.ext.toUpperCase()))+(s.left?' · '+s.left:'');$('#st-right').innerHTML=s.right||'';}
function setStatus(t,left,right){t.status={left,right};if(S.active===t)updateStatus();}
function iconFor(e){const m={pdf:'ri-file-pdf-2-line',doc:'ri-file-word-2-line',docx:'ri-file-word-2-line',docm:'ri-file-word-2-line',dotx:'ri-file-word-2-line',dot:'ri-file-word-2-line',odt:'ri-file-word-2-line',rtf:'ri-file-word-2-line',xlsx:'ri-file-excel-2-line',xls:'ri-file-excel-2-line',ods:'ri-file-excel-2-line',csv:'ri-file-excel-2-line',tsv:'ri-file-excel-2-line',pptx:'ri-file-ppt-2-line',ppt:'ri-file-ppt-2-line',odp:'ri-file-ppt-2-line',key:'ri-slideshow-line',epub:'ri-book-2-line',mobi:'ri-book-2-line',azw3:'ri-book-2-line',fb2:'ri-book-2-line',md:'ri-markdown-line',json:'ri-braces-line',xml:'ri-code-s-slash-line',html:'ri-html5-line',htm:'ri-html5-line',eml:'ri-mail-line',msg:'ri-mail-line'};return m[e]||'ri-file-text-line';}
document.addEventListener('keydown',e=>{const b=e.target.closest&&e.target.closest('#tabs .tl');if(!b)return;const i=S.tabs.findIndex(x=>x.tabBtn===b);let j=null;if(e.key==='ArrowRight')j=(i+1)%S.tabs.length;else if(e.key==='ArrowLeft')j=(i-1+S.tabs.length)%S.tabs.length;else if(e.key==='Home')j=0;else if(e.key==='End')j=S.tabs.length-1;else if(e.key==='Delete'){e.preventDefault();closeTab(S.tabs[i]).then(()=>S.active&&S.active.tabBtn.focus());return}if(j!=null){e.preventDefault();activate(S.tabs[j]);S.tabs[j].tabBtn.focus()}});
