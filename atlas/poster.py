"""Pure SVG renderer. Data are plain text, paths and geometric primitives."""
from html import escape
from . import VISION, depth, heads, size, structural
from .interfaces import TASKS

INK = "#112E3B"
MUTED = "#45616C"
ACCENT = "#C05315"
LIGHT = "#D7E2E4"
MILK = "#F6F9F9"
WHITE = "#FFFFFF"
TINT = "#E0F5EE"
GREEN = "#087861"
PURPLE = "#51479C"
VIOLET = "#EDEBFC"

def width_estimate(s):
    return sum(.35 if k in " ilt1I.·,:" else .88 if k in "WQOGMm×" else .66 for k in str(s))


class Sheet:
    def __init__(self, m, no):
        self.m, self.c, self.no = m, m["config"], no
        self.key = m["id"]
        self.kind, self.open = m["kind"], structural(m)
        self.dark, self.tint = ((GREEN,TINT) if self.open else (PURPLE,VIOLET))
        self.p = ['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="1280" viewBox="0 0 1180 1280" role="img" aria-labelledby="title desc">',
                  '<title id="title">'+escape(m["name"])+'</title><desc id="desc">'+escape(m["description"])+'</desc>']
        self.add = self.p.append
        self.rect(0,0,1180,1280,0,WHITE)
        self.rect(0,0,1180,10,0,self.dark)

    def rect(self,x,y,w,h,r=13,fill=WHITE,stroke="none",sw=2,dash=""):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-dasharray="{dash or "none"}"/>')

    def text(self,x,y,s,fs=23,weight=500,fill=INK,anchor="start",limit=1100,spacing=0):
        s=str(s)
        f = min(fs, (limit-len(s)*spacing)/max(.1,width_estimate(s)))
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans,Arial,sans-serif" font-weight="{weight}" font-size="{f:.2f}" fill="{fill}" letter-spacing="{spacing}">{escape(s)}</text>')

    def arrow(self,pts,col=INK,sw=2.6,head=True,dashed=False):
        coords = " ".join(f"{x},{y}" for x,y in pts)
        dash = ' stroke-dasharray="6 7"' if dashed else ""
        self.add(f'<polyline points="{coords}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{dash}/>')
        if head:
            x,y = pts[-1]
            dx,dy = x-pts[-2][0], y-pts[-2][1]
            dx,dy = (dx>0)-(dx<0), (dy>0)-(dy<0)
            a,b=x-10*dx,y-10*dy
            self.add(f'<polygon points="{x},{y} {a-5*dy},{b+5*dx} {a+5*dy},{b-5*dx}" fill="{col}"/>')

    def node(self,x,y,w,s,style="",h=56):
        if style == "add":
            self.add(f'<circle cx="{x}" cy="{y}" r="17" fill="white" stroke="{INK}" stroke-width="2.6"/>')
            self.text(x,y+7,s,23,700,INK,"middle")
            return
        fill,border,ink = {"focus":(self.dark,self.dark,WHITE),"deep":(INK,INK,WHITE),
                           "tag":(self.tint,self.dark,self.dark),"private":(WHITE,self.dark,self.dark),
                           "loop":("#FFF0E5",ACCENT,ACCENT)}.get(style,(WHITE,"#8BA2AB",INK))
        self.rect(x-w/2,y-h/2,w,h,12,fill,border,2,"8 6" if style=="private" else "")
        self.text(x,y+7,s,22,650,ink,"middle",w-22)

    def header(self):
        m,c = self.m,self.c
        self.text(48,56,"LLM   /   ARCHITECTURE ATLAS",17,700,self.dark,spacing=2)
        self.text(1132,56,f"{m['org']}    /    {m['year']}      •      {self.no:03}",18,600,MUTED,"end",530)
        self.text(44,129,m["name"],53,700,INK,limit=1088)
        self.rect(48,161,1084,100,14,MILK)
        if self.open:
            typ = "DEPTH SCHEDULE" if self.kind == "subloop" else ("ENC + DEC" if self.kind=="seq" else "DEPTH")
            items = [(typ,depth(m)),("MODEL WIDTH",size(c.get("width"))),
                     ("VOCAB ROWS",size(c.get("vocab"))),
                     ("REPORTED CTX" if m.get("limit_type") else "POSITION FIELD",size(c.get('limit')))]
        else:
            items = [("EVIDENCE","System view"),("WEIGHTS","Beta unverified" if m["id"]=="grok-2" else "Closed"),("LAYER COUNT","Undisclosed"),("REPORTED CTX",size(c.get('limit')))]
        for j,(lab,value) in enumerate(items):
            x = 72+j*270
            if j:
                self.arrow([(x-22,182),(x-22,239)], LIGHT,2,False)
            self.text(x,196,lab,15,700,MUTED,limit=226,spacing=1.2)
            self.text(x,235,value,28,700,INK,limit=232)
        self.text(49,308,"01    /    "+("DATA FLOW" if self.open else "PUBLIC BOUNDARY"),17,700,self.dark,spacing=1.3)
        self.text(596,308,"read upward",17,500,MUTED,"end")
        self.text(645,308,"02    /    "+("MECHANISM" if self.open else "EXTERNAL CHECK"),17,700,self.dark,spacing=1.3)

    def skeleton(self):
        k,n = self.kind,self.key
        m,c = self.m,self.c
        ops,arcs=[],[]
        def node(s,t=""):
            ops.append((s,t))
        def unit(s,style,norm="RMSNorm",after=False,branch=False,both=False,skip=False):
            start=len(ops)
            if not after and not branch and not skip:
                node(norm)
            node(s,style)
            if branch or both:
                node(norm)
            merge = "G" if k in {"muse","qsa"} else "+"
            node(merge,"add")
            arcs.append((start,len(ops)-1))
            if after:
                node(norm)
        mm = m["mixer"]
        ff = ("MoE  ·  "+str(c["top"])+" of "+str(c["experts"])) if c.get("experts") else m["act"]+" FFN"
        if k=="parallel":
            node("Input normalization")
            node(mm+"   ∥   "+m["act"],"deep")
            node("Sum of both paths","focus")
            node("+","add");arcs.append((0,3))
        elif k=="seq":
            node("Encoder self-attention","deep")
            node("Encoder FFN","focus")
            node("Encoder memory","tag")
            node("Decoder cross-attention","deep")
            node("Decoder FFN","focus")
        elif k=="ssm":
            node("RMSNorm")
            node("Input expansion")
            node("Causal convolution","deep")
            node(mm,"focus")
            node("Gate + projection")
            node("+","add");arcs.append((0,5))
        elif k=="nemotron":
            node("Mamba-2  ·  M","deep")
            node("MoE  ·  E","focus")
            node("M  →  E  →  M")
            node("GQA  ·  attention","deep")
            node("MoE  ·  E","focus")
        elif k=="ced":
            node("20 × causal encoder","deep")
            node("Encoder memory")
            node("Shared global KV","tag")
            node("20 × causal decoder","focus")
            node("Decoder states")
        elif k=="subloop":
            node("Segment input")
            node("Sparse read + local KV","deep")
            node("MoE  ·  8 of 256 + 1 shared","focus")
            node("Segment output")
        elif k in {"csa","qsa","kda","kdsa","muse"}:
            merge={"csa":"mHC  ·  4 streams","qsa":"Gated residual","kda":"AttnRes","kdsa":"AttnRes","muse":"Gated residual"}[k]
            if n=="kimi-linear":
                merge="Residual add"
            node("RMSNorm" if k!="muse" else "Input normalization")
            node(mm,"deep")
            node(merge,"tag")
            node(ff,"focus")
            node(merge,"tag")
            arcs=[(0,2),(3,4)]
        else:
            norm = "LayerNorm" if k in {"enc","post","preln","xl","rw4","rw7"} else "RMSNorm"
            kwargs = dict(norm=norm,after=k in {"enc","post","xl"},branch=k=="branch",both=k=="sandwich")
            unit(mm,"deep",**kwargs)
            unit("ChannelMix" if k in {"rw4","rw7"} else ff,"focus",**kwargs)
        return ops,arcs

    def structure(self):
        c,k,n = self.c,self.kind,self.key
        self.rect(48,331,548,851,24,MILK,LIGHT)
        self.rect(69,459,476,544,20,self.tint)
        x = 292
        if k=="seq":
            tag="Dual stack   /   "+depth(self.m)
        elif k=="subloop":
            tag="Shared stack   ×   28"
        elif k=="nemotron":
            tag="First 7 of 52 operations"
        elif k=="ced":
            tag="Causal encoder–decoder"
        else:
            tag=("Shared stack" if c.get("passes") else "Layer pattern")+"   ×   "+str(c["layers"])
        self.text(87,490,tag,17,700,self.dark,limit=192)
        ops,arcs = self.skeleton()
        yy=[951-i*(405/(len(ops)-1)) for i in range(len(ops))]
        h=min(53,405/(len(ops)-1)-17)
        def rad(i):
            return 17 if ops[i][1]=="add" else h/2
        width=338
        for i,j in arcs:
            by=(yy[i]+yy[i-1])/2 if i else 993
            if i and ops[i-1][1]=='add':
                by=yy[i-1]-17-5
            ex = x + (17 if ops[j][1]=='add' else width/2)
            self.arrow([(x,by),(496,by),(496,yy[j]),(ex+1,yy[j])],INK,2.5)
        for i,(s,style) in enumerate(ops):
            if i+1<len(ops):
                self.arrow([(x,yy[i]-rad(i)),(x,yy[i+1]+rad(i+1)+1)],sw=2)
            self.node(x,yy[i],width,s,style,h)
        self.arrow([(x,1049-27),(x,yy[0]+rad(0)+1)])
        if k=="loop":
            self.arrow([(x,yy[-1]-rad(len(ops)-1)),(x,461)])
            self.node(x,437,315,"RMSNorm","",44)
            self.arrow([(x,415),(x,396)])
        else:
            self.arrow([(x,yy[-1]-rad(len(ops)-1)),(x,420)])
        self.arrow([(x,1106),(x,1078)])
        embed = "Token embeddings"
        if n in VISION:
            embed="Tokens + media features"
        elif self.m["pos"]=="learned":
            embed="Token + position"
        if n=='albert':
            embed="Embedding 128 → 768"
        if k=="seq":
            embed="Source embeddings"
        head = "Final norm → LM head"
        if k in {"post","xl","branch"}:
            head = "Vocabulary projection" if k!="branch" else "Final norm → LM head"
        if k=="enc":
            head = "Masked token head"
        if k=="diffusion":
            head = "Denoising predictions"
        if k=="enc" and n!="albert":
            embed = "Tokens + positions"
        if k=="subloop":
            embed,head="26 × prelude","24 × coda → LM head"
        if k=="ssm" and n=="mamba-2":
            head="RMSNorm → LM head"
        if n=="bart":
            head="Vocabulary projection"
        if k=="loop":
            self.node(x,372,315,"LM head","deep",46)
        else:
            self.node(x,390,390,head,"deep")
        self.node(x,1050,385,embed)
        self.node(x,1134,385,"Tokens + media" if k=="subloop" else "Source tokens" if k=="seq" else ("Masked tokens" if k in {"diffusion","enc"} else ("Text + media" if n in VISION else "Input tokens")),"tag")
        if c.get("passes") or k=="diffusion":
            full = k=="loop"
            by = 407 if full else 511
            ey = 1014 if k!="diffusion" else 1091
            if k=="diffusion":
                by=390
            sx = 489 if by==390 else x
            self.arrow([(sx,by),(567,by),(567,ey),(x+2,ey)],ACCENT,4)
            self.add('<g transform="translate(568 741) rotate(-90)">')
            s = "remask" if k=="diffusion" else ("reuse for pass 2" if full else f"{c['passes']} passes")
            self.rect(-99,-18,198,36,9,"#FFF0E5",ACCENT)
            self.text(0,6,s,17,700,ACCENT,"middle",176)
            self.add("</g>")
        if k=="seq":
            j=3
            self.node(497,yy[j]-54,163,"Causal self","tag",35)
            self.arrow([(491,yy[j]-36),(491,yy[j]),(x+width/2+1,yy[j])],self.dark)
            self.text(521,yy[j]-83,"target",15,600,MUTED,"middle")

    def closeup(self):
        c,m,k = self.c,self.m,self.kind
        self.rect(643,331,489,439,23,WHITE,LIGHT)
        specials = {
            "ced":("Causal memory","Encoder + decoder states","Encoder KV","Local KV","Causal read","Decoder update"),
            "subloop":("Second pass","Prior + current states","Prior indices","Local KV","Merge reads","Update hidden state"),
            "ssm":("State update","Input projection","State path","SiLU gate","Multiply","Output projection"),
            "rw4":("Time mixing","Shift + mix","Weighted KV","Receptance","Multiply","Output projection"),
            "rw7":("Matrix recurrence","Previous state","Decay / erase","Write","Add","Readout"),
        }
        moe="experts" in c
        if k in specials:
            title,a,b,d,e,f=specials[k]
        elif moe:
            title = "Expert routing"
            a = f"Token → router ({c['experts']})" if not c.get("shared") and self.key!="gemma-4-moe" else "Token features"
            b = f"Top {c['top']} experts"
            d = (str(c["shared"])+" shared") if c.get("shared") else ("Dense path" if self.key=="gemma-4-moe" else "Gate weights")
            e = "Weighted sum + shared" if c.get("shared") else ("Add dense path" if self.key=="gemma-4-moe" else "Weighted sum")
            f = "FFN output"
        elif m["act"] in {"SwiGLU", "GeGLU", "Gated MLP"}:
            title,a,b,d,e,f=m["act"],"Hidden state",("Linear + GELU" if m["act"]=="GeGLU" else "Linear + SiLU"),"Linear","×","Down projection"
        else:
            title,a,b,d,e,f="Feed-forward","Hidden state","Expand",None,m["act"],"Down projection"
        self.text(671,377,title,27,700,INK,limit=438)
        x=887
        self.node(x,437,350,f,"tag",48)
        self.node(x,527,340,e,"add" if e=="×" else "focus",48)
        self.node(x,708,350,a,"",48)
        self.arrow([(x,509 if e=="×" else 503),(x,462)])
        if d:
            for z,v in [(777,b),(998,d)]:
                self.node(z,615,207,v,"",51)
                self.arrow([(x,684),(x,663),(z,663),(z,642)])
                self.arrow([(z,589),(z,570),(x,570)],head=False)
            self.arrow([(x,570),(x,545 if e=="×" else 552)])
        else:
            self.node(x,615,340,b,"",51)
            self.arrow([(x,684),(x,642)])
            self.arrow([(x,589),(x,552)])
        self.text(646,819,"03    /    LAYER NOTES",17,700,self.dark,spacing=1.3)
        self.rect(643,843,489,339,23,MILK)
        main = m["feature"]
        self.text(669,892,main,23,700,INK,limit=437)
        if k=="subloop":
            notes=[("Shared stack","28 layers × 2"),("Query heads","64"),("KV latent","512"),("Index budget","2,048"),("Loop window","128")]
        else:
            if c.get("q"):
                hv = heads(m)
                if "head" in c:
                    hv+=f"   ·   d = {c['head']}"
                if "global_kv" in c:
                    hv=str(c['kv'])+" / "+str(c['global_kv'])+" KV"
            else:
                hv = "Recurrent state"
            field = "Local / global" if "global_kv" in c else ("Q / KV" if c.get('kv') else ("Queries" if c.get("q") else "Memory"))
            ff = size(c.get("ff"))
            if moe and c.get("ff"):
                ff+=" per expert"
            if c.get("latent"):
                field2,stat="KV latent",size(c['latent'])
            elif c.get("passes"):
                field2,stat = "Block visits",str(c["layers"]*c["passes"])
            elif c.get("window"):
                field2,stat = "Window",size(c["window"])
            elif c.get("index"):
                field2,stat = "Index budget",size(c["index"])
            elif c.get("dense"):
                field2,stat = "Dense prefix",str(c['dense'])+" layers"
            elif k in {"kda","kdsa"}:
                field2,stat="Global path","7 layers" if self.key=="kimi-linear" else "24 layers"
            elif k in {"enc","diffusion"}:
                field2,stat="Visibility","Bidirectional"
            elif k=="ssm":
                field2,stat="Cache","Fixed state"
            else:
                field2,stat="Stack","Enc + dec" if k=="seq" else "Causal"
            notes=[("Mixer",m["mixer"]),(field,hv),("Position",m["pos"]),("Inner width",ff),(field2,stat)]
        for i,(lab,val) in enumerate(notes):
            y=947+i*49
            self.arrow([(669,y-32),(1105,y-32)],LIGHT,1.5,False)
            self.text(669,y,lab,18,500,MUTED,limit=159)
            self.text(1106,y,val,19,700,INK,"end",259)

    def boundary(self):
        x=318
        m,k=self.m,self.kind
        self.rect(48,331,548,851,24,MILK,LIGHT)
        self.rect(77,535,484,409,20,self.tint,self.dark,2,"9 7")
        self.text(105,579,"REPORTED SYSTEM",16,700,self.dark,spacing=1)
        self.node(x,1111,409,m["mixer"],"tag",65)
        self.arrow([(x,1078),(x,1014)])
        self.node(x,980,348,"Input to training" if k=="preference" else "Task input","",58)
        self.arrow([(x,951),(x,883)])
        if k=="preference":
            items=["Supervised tuning","Reward model","PPO update"]
        elif self.key=='gpt-5':
            items=["Request router","Fast   /   Thinking","Selected response"]
        elif self.key=='gemini-4-argon':
            items=["Legacy identifier","Service redirect","Carbon for prior projects"]
        else:
            items=["Provider boundary",m["name"],m["feature"]]
        if k=="preference" or self.key in {"gpt-5","gemini-4-argon"}:
            for j,s in enumerate(items):
                y=848-113*j
                self.node(x,y,429,s,["","deep","focus"][j],65)
                if j<2:
                    self.arrow([(x,y-33),(x,y-79)])
        else:
            self.rect(104,599,428,280,17,WHITE,self.dark)
            self.text(x,671,m["name"],30,700,INK,"middle",394)
            self.text(x,727,m["feature"],22,650,self.dark,"middle",401)
            self.arrow([(140,760),(497,760)],LIGHT,2,False)
            self.text(x,808,"Internal topology omitted",19,600,MUTED,"middle",380)
            self.text(x,843,"Public behavior only",18,500,MUTED,"middle",380)
        self.arrow([(x,589),(x,477)])
        label={"preference":"Updated policy","stream":"Response stream","tools":"Text or tool request","ui":"Proposed action","code":"Suggested edits"}.get(k,"Response")
        self.node(x,441,400,label,"deep",67)
        self.text(x,374,"OBSERVABLE RESULT",16,700,MUTED,"middle",404,1.6)

        self.rect(643,331,489,480,22,WHITE,LIGHT)
        self.text(671,382,"Offline exercise",27,700,INK)
        self.text(671,419,"Synthetic inputs  /  local checks",19,500,MUTED)
        for j,s in enumerate(TASKS[k]):
            y=489+j*114
            self.node(887,y,400,s,"focus" if j==2 else "",60)
            if j<2:
                self.arrow([(887,y+31),(887,y+83)],self.dark)
        self.text(646,865,"03    /    DISCLOSURE",17,700,self.dark,spacing=1.3)
        self.rect(643,889,489,293,22,self.tint)
        self.text(672,939,"What stays unknown",26,700,INK,limit=425)
        for i,s in enumerate(["Exact layer layout", "Attention and KV geometry", "Detailed weight shapes"]):
            self.text(672,989+i*43,"—   "+s,21,500,INK,limit=426)
        self.text(672,1141,"Optional API example" if m.get("api") else "Local exercise only",20,700,self.dark,limit=425)

    def draw(self):
        self.header()
        if self.open:
            self.structure()
            self.closeup()
        else:
            self.boundary()
        self.arrow([(48,1211),(1132,1211)],LIGHT,2,False)
        typ={"spec":"MODEL SPEC","mirror":"CONVERTED CONFIG","paper":"REPORT VIEW","interface":"INTERFACE ONLY"}[self.m["status"]]
        self.text(48,1252,typ,16,700,self.dark,limit=248,spacing=1)
        self.text(319,1252,self.key+"    /    "+("schematic" if self.open else "no inferred layers"),17,500,MUTED,limit=552)
        self.text(1132,1252,"2026  ·  12  ·  27",17,600,MUTED,"end")
        self.add("</svg>")
        return "\n".join(self.p)+"\n"
