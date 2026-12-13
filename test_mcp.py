"""Exercise the real stdio process in an isolated copy. No UI actions."""
import sys, subprocess, shutil, json, tempfile, base64, xml.etree.ElementTree as ET
from pathlib import Path
from qa import check
root=Path(__file__).resolve().parent
def smoke(folder):
    for file in ['design.py','font.py','qa.py','server.py','family.py']:
        shutil.copy2(root/file,folder/file)
    shutil.copytree(root/'fonts',folder/'fonts')
    shutil.copytree(root/'optics',folder/'optics',ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copytree(root/'unicode18',folder/'unicode18')
    with subprocess.Popen([sys.executable,str(folder/'server.py')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,cwd=folder) as proc:
        counter=0
        def send(method,params=None,notify=False):
            nonlocal counter
            counter+=1
            msg=dict(jsonrpc='2.0',method=method,params=params or {})
            if not notify: msg['id']=counter
            proc.stdin.write(json.dumps(msg).encode()+b'\n'); proc.stdin.flush()
            if not notify:
                reply=json.loads(proc.stdout.readline())
                assert reply['id']==counter,reply
                return reply['result']
        def call(name,error=False,**kw):
            msg=send('tools/call',dict(name=name,arguments=kw))
            assert msg['isError']==error,msg
            item=msg['content'][0]
            return item['text'] if error else json.loads(item['text']) if item['type']=='text' else base64.b64decode(item['data'])
        init=send('initialize',dict(protocolVersion='2025-11-25',clientInfo=dict(name='smoke',version='1'),capabilities={}))
        assert init['protocolVersion']=='2025-11-25'
        send('notifications/initialized',notify=True)
        assert send('ping')=={}
        names=[t['name'] for t in send('tools/list')['tools']]
        assert len(names)==10 and 'font_unicode_coverage' in names
        print('Tools:',names)
        print('FontCreator:',call('fontcreator_probe')['installed'])
        assert call('font_verify')['glyphs']==1189
        assert call('font_glyph',char='A')['advance']==700
        assert call('font_preview',text='Hverge 09').startswith(b'\x89PNG')
        assert call('font_verify',tag='BoldItalic')['weight']==700
        assert call('font_verify',tag='Optical')['glyphs']==144
        assert call('font_glyph',tag='Optical',char='@')['advance']==700
        q=call('font_optical_qa',text='n’t')
        assert q['sample_gaps']==[100,100] and q['passed'] and q['checked_pairs']==18225
        assert call('font_optical_qa',text='n’t',kern=0)['sample_gaps']==[300,300]
        assert call('font_optical_qa',text='A–Z',case=1)['positions'][1][2]==80
        assert call('font_optical_qa',format='png',text='“Hello!”').startswith(b'\x89PNG')
        assert call('font_preview',tag='Optical',text='$1,248.50').startswith(b'\x89PNG')
        assert call('font_optical_build',tag='Proof50',power=.5,spacing=.5)['summary']['passed']
        assert call('font_optical_qa',tag='Proof50',text='n’t')['sample_gaps']==[200,200]
        call('font_optical_build',tag='Optical',error=True)
        call('font_optical_build',tag='Unsafe',spacing=5,error=True)
        call('font_optical_qa',text='中文',error=True)
        assert call('font_build',tag='CustomLight',weight=2.5,core=.94,tracking=18,overrides={'2':[[[-13,8],[0,16],[13,8]],[[-13,-8],[0,-16],[13,-8]]]})['family']=='Hverge CustomLight'
        assert call('font_verify',tag='CustomLight')['sha256']==check(folder/'variants'/'CustomLight')['sha256']
        assert call('font_glyph',tag='CustomLight',char='2')['advance']==718
        xml=call('fontcreator_transform',tag='Wide',width=770)
        assert ET.parse(xml['xml']).findtext('.//Width')=='770.00'
        for kw in ({'tag':'release'},{'tag':'CustomLight'},{'tag':'../bad'},{'tag':'Bad','weight':8},{'tag':'Bad','overrides':{'A':[[[0,0],[0,0]]]}}):
            call('font_build',error=True,**kw)
        call('fontcreator_open',error=True,tag='../outside')
        call('fontcreator_open',error=True,format='exe')
        call('font_verify',error=True,tag='Unknown')
        proc.stdin.close(); assert proc.wait(timeout=10)==0
        print('PASS: stdio, variant, glyph editing, rendering, transform XML, validation and rejected inputs.')
if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=root) as test:
        smoke(Path(test))
