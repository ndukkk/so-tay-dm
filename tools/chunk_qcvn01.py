"""Cắt toàn văn QCVN 01:2026/BXD (pdftotext -layout) thành các đoạn theo mục cho khung Hỏi Claude của bản chính.
Cách dùng: pdftotext -layout qcvn.pdf raw.txt; python3 tools/chunk_qcvn01.py raw.txt qc01.json
Sau đó thay mảng QC01 trong bản chính bằng nội dung qc01.json."""
import re,json,sys
L=open(sys.argv[1],encoding='utf8').read().split('\n')[139:]
out=[]
for l in L:
    if re.fullmatch(r'\s*QCVN 01:2026/BXD\s*',l) or re.fullmatch(r'\s*\d{1,2}\s*',l): continue
    l=re.sub(r' {9,}','        ',l.rstrip())
    out.append(l)
txt='\n'.join(out); txt=re.sub(r'\n{3,}','\n\n',txt)
# split at clause starts x.y or x.y.z (line start)
lines=txt.split('\n'); chunks=[]; cur=None; h2={}
hd=re.compile(r'^\s*(\d\.\d{1,2}(?:\.\d{1,2})?)\s+(\S.*)$')
top=re.compile(r'^\s*([1-6]) ([A-ZĐ][A-ZĐÀ-Ỹ ,]+)$')
sec=''
def push():
    if cur and cur['t'].strip(): chunks.append(cur)
term=re.compile(r'^\s*(1\.4\.\d{1,2})\s*$')
pend=None
for l in lines:
    tm=term.match(l)
    if tm:
        push(); cur={'id':tm.group(1),'h':'','t':l.strip()+' '}; pend=True; continue
    if pend and l.strip():
        cur['h']='Giải thích từ ngữ: '+l.strip(); cur['t']+=l.strip()+'\n'; pend=None; continue
    m=hd.match(l); t=top.match(l)
    if t: sec=t.group(1)+' '+t.group(2).strip()
    if m and sec and m.group(1).split('.')[0]==sec.split(' ')[0]:
        key=m.group(1)
        if key.count('.')==1: h2[key]=m.group(2).strip()
        lvl3=key.count('.')==2
        # start new chunk at x.y and x.y.z
        push(); cur={'id':key,'h':(h2.get('.'.join(key.split('.')[:2]),'') if lvl3 else m.group(2).strip()),'t':l+'\n'}
    else:
        if cur is None: cur={'id':'1','h':'Quy định chung','t':''}
        cur['t']+=l+'\n'
push()
# merge tiny, split huge
res=[]
for c in chunks:
    if res and not c['id'].startswith('1.4.') and len(c['t'])<250 and res[-1]['id'].split('.')[:2]==c['id'].split('.')[:2] and len(res[-1]['t'])<3000:
        res[-1]['t']+=c['t']; continue
    while len(c['t'])>4500:
        cut=c['t'].rfind('\n',0,4000); res.append({'id':c['id'],'h':c['h'],'t':c['t'][:cut]}); c={'id':c['id'],'h':c['h'],'t':c['t'][cut:]}
    res.append(c)
for c in res: c['t']=c['t'].strip()
json.dump(res,open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(res),sum(len(c['t']) for c in res),max(len(c['t']) for c in res))
for c in res[:200:12]: print(c['id'],c['h'][:50],len(c['t']))
