const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2]||'fonts/Hverge-Tester.html','utf8');
class Element{
 constructor(){this.style={};this.dataset={};this.children=[];this.classList={toggle(){return true}}}
 append(...children){this.children.push(...children)}
 replaceChildren(frag){this.children=frag.children}
 setAttribute(name,value){this[name]=value}
}
const elements={},document={getElementById:id=>elements[id]??=new Element(),createElement:()=>new Element(),createDocumentFragment:()=>new Element()};
document.getElementById('nfc').checked=true;document.getElementById('size').value='48';
const script=html.split('<script>')[1].split('</script>')[0];
eval(script+String.raw`
$('weight').value='700';$('italic').checked=true;draw();assert.equal(out.style.fontWeight,'700');assert.equal(out.style.fontStyle,'italic');
for (let b of $('samples').children){b.onclick();assert.equal(out.textContent,src.value.normalize('NFC'));assert.equal($('cells').children.length,Array.from(src.value).length)}
src.value='e\u0301🇲🇾👨‍👩‍👧‍👦𠮷𲎰\n\x00\u{10FFFF}';draw();assert(out.textContent.startsWith('é'));$('nfc').checked=false;draw();assert.equal(out.textContent,src.value)
assert.equal(route(0x323b0)[1],'配套');assert.equal(route(0x200d)[0],'format');assert.equal(route(0x1f130)[1],'主字体');
assert.equal(route(0xd800)[1],'无效代理项');assert.equal(route(0xe000)[1],'私用区')
let scalars=0,supported=0;for(let n=0;n<=0x10ffff;n++){if(n>=0xd800&&n<=0xdfff)continue;scalars++;let kind=route(n)[0];if(kind===''||kind==='extra')supported++}
assert.equal(scalars,1112064);assert.equal(supported,JSON.parse(fs.readFileSync('fonts/build.json','utf8')).stats.package)
const local=fs.readFileSync('fonts/Hverge-Regular.ttf');assert.equal(ranges12(local.buffer.slice(local.byteOffset,local.byteOffset+local.byteLength)).length,1188)
console.log('PASS',samples.length,'samples',scalars,'scalars',supported,'mapped');
`);
