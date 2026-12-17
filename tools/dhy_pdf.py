"""Liest den Grantha-Text aus dem PDF „Sakala Devatā Dhyāna Mañjarī“ (Font „Kunchithapatham“) und gibt IAST aus.
Nur Hilfswerkzeug für neue Blöcke, nicht Teil des Builds. Aufruf: python tools/dhy_pdf.py <buch.pdf> > verses.json
Benötigt: pip install pymupdf. Ergebnis immer Vers für Vers prüfen (Druckfehler im Buch!)."""
import sys,collections,json
BASE={'y':'k','Y':'kh','u':'g','U':'gh','i':'c','O':'j','a':'ṭ','A':'ṭh','s':'ḍ','n':'ḍ','d':'ṇ','D':'t','f':'th','F':'d','g':'dh','G':'n',
'h':'p','j':'b','J':'bh','k':'m','K':'y','l':'r','L':'l','z':'v','x':'ś','c':'ṣ','v':'s','b':'h',
'B':'nt','{':'kt','#':'nd','C':'nn','V':'ñc','N':'ñj','X':'ddh','%':'ṣṭ','/':'jñ','>':'śr','~':'dv','Z':'tv','m':'kṣ','H':'ph','I':'j','S':'ḍh','p':'jh'}
SUB={'8':'y','\\':'r','²':'v','¦':'t','…':'g','°':'m','«':'p','±':'l','©':'dh','ª':'n','¢':'ṭh','§':'th','‰':'c','Š':'j','Ÿ':'r','¶':'h','ˆ':'c','Ý':'r','¡':'ṭ','£':'ḍ','¨':'d','¥':'ṇ','ƒ':'k','³':'ś',':':'hm','¹':'tr'}
VS={'3':'ā',']':'i','›':'i','[':'ī','6':'u','7':'ū','4':'ṛ'}
IND={'q':'a','Q':'ā','t':'e','e':'u','E':'ū','r':'ṛ','w':'i'}
POST={';':'ṃ',',':'ḥ','*':'m','µ':'t','M':'t','<':'n','0':'','–':''}
PUN={'-':'|','--':'||'}
unk=collections.Counter();ctx=collections.defaultdict(list)
def dec(s):
    out=[];i=0;n=len(s)
    while i<n:
        ch=s[i]
        if ch==' ': out.append(' ');i+=1;continue
        if ch=='-':
            if s[i:i+2]=='--': out.append(' ||');i+=2
            else: out.append(' |');i+=1
            continue
        pre=''
        if ch=='1':
            if s[i:i+2]=='11': pre='ai';i+=2
            else: pre='e';i+=1
            if i>=n: out.append('{1}');break
            ch=s[i]
        if ch in BASE:
            cl=BASE[ch];i+=1;rep=False
            while i<n and (s[i] in SUB or s[i]=='9'):
                if s[i]=='9': rep=True
                else: cl+=SUB[s[i]]
                i+=1
            v='a'
            if i<n and s[i] in VS: v=VS[s[i]];i+=1
            while i<n and (s[i]=='9' or (s[i] in SUB and v!='a')):
                if s[i]=='9': rep=True
                else: cl+=SUB[s[i]]
                i+=1
            if i<n and s[i]=='2': v='au' if v=='a' else v+'?au';i+=1;pre=''
            if pre=='e': v={'a':'e','ā':'o'}.get(v,'e?'+v)
            elif pre=='ai': v={'a':'ai'}.get(v,'ai?'+v)
            # final markers directly after consonant mean no vowel
            out.append(('r' if rep else '')+cl+v);continue
        if ch in IND: out.append(IND[ch]);i+=1;continue
        if ch in POST:
            m=POST[ch]
            if ch in 'µ0' and out and out[-1].endswith('a'): out[-1]=out[-1][:-1]; m=''
            out.append(m);i+=1;continue
        if ch in VS: out.append('{'+ch+'}');unk[ch]+=1;i+=1;continue
        unk[ch]+=1;ctx[ch].append(s[max(0,i-6):i+6]);out.append('{'+ch+'}');i+=1
    return ''.join(out)
import fitz,collections,json,re
d=None
def lines(pi):
    p=d[pi];rot=p.rotation;W=p.rect.width
    segs=collections.defaultdict(list)
    for b in p.get_text("rawdict")["blocks"]:
        for l in b.get("lines",[]):
            for s in l["spans"]:
                k="K" if "Kunch" in s["font"] else ("T" if "Times" in s["font"] else None)
                if not k: continue
                for c in s["chars"]:
                    x0,y0,x1,y1=c["bbox"]
                    if rot==270: vx,vy=y0,595-x1
                    elif rot==90: vx,vy=842-y1,x0
                    else: vx,vy=x0,y0
                    segs[(vx>=W/2,round(vy/3))].append((vx,c["c"],k))
    rows=[]
    for (half,vb),cs in segs.items(): rows.append([half,vb*3,cs])
    rows.sort(key=lambda r:(r[0],r[1]))
    res=[]
    for r in rows:
        if res and res[-1][0]==r[0] and abs(res[-1][1]-r[1])<=6: res[-1][2]=res[-1][2]+r[2]
        else: res.append(r)
    final=[]
    for h,y,cs in res:
        cs.sort(key=lambda t:t[0]);out=[]
        for vx,ch,k in cs:
            if any(o[1]==ch and abs(o[0]-vx)<2.0 for o in out[-6:]): continue
            out.append((vx,ch,k))
        num="".join(ch for _,ch,k in out if k=="T" and ch.isdigit())
        t="".join(ch for _,ch,k in out if k=="K")
        t=" ".join(t.split())
        if t or num: final.append((int(h),y,num,t))
    return final
def verses(pdf, first=6, last=45):
    global d
    d = fitz.open(pdf)
    raw = [(pi, h, y, num, t) for pi in range(first, last) for h, y, num, t in lines(pi)]
    def norm(t):
        toks = t.split()
        if toks and sum(len(x) <= 2 for x in toks) / len(toks) > 0.5: t = t.replace(" ", "")
        return t
    V, cur = [], None
    for pi, h, y, num, t in raw:
        if t.replace(" ", "").startswith("g83GkNl]"): continue
        if num and not t:
            if y > 550: continue
            if cur and not cur["num"]: cur["num"] = num
            continue
        t = norm(t)
        if "g83G*" in t:
            cur = {"num": num, "page": pi, "head": dec(t), "lines": []}; V.append(cur); continue
        if cur is not None: cur["lines"].append(dec(t))
    return V


if __name__ == "__main__":
    import sys
    json.dump(verses(sys.argv[1]), sys.stdout, ensure_ascii=False, indent=1)
