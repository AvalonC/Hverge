<!DOCTYPE html>
<html lang="zh-Hans">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hverge · 赫瓦格</title>
<style>
@@CSS@@
*{box-sizing:border-box}body{margin:0;background:#eff6f8;color:#081628;font:15px/1.5 system-ui,sans-serif}
main,header{margin:auto;width:min(1200px,91vw)}header,.toolbar,footer,.caption{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
header{padding:24px 0}header strong{font-size:30px;letter-spacing:-1px}small,.caption,footer{font:13px/1.5 system-ui,sans-serif;letter-spacing:.05em}
.toolbar{border-block:1px solid #a0aca7;padding:14px 0}button,select{border:1px solid #a0aca7;border-radius:3px;background:transparent;font:inherit;color:inherit;padding:6px 12px;cursor:pointer}
button:hover,button[aria-pressed=true]{background:#081628;color:#eff6f8}input{accent-color:#127292}label{display:flex;gap:7px;align-items:center}
textarea{width:100%;resize:vertical;display:block;font:19px/1.5 system-ui,sans-serif;color:inherit;background:transparent;border:0;padding:18px 4px}
section{padding:24px 3%;background:#081628;color:#77e9ff}section.light{background:white;color:#081628}.caption{opacity:.85}
.hv{font-family:Hverge,system-ui,sans-serif;line-height:1.38;font-synthesis:none;font-kerning:normal;overflow-wrap:anywhere;white-space:pre-wrap}
#result{padding:18px 0 30px;min-height:1.7em}nav{display:flex;gap:7px;flex-wrap:wrap;margin:18px 0 30px}
.row{border-top:1px solid #b8c2bd;display:grid;grid-template-columns:15% 42.5% 42.5%;align-items:center;padding:14px 0;cursor:pointer}
.row:hover{background:#d2eef7}.row .hv{font-size:clamp(24px,4.7vw,62px);white-space:nowrap;overflow:hidden}.row .hv:last-child{font-style:italic}
.row span{display:block;font-weight:400;font-size:13px;color:#3c5d71}.row b{font-size:18px}footer{border-top:1px solid;padding:20px 0 42px}
@media(max-width:650px){.row{grid-template-columns:31% 69%}.row .hv{grid-column:2;font-size:7.2vw}.row b{grid-row:1/3}header small{font-size:11px}input[type=range]{width:100px}}
header a,footer a{color:inherit;text-underline-offset:4px}
.cover{max-width:100%;width:100%;display:block;height:auto}
.frame{max-width:1440px;margin:auto;background:#060e1c}
.intro{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;margin:32px 0 16px}
h1{font-size:clamp(22px,2.8vw,34px);line-height:1.3;margin:0;letter-spacing:-.025em}
blockquote{margin:0;line-height:1.7} .voices{display:none}
#samples button[aria-pressed=true]{background:#102d46;color:white}
@media(max-width:720px){.voices{display:flex;justify-content:space-between;gap:14px;margin:20px 0;font-size:clamp(12px,3.4vw,16px)}
.voices blockquote:first-child{flex-shrink:0}.voices blockquote:last-child{font-family:Georgia,serif;color:#32566e}
.row small{grid-column:2}.row small:last-child{display:none}.row small:nth-child(2)::after{content:'  +  ITALIC'}.row small:nth-child(2){font-size:11px}
header{padding:16px 0}header strong{font-size:23px}.intro{margin:20px 0 12px}.toolbar{justify-content:flex-start;gap:12px}}
</style>
<header><strong>Hverge</strong><small><a href="#try">试排</a>　 ·　 <a href="#styles">18 款字样</a>　 ·　 <a href="@@ZIP@@" download>下载字体 ↓</a></small></header>
<div class="frame"><img class="cover" width="1440" height="884" alt="Hverge 赫瓦格，元星地平线上方的英文献词" src="@@COVER@@"></div>
<main>
<div class="voices"><blockquote>汝若将降世<br>切戒罪行恶果<br>唯使光明降临</blockquote>
<blockquote lang="en">Should you come into this world,<br>beware the bitter fruit of sin.<br>Bring only light.</blockquote></div>
<div class="intro" id="try"><h1>在元星的终端上，敲一行字。</h1><small>HVERGE　 /　 V2.000</small></div>
<div class="toolbar">
<label>字重 <select id="weight"></select></label>
<label><input id="ital" type="checkbox" checked>斜体</label>
<label>字号 <input type="range" min="16" max="200" value="100" id="size"><output id="px"></output></label>
<label><input type="checkbox" id="kern" checked>字偶距</label>
<label><input type="checkbox" id="caps">大写标点</label>
<button id="mode">浅色背景</button></div>
<textarea id="input" rows="2" aria-label="试排文字" spellcheck="false">GA-17</textarea>
<section id="stage"><div class="caption"><span id="style"></span><span id="angle"></span></div><div id="result" class="hv" dir="auto"></div></section>
<nav id="samples"></nav>
<div class="row" id="styles"><b>字重</b><small>正体　 /　 UPRIGHT</small><small>斜体　 /　 ITALIC</small></div>
<div id="rows"></div>
<footer><span>点击字样切换字重与正斜体。中文等未收录的字符由设备字体显示。</span><span>《纳米核心》非官方同人字体　 ·　 <a href="https://github.com/AvalonC/Hverge">GitHub ↗</a></span></footer>
</main>
<script>
const $=id=>document.getElementById(id), weights=@@WEIGHTS@@;
const upright=$('result'), input=$('input'), weight=$('weight'), ital=$('ital');
function draw(){
 const n=weight.value,it=ital.checked,size=$('size').value+'px';
 $('px').textContent=size;
 $('style').textContent=n+'　'+(it&&n==='400'?'Italic':weights[n]+(it?' Italic':''));
 $('angle').textContent=it?'12°  /  ITALIC':'0°  /  UPRIGHT';
 upright.textContent=input.value.normalize('NFC');
 for(const b of $('samples').children)b.setAttribute('aria-pressed',String(input.value===b.dataset.value));
 Object.assign(upright.style,{fontSize:size,fontWeight:n,fontStyle:it?'italic':'normal',fontKerning:$('kern').checked?'normal':'none',fontFeatureSettings:'"case" '+Number($('caps').checked)});
}
for(const [n,name] of Object.entries(weights)){
 weight.add(new Option(n+'  '+name,n));
 const row=document.createElement('div');row.className='row';
 const label=document.createElement('b');label.textContent=n;
 const desc=document.createElement('span');desc.textContent=name;label.append(desc);row.append(label);
 for(const italic of [false,true]){
  const el=document.createElement('div');el.className='hv';el.style.fontWeight=n;el.tabIndex=0;el.setAttribute('role','button');
  el.setAttribute('aria-label',name+(italic?' Italic':''));el.textContent='GA-17  O0o';
  el.onclick=()=>{weight.value=n;ital.checked=italic;draw();$('stage').scrollIntoView({block:'center'})};
  el.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();el.click()}};row.append(el);
 }
 $('rows').append(row);
}
for(const [label,sample] of Object.entries({'给瑞':'Should you come into this world,\nbeware the bitter fruit of sin.\nBring only light.','赫瓦格':'Hverge','尖兵':'GA-17   N.S.P.\nBaldur   Fenrir','商都小票':'Coffee    ￥17.00','字形':'O0o   sz   AEH','内核':'AEHKX 0378\naehkx sz','大写':'ABCDEFGHIJKLMNOPQRSTUVWXYZ','小写':'abcdefghijklmnopqrstuvwxyz','金额':'￥1,280.00  ¥98.50\n￥１２３　$0.99','标点':'“Hverge!”  08–12\nWait… what?','拉丁扩展':'Café Ångström ǚ Việt Nam'})){
 const button=document.createElement('button');button.textContent=label;button.dataset.value=sample;button.onclick=()=>{
  input.value=sample;
  const longest=Math.max(...sample.split('\n').map(x=>x.length));
  $('size').value=Math.min(146,Math.floor(upright.clientWidth/(longest*.71)));
  draw()
 };$('samples').append(button)
}
for(const id of ['input','weight','ital','kern','caps','size'])$(id).oninput=draw;
$('mode').onclick=()=>{$('mode').textContent=$('stage').classList.toggle('light')?'深色背景':'浅色背景'};
weight.value='600';$('size').value=Math.min(146,Math.round(window.innerWidth*.125));draw()
</script>
</html>
