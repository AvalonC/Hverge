<!doctype html><html lang="zh-Hans"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@FAMILY@@ · 英文光学校样</title>
<style>
@font-face{font-family:gridface;src:url(data:font/woff2;base64,@@OLD@@) format('woff2')}
@font-face{font-family:nc;src:url(data:font/woff;base64,@@NEW@@) format('woff')}
*{box-sizing:border-box}body{margin:0;background:#f8f8f5;color:#14171c;font:16px/1.65 "Segoe UI","Microsoft YaHei",sans-serif}
header,main,footer,.stage{width:91%;max-width:1340px;margin:auto}header,.row,.controls,.status,footer{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
header{padding:19px 0}header b{font:bold 30px Arial;letter-spacing:-1px}small,code,output{font:14px/1.5 Consolas,monospace}code,output,a{color:#1949d5}
#field{background:#121519;color:#f8f8f5}#field.pale{background:white;color:#121519}.stage{padding:22px 0 28px}
.status{color:#91b5ff}.pale .status{color:#1741c0}.status code{color:inherit}.line{font:100px/1.27 nc;overflow-wrap:anywhere;white-space:pre-wrap;padding:22px 0;font-synthesis:none}
#old{font-family:gridface}#previous{border-bottom:1px solid #717986;margin-bottom:22px}
.controls{margin:18px 0}input,button{font:inherit;color:inherit;border:1px solid #b9c1ca;border-radius:4px;padding:7px 12px;background:transparent;accent-color:#174add}
button{font-size:14px;cursor:pointer}button:hover,button[aria-pressed=true]{background:#164ae3;color:white;border-color:#164ae3}input[type=text]{min-width:200px;flex:1;font-size:20px;background:white}
input[type=range]{padding:0;vertical-align:middle;width:100px}label{font-size:14px;white-space:nowrap}output{display:inline-block;min-width:52px}.samples{display:flex;flex-wrap:wrap;gap:6px}
.samples button{font:14px/1.35 Consolas,monospace}p{color:#53606d;margin:10px 0 18px;font-size:15px}
section{margin:40px 0}h2{margin:0 0 14px;border-bottom:2px solid;padding-bottom:10px;font-size:26px}h2 code{margin-right:17px}
#runs{overflow:auto;display:flex;gap:2px;padding:8px 0}#runs div{flex:none;min-width:69px;text-align:center;background:#ecf0f5;padding:6px 8px;font:20px/1.7 Consolas,monospace}#runs small{display:block;color:#1244ce}
#inspect{position:sticky;top:0;z-index:2;display:flex;gap:24px;background:#e8eefc;align-items:center;padding:10px 24px;border-bottom:1px solid #b9c9ef}
#inspect svg{width:144px;flex:none}#inspect b{font-size:20px}#inspect p{margin:5px 0}#add{margin-left:auto}
.matrix{display:grid;grid-template-columns:repeat(13,1fr);gap:2px}.matrix button{border:0;padding:8px 0}.matrix span{display:block;font:clamp(37px,5.2vw,76px)/1.1 nc}.matrix small{color:#1648d2;font-size:16px}.matrix button:hover small,.matrix button[aria-pressed=true] small{color:white}
h3{font-size:16px;border-top:1px solid #b8c2ca;padding:12px 0 0;margin-bottom:6px}.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.cols strong{font:bold 30px Arial}.cols span{display:block;color:#41505e}footer{border-top:2px solid;padding:22px 0}.danger{color:#a3381a}#txtnote{overflow-wrap:anywhere}
@media(max-width:850px){.matrix{grid-template-columns:repeat(7,1fr)}.matrix span{font-size:9.2vw}.controls input[type=text]{flex-basis:100%}.cols{grid-template-columns:1fr;gap:9px}#inspect{padding:8px;gap:8px}#inspect svg{width:82px}#inspect p{font-size:12px}#add{font-size:13px;flex:none;padding:6px}header b{font-size:25px}.controls{justify-content:flex-start}}
</style>
<header id="start"><b>@@FAMILY@@</b><small>REGULAR　/　1.100　　<a href="#detail">字形检查</a></small></header>
<div id="field"><div class="stage">
<div id="previous"><div class="status"><small>01　/　统一字格稿</small><code id="oldw"></code></div><div class="line" lang="en" id="old">Don’t stop!</div></div>
<div class="status"><small>02　/　光学校正版</small><code id="neww"></code></div><div class="line" lang="en" id="current">Don’t stop!</div></div></div>
<main>
<div class="controls"><input id="sample" type="text" maxlength="120" lang="en" spellcheck="false" value="Don’t stop!" aria-label="英文试排文字">
<label>字号 <input type="range" id="size" min="16" max="200" value="104"> <output id="px"></output></label>
<label>字距 <input type="range" id="tracking" min="-20" max="120" step="5" value="0"> <output id="unit"></output></label><button id="fit">适应行宽</button></div>
<div class="samples"><button id="kern" aria-pressed="true">字偶间距 kern</button><button id="case" aria-pressed="false">大写标点 case</button><button id="compare" aria-pressed="true">前后对照</button><button id="invert" aria-pressed="false">浅色底</button><button id="blur" aria-pressed="false">模糊观察</button><button id="reset">重置</button></div>
<p id="txtnote" role="status"></p>
<div class="samples">@@OPTIONS@@</div>
<section><h2><code>01</code>逐字间距</h2>
<div id="runs"></div><p>每一格下方的数字表示该字符与下一个字符之间的字距调整量，负值为收紧。选择全大写或年份样句会自动开启大写标点，手动输入时可以自行开关。该功能只抬高五种横线，不改变输入的大小写。</p>
<p id="density"></p></section>
<section id="detail"><h2><code>02</code>字形与墨量</h2>
<p>选择下方字符查看轮廓。蓝色十字为参考中心，橙色圆点为墨迹面积中心。左右及上下偏移以向右、向上为正。墨迹面积中心仅用于辅助判断。</p>
<div id="inspect">
<svg viewBox="-25 -25 750 760" aria-label="字形轮廓与墨迹中心"><path id="guide" fill="none" stroke="#82a0ec" stroke-width="7"/><path id="shape" fill="#14171c" fill-rule="evenodd"/><path id="aim" stroke="#2963ee" stroke-width="11"/><circle id="mass" r="19" fill="#fe6437"/></svg>
<div><b id="selected"></b><p id="coordinates"></p><p id="ink"></p></div><button id="add">插入试排 ↑</button></div>
@@GRID@@</section>
<section><h2><code>03</code>构建检查</h2><div class="cols"><div><strong>73 / 73</strong><span>符号通过六边形边界校验</span></div><div><strong>@@COUNT@@</strong><span>非零字偶调整</span></div><div><strong>@@GAP@@ U</strong><span>18,225 组可见字符中最小水平外接框间隔</span></div></div>
<p>字体每 em 为 1000 U。大写和数字字宽 700，小写字宽 684，符号字宽 700。字距调整改变相邻字形的位置。等宽数字之间的距离保持不变。此页用两套内嵌字体排印，第一行取自上次统一字格样张。检查数据取自字体轮廓及定位表，实际显示受浏览器和系统影响。</p></section>
</main><footer><small>HVERGE　/　ENGLISH DISPLAY</small><a href="#start">返回试排</a></footer>
<script>
const glyphs=@@GLYPHS@@, pairs=@@PAIRS@@, lift=@@CASE@@, phrases=@@EXAMPLES@@;
const el=id=>document.getElementById(id),input=el('sample'),size=el('size'),track=el('tracking'),cells=document.querySelectorAll('[data-code]');
const flags={kern:true,case:false,compare:true,invert:false,blur:false};
let mark='0';
function inspect(c){
 mark=c;const [w,d,g,m,old]=glyphs[c],dy=flags.case?(lift[c]||0):0,cy=c>='a'&&c<='z'?442:355,x=w/2;
 el('guide').setAttribute('d',g);el('shape').setAttribute('d',d);el('shape').setAttribute('transform','translate(0 '+(-dy)+')');
 el('aim').setAttribute('d','M'+(x-40)+' '+cy+'h80 M'+x+' '+(cy-40)+'v80');
 el('mass').setAttribute('cx',x+m.dx);el('mass').setAttribute('cy',cy-m.dy-dy);
 el('selected').textContent=c+'　U+'+c.codePointAt(0).toString(16).toUpperCase().padStart(4,'0');
 el('coordinates').textContent='字宽 '+w+' U　水平偏移 '+m.dx+' U　垂直偏移 '+(m.dy+dy).toFixed(1)+' U';
 el('ink').textContent='相对大写 O 的墨量　'+(100*old.ink/glyphs.O[3].ink).toFixed(1)+'% → '+(100*m.ink_vs_O).toFixed(1)+'%';
 for(const b of cells)b.setAttribute('aria-pressed',Number(b.dataset.code)===c.codePointAt(0));
}
function draw(fit=false){
 const s=input.value,bad=[...new Set([...s].filter(c=>!Object.hasOwn(glyphs,c)))],valid=bad.length?'':s;
 let prev=0,now=0,oldInk=0,newInk=0;
 el('runs').replaceChildren();
 for(let i=0;i<valid.length;i++){
  const c=valid[i],k=flags.kern?(pairs[valid.slice(i,i+2)]||0):0;
  prev+=glyphs[c][0]+Number(track.value);now+=glyphs[c][0]+Number(track.value)+k;
  oldInk+=glyphs[c][4].ink||0;newInk+=glyphs[c][3].ink||0;
  const box=document.createElement('div'),value=document.createElement('small');value.textContent=k+' U';box.append(c.trim()?c:'␣',value);el('runs').append(box)
 }
 if(fit)size.value=Math.max(16,Math.min(200,Math.floor(960*el('field').firstElementChild.clientWidth/Math.max(1000,flags.compare?prev:now))));
 el('oldw').textContent=prev+' U';el('neww').textContent=now+' U';
 for(const id of ['old','current']){let b=el(id);b.textContent=valid;b.style.fontSize=size.value+'px';b.style.letterSpacing=Number(track.value)/1000+'em';b.style.filter=flags.blur?'blur('+Number(size.value)*.025+'px)':'none'}
 el('current').style.fontKerning=flags.kern?'normal':'none';
 el('current').style.fontFeatureSettings='"kern" '+Number(flags.kern)+', "case" '+Number(flags.case);
 el('field').classList.toggle('pale',flags.invert);el('previous').hidden=!flags.compare;
 for(const k in flags)el(k).setAttribute('aria-pressed',flags[k]);
 el('px').textContent=size.value+' px';el('unit').textContent=track.value+' U';
 el('txtnote').textContent=bad.length?'未收录字符，请替换 '+bad.join(' '):'可输入英文短句，或点击以下样句。上方数字为理论行宽，单位为 U。';
 el('txtnote').className=bad.length?'danger':'';
 el('density').textContent=now?'行内墨迹占比　'+(100*oldInk/(710*prev)).toFixed(2)+'% → '+(100*newInk/(710*now)).toFixed(2)+'%　　以行宽乘以 710 U 为参考面积。':'';
 inspect(mark)
}
for(const id in flags)el(id).onclick=()=>{flags[id]=!flags[id];draw()};
for(const button of document.querySelectorAll('[data-i]'))button.onclick=()=>{input.value=phrases[Number(button.dataset.i)];flags.case=[10,11,13].includes(+button.dataset.i);draw(true)};
for(const b of cells)b.onclick=()=>inspect(String.fromCodePoint(+b.dataset.code));
for(const c of [input,size,track])c.oninput=()=>draw();
el('fit').onclick=()=>draw(true);el('reset').onclick=()=>{Object.assign(flags,{kern:true,case:false,compare:true,invert:false,blur:false});input.value='Don’t stop!';track.value=0;draw(true)};
el('add').onclick=()=>{if(input.value.length<120||input.selectionStart!==input.selectionEnd)input.setRangeText(mark,input.selectionStart,input.selectionEnd,'end');input.focus();window.scrollTo(0,0);draw(true)};
draw(true);
</script></html>
