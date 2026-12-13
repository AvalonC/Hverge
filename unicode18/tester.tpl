<!doctype html>
<html lang="zh-Hans"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hverge · 字符试排</title>
@@FACES@@
<style>
*{box-sizing:border-box}body{margin:0 auto;max-width:1320px;padding:0 5vw 60px;background:#f2f3f1;color:#141d28;font:15px/1.6 "Segoe UI","Microsoft YaHei",sans-serif}
header,section,.row,nav{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}header{padding:24px 0 19px;border-bottom:1px solid #a4adb6}
b{font-weight:650}header b{font:600 21px/1.1 system-ui;letter-spacing:-1px}header span,small,label,summary{color:#556170;font-size:13px}
i{display:inline-block;width:19px;height:21px;background:#165ceb;vertical-align:middle;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);margin-right:9px}
nav{justify-content:flex-start;margin:22px 0 14px;gap:7px}button,select{border:1px solid #c3cad2;background:transparent;color:inherit;font:inherit;font-size:13px;padding:7px 13px;cursor:pointer;border-radius:5px}
button:hover,button[aria-pressed=true]{color:white;background:#174fd8;border-color:#174fd8}button:focus-visible,textarea:focus-visible{outline:2px solid #185bea}
article{background:#fff;border:1px solid #d8dce1;border-radius:10px;overflow:hidden}
#stage{min-height:216px;padding:30px 35px;background:#111e30;display:flex;align-items:center;color:#f8fafb}
#stage.light{color:#111e30;background:#fff}
#result{width:100%;line-height:1.58;white-space:pre-wrap;overflow-wrap:anywhere;unicode-bidi:plaintext}
section{border-top:1px solid #d8dce1;padding:14px 22px}section label{display:flex;align-items:center;gap:9px}input{accent-color:#174fd8}
textarea{width:100%;resize:vertical;background:transparent;padding:15px 22px;border:0;border-top:1px solid #d8dce1;color:inherit;font:17px/1.6 system-ui;display:block}
h2{font-size:17px;margin:0}aside{margin-top:26px}small{display:block;margin:8px 0}#cells{display:grid;grid-template-columns:repeat(auto-fill,minmax(97px,1fr));gap:6px;margin:15px 0}
.cell{padding:11px 3px 9px;text-align:center;background:#fff;border-top:3px solid #1c5ee3;border-radius:3px;overflow:hidden}
.cell span{display:block;font-size:25px;line-height:1.6;min-height:40px;overflow-wrap:anywhere}.cell code{font:12px Consolas,monospace;display:block;margin-top:4px}
.cell em{display:block;font:12px/1.6 system-ui;color:#526070}.extra{border-color:#008675}.ask{border-color:#cf731e}.format{border-color:#a6afbd}
#status{color:#1456bc;font-size:13px}summary{cursor:pointer}details{padding:13px 0;border-top:1px solid #c6cdd3}pre{white-space:pre-wrap}
@media(max-width:650px){body{padding:0 4vw 28px}#stage{padding:16px}section{padding:12px}header span{font-size:11px}header b{font-size:17px}nav{gap:5px}button{padding:6px 10px}}
</style>
<body><header><b><i></i>Hverge</b><span>字符试排　/　2.000　 ·　 Unicode 18.0</span></header>
<nav id="samples" aria-label="示例"></nav>
<article>
<div id="stage"><div id="result" dir="auto" class="hverge"></div></div>
<section>
<label>字重 <select id="weight"><option value="100">100 Thin</option><option value="200">200 ExtraLight</option><option value="300">300 Light</option><option value="400" selected>400 Regular</option><option value="500">500 Medium</option><option value="600">600 SemiBold</option><option value="700">700 Bold</option><option value="800">800 ExtraBold</option><option value="900">900 Black</option></select></label>
<label><input type="checkbox" id="italic">斜体</label>
<label>字号 <input id="size" aria-label="字号" type="range" min="16" max="124" value="55"><output id="px"></output></label>
<label><input type="checkbox" id="nfc" checked>预览用 NFC</label>
<label><input type="checkbox" id="kern" checked>字偶距</label>
<label><input type="checkbox" id="caps">大写标点</label>
<select aria-label="语言" id="lang"><option value="zh-Hans">简中</option><option value="zh-Hant">繁中</option><option value="ja">日本語</option><option value="ko">한국어</option><option value="en">English</option><option value="ar">العربية</option></select>
<button id="light">浅色背景</button></section>
<textarea dir="auto" id="input" rows="2" aria-label="试排文字" spellcheck="false" placeholder="输入或粘贴文字"></textarea>
</article>
<aside><div class="row"><h2>原文码位</h2><span id="status" aria-live="polite"></span></div>
<small id="hint">字重与斜体仅应用于 Hverge 原生字形。蓝色为主字体，绿色为配套字体，橙色需检查本机字体，灰色由排版引擎处理。点击字符可查看字体文件。</small>
<div id="cells"></div></aside>
<details><summary>覆盖范围　 ·　 主字体 @@CORE@@　 /　含配套 @@COUNT@@　 /　核对 @@TOTAL@@</summary>
<p>统计按字体 cmap 去重。Unicode 18.0 的 172,808 个已编码字符中，439 个格式、换行或默认可忽略字符单列。私用区需匹配原始字体。预览保持整段排版，支持双向文本。NFC 只改变预览，不改动输入框与下方原文码位。</p>
<p>字形映射不能保证连写、变体选择符、国旗或家庭表情按预期组合。实际字体由设备和浏览器选择。仅列出前 256 个原文码位，完整文字仍参与预览。</p></details>
<details><summary>补充生僻汉字与古埃及文字</summary>
<p>可从 GitHub 另载两款字体，本页会核对文件摘要，再按字体映射更新下方码位提示。下载不会发送输入的文字，关闭页面后失效。也可在下方选择已有字体。</p>
<button id="sip">加载汉字扩展 B–F、I（约 34 MB）</button>
<button id="egy">加载埃及象形文字扩展 A</button><small id="dl" role="status"></small></details>
<details><summary>临时添加本地字体</summary><p>可补充生僻字或私用区字形，字体仅在本页生效。添加后预览会更新，统计仍按随包字体计算。</p>
<input id="add" type="file" multiple accept=".ttf,.otf,.woff,.woff2"><small id="files"></small></details>
<script>
const db=@@INFO@@;
const $=id=>document.getElementById(id),src=$('input'),out=$('result'),samples=[
['字族','Hverge  AEHX  08\nMotion  Sz  ￥1,280.00'],
['人民币','￥1,280.00　￥98.50\n￥１２３　¥123'],
['中英混排','Hverge 01\n轨道 · 元星  𠮷  𲎰'],
['拉丁扩展','Café · Ångström · Việt Nam\nİstanbul  Café  Cafe\u0301  ǚ'],
['简繁日韩','简体中文　繁體中文\n東京の夜　서울의 밤'],
['复杂文字','العَرَبِيَّة　עברית\nनमस्ते दुनिया　தமிழ்　สวัสดี'],
['数学与符号','ＡＢＣ １２３　🄰🄱🄲　⠝⠁⠝⠕\n∫₀¹ x² dx = ⅓　π ≈ 3.14159'],
['表情序列','👩🏽‍💻　👨‍👩‍👧‍👦　🇲🇾　❤️　1️⃣　🏳️‍🌈'],
['历史文字','𓂀　𒀀　𗀀　𘠀　𖿠　𐀀　𐎀'],
['边界检查','𠀀  𠮷  𰀀  𲎰  \u{3D000}  \uE000  \u{10FFFF}']];
function contains(ranges,n){let lo=0,hi=ranges.length;while(lo<hi){let mid=(lo+hi)>>1,[a,b]=ranges[mid];if(n<a)hi=mid;else if(n>b)lo=mid+1;else return true}return false}
const cp=n=>'U+'+n.toString(16).toUpperCase().padStart(4,'0'),entries=Object.entries(db.index);
function route(n){
 if(n>=0xd800&&n<=0xdfff)return ['ask','无效代理项','此值不是 Unicode 标量'];
 if(contains(db.control,n))return ['format','格式控制','由排版引擎处理'];
 if(extra.has(n))return ['extra','已补充',extra.get(n)];
 if(!contains(db.scope,n))return ['ask',(n>=0xe000&&n<=0xf8ff)||(n>=0xf0000&&(n&65535)<65534)?'私用区':'未分配 / 保留','需另行确认'];
 let j=entries.findIndex(([f,r])=>contains(r,n));
 return j<0?['ask','查本机','配套字体未映射该字符']:j?['extra','配套',entries[j][0]]:['','主字体',entries[0][0]]
}
let segmenter=typeof Intl.Segmenter==='function'?new Intl.Segmenter(undefined,{granularity:'grapheme'}):null;
function draw(){
 const raw=src.value,s=$('nfc').checked?raw.normalize('NFC'):raw;
 const w=$('weight').value, it=$('italic').checked;
 out.style.fontWeight=w;out.style.fontStyle=it?'italic':'normal';
 const familyStyle=$('weight').selectedOptions?.[0]?.textContent.split(' ')[1]||'Regular';
 entries[0][0]='Hverge-'+(it?(w==='400'?'':familyStyle)+'Italic':familyStyle)+'.woff2';
 out.textContent=s;out.lang=$('lang').value;out.style.fontSize=$('px').textContent=$('size').value+'px';
 out.style.fontKerning=$('kern').checked?'normal':'none';out.style.fontFeatureSettings='"case" '+Number($('caps').checked);
 const chars=Array.from(raw),frag=document.createDocumentFragment();
 $('status').textContent=(segmenter&&raw.length<20000?Array.from(segmenter.segment(raw)).length+' 个字素　 /　':'')+chars.length+' 个码位'+(chars.length>256?'　只列前 256 个':'')+(raw!==s?'　预览已规范化':'');
 for(const c of chars.slice(0,256)){
 const n=c.codePointAt(0),[kind,label,file]=route(n),cell=document.createElement('button');cell.className='cell '+kind;cell.title=file;
 const g=document.createElement('span');g.className='hverge';g.style.fontWeight=w;g.style.fontStyle=out.style.fontStyle;g.dir='auto';g.lang=out.lang;g.textContent=kind==='format'?'·':/^\s$/u.test(c)?'␣':/^\p{M}$/u.test(c)?'◌'+c:c;
 const k=document.createElement('code'),l=document.createElement('em');k.textContent=cp(n);l.textContent=label;
 cell.append(g,k,l);cell.onclick=()=>{$('hint').textContent=cp(n)+'　'+label+'　'+file};frag.append(cell)}
 $('cells').replaceChildren(frag);
 for(const b of $('samples').children)b.setAttribute('aria-pressed',String(samples[+b.dataset.id][1]===raw))
}
samples.forEach(([name,s],i)=>{let b=document.createElement('button');b.textContent=name;b.dataset.id=i;b.onclick=()=>{src.value=s;draw()};$('samples').append(b)});
for(const key of ['input','size','nfc','lang','caps','kern','weight','italic'])$(key).oninput=draw;
$('light').onclick=()=>{$('light').textContent=$('stage').classList.toggle('light')?'深色背景':'浅色背景'};
let nf=0;const extra=new Map();
function ranges12(bytes){
 const dv=new DataView(bytes),u16=i=>dv.getUint16(i),u32=i=>dv.getUint32(i);
 for(let k=0;k<u16(4);k++){
   if(u32(12+16*k)!==0x636d6170)continue;
   const pos=u32(20+16*k);
   for(let j=0;j<u16(pos+2);j++){
     const a=pos+u32(pos+8+j*8),fmt=u16(a);
     if(fmt===12){let codes=[];
     for(let i=0;i<u32(a+12);i++){let b=a+16+i*12,start=u32(b),end=u32(b+4);
      if(end>0x10ffff||end<start||codes.length+end-start>1114112)throw Error('cmap');
      for(let n=start+(u32(b+8)?0:1);n<=end;n++)codes.push(n)}
     return codes}
   }
 }
 throw Error('Format 12 not found')
}
async function supplement(id,name,path,hash){
 const b=$(id);b.disabled=true;$('dl').textContent='正在加载 '+name;
 try{
 const res=await fetch('https://raw.githubusercontent.com/'+path,{credentials:'omit',referrerPolicy:'no-referrer'});
 if(!res.ok)throw Error('HTTP '+res.status);
 const buf=await res.arrayBuffer(),digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',buf)),x=>x.toString(16).padStart(2,'0')).join('');
 if(digest!==hash)throw Error('SHA-256 mismatch');
 const codes=ranges12(buf),alias='More'+id,face=new FontFace(alias,buf);await face.load();document.fonts.add(face);
 let count=0;for(const n of codes){if(route(n)[0]==='ask'&&contains(db.scope,n)){extra.set(n,name);count++}}
 const base=getComputedStyle(out).fontFamily;
 const style=document.createElement('style');style.textContent='#result.hverge,#cells .hverge{font-family:"Hverge","'+alias+'",'+base+'}';document.head.append(style);
 $('dl').textContent=name+' 已验证，新增 '+count+' 个映射。';b.textContent=name+' 已载入';draw();
 }catch(e){b.disabled=false;$('dl').textContent=name+' 未加载，原字体仍可用。'+e.message}
}
$('sip').onclick=()=>supplement('sip','Jigmo2.ttf','leonsilicon/fontpkg-jigmo/main/Jigmo2.ttf','5da3582efe77e22073b86b3b86b556d7111148a76b957cfb53318a91da2efff0');
$('egy').onclick=()=>supplement('egy','UniHieroglyphica.ttf','thesaurus-linguae-aegyptiae/unihieroglyphica/9375eba4e2b626658e57e3a526118b8225c0581e/font_files/UniHieroglyphica.ttf','ad60bb2f469697837b556388d47b500a21d866370a49a8be770b206108aaf664');
$('add').onchange=async()=>{for(const f of $('add').files){try{
let alias='LocalHv'+(++nf),face=new FontFace(alias,await f.arrayBuffer());await face.load();document.fonts.add(face);
out.style.fontFamily='"Hverge","'+alias+'",'+getComputedStyle(out).fontFamily;
$('files').textContent+=f.name+' 已载入　'}catch{$('files').textContent+=f.name+' 无法载入　'}}};
src.value=samples[0][1];draw()
</script></body></html>
