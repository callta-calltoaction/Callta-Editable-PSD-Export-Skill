import base64,re,sys,json,os
HERE=os.path.dirname(os.path.abspath(__file__))
ENGINE=os.path.join(HERE,'psd-engine-template.html')
ASSETS={}  # filled from --asset KEY=path  (use {{KEY}} in the markup)
def build(css_f, body_f, out, title, sub, W, H, hint, fname):
    t=open(ENGINE).read()
    css=open(css_f).read(); body=open(body_f).read()
    a=t.index('/* ---------- slide base'); b=t.index('</style>',a)
    gs=t.index('<div class="grid" id="grid">'); ge=t.index('<input type="file" id="picker"')
    head=t[:a]+'@@CSS@@'+t[b:gs]; tail=t[ge:]
    # The frame size is set in three marked places of the engine; nothing else is touched.
    head=head.replace(':root{--fw:1080px;--fh:1350px} /* @FRAME-CSS */', f':root{{--fw:{W}px;--fh:{H}px}} /* @FRAME-CSS */')
    head=head.replace('@page{size:1080px 1350px;margin:0} /* @FRAME-PAGE */', f'@page{{size:{W}px {H}px;margin:0}} /* @FRAME-PAGE */')
    tail=tail.replace('const FW = 1080, FH = 1350; /* @FRAME-JS */', f'const FW = {W}, FH = {H}; /* @FRAME-JS */')
    head=head.replace('@@CSS@@',css)
    head=re.sub(r'<h1>.*?</h1>',f'<h1>{title}<small>{sub}</small></h1>',head,count=1,flags=re.S)
    head=re.sub(r'<p class="hint">.*?</p>',f'<p class="hint">{hint}</p>' if hint else '',head,count=1,flags=re.S)
    head=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',head,count=1,flags=re.S)
    tail=tail.replace('callta-design',fname)
    out_s=head+body+'\n\n'+tail
    
    def recolour(s,c):  # KEY=path(#hex): every fill/stroke colour in the SVG becomes that colour
        s=re.sub(r'(fill|stroke)="(?!none)[^"]*"',lambda m:f'{m.group(1)}="{c}"',s)
        return re.sub(r'(fill|stroke)\s*:\s*(?!none)[^;"}]+',lambda m:f'{m.group(1)}:{c}',s)
    svg=lambda p,c=None: 'data:image/svg+xml;base64,'+base64.b64encode((recolour(open(p).read(),c) if c else open(p).read()).encode()).decode()
    def img(p):
        ext=p.lower().rsplit('.',1)[-1]; mt={'jpg':'image/jpeg','jpeg':'image/jpeg','png':'image/png','webp':'image/webp'}.get(ext)
        if ext=='svg': return svg(p)
        return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
    m={}
    for k,v in ASSETS.items():
        if '#' in v and v.endswith(')'):   # recolour: path(#ffffff)
            p,c=v[:-1].split('(');m[k]=svg(p,c)
        else: m[k]=img(v)
    out_s=re.sub(r'\{\{(\w+)\}\}',lambda x:m.get(x.group(1),x.group(0)),out_s)
    left=re.findall(r'\{\{(\w+)\}\}',out_s)
    assert not left, 'Missing --asset for: '+', '.join(sorted(set(left)))
    open(out,'w').write(out_s); print(out,len(out_s))

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description='Wrap a design (CSS + slide markup) in the PNG/PSD/PDF export engine.')
    ap.add_argument('--css',required=True); ap.add_argument('--body',required=True); ap.add_argument('--out',required=True)
    ap.add_argument('--w',type=int,default=1080); ap.add_argument('--h',type=int,default=1350)
    ap.add_argument('--title',default='Design'); ap.add_argument('--subtitle',default='')
    ap.add_argument('--hint',default=''); ap.add_argument('--name',default='design')
    ap.add_argument('--asset',action='append',default=[],help='KEY=path  or  KEY=path(#hex) to recolour an SVG')
    a=ap.parse_args()
    for kv in a.asset:
        k,v=kv.split('=',1); ASSETS[k]=v
    build(a.css,a.body,a.out,a.title,a.subtitle or f'{a.w}×{a.h}',str(a.w),str(a.h),a.hint,a.name)
