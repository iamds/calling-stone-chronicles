import sys, zipfile, os
import xml.etree.ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
z = zipfile.ZipFile(src)
rels = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('word/_rels/document.xml.rels'))}
body = ET.fromstring(z.read('word/document.xml')).find(W+'body')
n=0
def para(p):
    global n
    sty = p.find(f'{W}pPr/{W}pStyle'); sty = sty.get(W+'val') if sty is not None else ''
    lst = p.find(f'{W}pPr/{W}numPr') is not None
    txt=''
    for el in p.iter():
        if el.tag==W+'r':
            t=''.join(x.text or '' for x in el.findall(W+'t'))
            if el.find(W+'tab') is not None: t='\t'+t
            b=el.find(f'{W}rPr/{W}b'); i=el.find(f'{W}rPr/{W}i')
            if t.strip() and b is not None and b.get(W+'val') not in ('0','false'): t='**'+t+'**'
            if t.strip() and i is not None and i.get(W+'val') not in ('0','false'): t='_'+t+'_'
            txt+=t
        elif el.tag==A+'blip':
            tgt=rels.get(el.get(R+'embed'))
            if tgt:
                n+=1; ext=os.path.splitext(tgt)[1]; fn=f'img{n:02d}{ext}'
                open(os.path.join(out,fn),'wb').write(z.read('word/'+tgt)); txt+=f'[IMG {fn}]'
        elif el.tag==W+'hyperlink':
            rid=el.get(R+'id')
            if rid: txt+=f'[LINK {rels.get(rid)}]'
    return ('['+sty+'] ' if sty else '')+('- ' if lst else '')+txt
lines=[]
for el in body:
    if el.tag==W+'p': lines.append(para(el))
    elif el.tag==W+'tbl':
        for tr in el.iter(W+'tr'):
            lines.append('| '+' | '.join(' '.join(para(p) for p in tc.iter(W+'p')) for tc in tr.iter(W+'tc'))+' |')
open(os.path.join(out,'text.txt'),'w').write('\n'.join(lines))
print(n,'images')
