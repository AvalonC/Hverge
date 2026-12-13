// Validate the actual Brotli payload against all of the original sfnt tables.
const fs=require('node:fs'),assert=require('node:assert/strict'),z=require('node:zlib');
const css=fs.readFileSync('fonts/hverge.css','utf8');
const faces=JSON.parse(fs.readFileSync('fonts/build.json','utf8')).faces;
assert.equal(Object.keys(faces).length,18);
const tags='cmap head hhea hmtx maxp name OS/2 post cvt_ fpgm glyf loca prep CFF_ VORG EBDT EBLC gasp hdmx kern LTSH PCLT VDMX vhea vmtx BASE GDEF GPOS GSUB'.split(' ');
for(const [name,spec] of Object.entries(faces)){
 const stem='Hverge-'+name, web=fs.readFileSync('fonts/'+stem+'.woff2'), sfnt=fs.readFileSync('fonts/'+stem+'.ttf');
 assert(css.includes('font-weight:'+spec.weight+';font-style:'+(spec.italic?'italic':'normal')+';src:url("'+stem+'.woff2")'));
 assert.equal(web.toString('ascii',0,4),'wOF2');assert.equal(web.readUInt32BE(8),web.length);
 assert.equal(web.readUInt32BE(16),sfnt.length);assert.equal(web.readUInt16BE(24),2);
 const count=sfnt.readUInt16BE(4), expected={};assert.equal(count,web.readUInt16BE(12));
 for(let j=0;j<count;j++){
  const k=12+16*j,offset=sfnt.readUInt32BE(k+8);
  expected[sfnt.toString('ascii',k,k+4)]=sfnt.subarray(offset,offset+sfnt.readUInt32BE(k+12))
 }
 let i=48;const blocks=[];
 for(let j=0;j<count;j++){
  const flag=web[i++],tag=tags[flag&63];let size=0,b;
  assert.equal(flag>>6,['glyf','loca'].includes(tag)?3:0);
  do{b=web[i++];size=size*128+(b&127)}while(b&128);
  assert.equal(size,expected[tag].length);blocks.push(expected[tag])
 }
 assert.deepEqual(z.brotliDecompressSync(web.subarray(i,i+web.readUInt32BE(20))),Buffer.concat(blocks));
}
console.log('PASS 18 CSS styles and lossless WOFF2 tables');
