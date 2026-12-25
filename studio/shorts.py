from eng import *
W,H=1080,1920
SC=[];SFX={}
def chunks(s):
    w=s.split(); out=[];cur=[]
    for x in w:
        cur.append(x); n=len(' '.join(cur))
        if n>=17 or x[-1] in '.,?!…' and n>=6: out.append(' '.join(cur)); cur=[]
    if cur:
        if out and len(' '.join(cur))<5: out[-1]+=' '+' '.join(cur)
        else: out.append(' '.join(cur))
    return out
NUM=[('two hundred and twenty five','225'),('two hundred and forty three','243'),('six and a half kilometres an hour','6.5 km/h'),('four hundred and sixty five degrees','465 degrees'),('two hundred','200')]
def disp(s):
    for a,b in NUM: s=s.replace(a,b)
    return s
def caption(g,v,n,cu,t):
    for i,s in enumerate(dict(S[v])[n]):
        d=D[f'{v}_{n}_{i}']; 
        if cu[i]-.05<=t<cu[i]+d+.2:
            ch=chunks(disp(s)); L=[len(x)+3 for x in ch]; k=(t-cu[i])/d*sum(L); a=0
            for x,l in zip(ch,L):
                if k<a+l or x is ch[-1]:
                    age=(k-a)/sum(L)*d; sc=.86+.14*eout(age,-.02,.12); wd=g.tw(x,92,'Nunito ExtraLight'); g.text(x,540,1490,min(92,92*930/wd),'white','Nunito ExtraLight',sc=sc,out='plum',ow=.26); return
                a+=l
def scene(v,name,tail=.2,sfx=()):
    def d(f):
        cu,T=timing(v,name,lead=.12,gap=.16,tail=tail)
        def h(g,t,f=f): f(g,t,cu,T); g.c.identity_matrix(); g.c.reset_clip(); caption(g,v,name,cu,t)
        SC.append((v+'_'+name,h,T,cu)); SFX[v+'_'+name]=[(n,(cu[k[0]]+k[1]) if isinstance(k,tuple) else k) for n,k in sfx]; return f
    return d
# ------------------------------------------------------------ props
def seabg(g,t,floor=1):
    g.bg('#1D7FC4','#132A66')
    for i in range(5): 
        x=100+i*230+sin(t*.4+i)*40; g.poly([(x,0),(x+90,0),(x+260,1500),(x-60,1500)],'white',.05)
    r=random.Random(1)
    for i in range(26): g.ring(r.random()*W+sin(t+i)*12,(r.random()*H-t*(60+60*r.random()))%H,6+12*r.random(),'white',3,.35)
    if floor:
        g.ell(300,1960,900,330,'#D9B26A'); g.ell(980,1990,700,300,'#C79A52')
        for bx,h,cc in((90,300,'mint'),(170,220,'#38B58E'),(960,330,'pink'),(1030,220,'tom')):
            for q in range(3): g.curve((bx+q*22,1720),(bx+q*22+sin(t*1.5+q)*30,1720-h*.4),(bx+q*30-sin(t*1.5+q)*40,1720-h*.7),(bx+q*34+sin(t*1.5+q+1)*36,1720-h+q*30),cc,20)
def limb(g,pts,w0,w1,col,suck=None):
    n=len(pts); Lf=[];Rt=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)]; b=pts[min(n-1,i+1)]; d=atan2(b[1]-a[1],b[0]-a[0]); w=lerp(w0,w1,i/(n-1)); Lf.append((x+sin(d)*w,y-cos(d)*w)); Rt.append((x-sin(d)*w,y+cos(d)*w))
    g.poly(Lf+Rt[::-1],col); g.circ(*pts[-1],w1,col)
    if suck:
        for i in range(3,n-1,2): x,y=pts[i]; g.circ(x,y,lerp(w0,w1,i/(n-1))*.42,suck)
def octo(g,x,y,s,t,mode='idle',xray=0,rot=0,mood='happy',look=(0,0),hearts=None,skin='#E8577E',neuro=0,flash=-1):
    dk=mix(skin,'plum',.25); lt=mix(skin,'white',.35)
    g.c.save(); g.c.translate(x,y); g.c.rotate(rot); g.c.scale(max(s,.001),max(s,.001))
    order=[0,7,1,6,2,5,3,4]
    for q in order:
        u=(q-3.5)/3.5; pts=[]; N=18
        for i in range(N):
            k=i/(N-1); L=330
            if mode=='swim': pul=.5+.5*sin(t*5); px=u*(95+60*k*pul)+sin(k*5-t*6+q)*14*k; py=60+k*(L+60)
            elif mode=='crawl': px=u*(90+300*k)+sin(k*4-t*4+q*1.3)*22*k; py=70+sin(min(1,k*1.5)*pi/2)*150-ein(k,.55,1)*50*(1+.6*sin(t*4+q))
            else: px=u*(90+260*k)+sin(k*5-t*2.2+q*1.1)*34*k; py=60+sin(k*2.0)*215-(k**3)*(120+30*sin(t*2+q))
            pts.append((px,py))
        limb(g,pts,38,8,dk if q in(0,7,2,5) else skin,lt)
        if neuro>0:
            nn=int(N*neuro)
            if nn>1: g.line(pts[:nn],'inn',7,.95)
            for i in range(2,nn,3): 
                b=.5+.5*sin(t*8-i*.8+q); g.glow(*pts[i],34,'inn',.7*b); g.circ(*pts[i],9,'inn')
            if q==flash: g.glow(*pts[-1],110,'mint',.95)
    # mantle
    sq=.03*sin(t*3) if mode!='swim' else .1*sin(t*5)
    g.ell(0,-130,170*(1+sq),215*(1-sq),skin); g.ell(-50,-200,60,90,'white',.16,.4); g.ell(0,45,125,75,skin)
    for a,b,c in((70,-250,20),(100,-190,14),(35,-290,12)): g.ell(a,b,c,c*.8,dk,.6)
    if xray: g.ell(0,-150,140,170,'#7FC9F2',.9*xray); g.ell(0,-150,128,158,'#17407F',.55*xray)
    if hearts:
        for i,(hx,hy,hs) in enumerate(((0,-150,1.5),(-78,-120,.85),(78,-120,.85))):
            k=hearts[i]
            if k is None: continue
            stop=k<0; b=1 if stop else 1+.16*max(0,sin(t*7+(0 if i else 1.6)))**3
            heart(g,hx,hy,34*hs*b*min(1,abs(k)),'grey' if stop else 'tom')
    for sd in(-1,1):
        ex,ey=sd*62,18; g.circ(ex,ey,46,skin); g.circ(ex,ey,36,'white')
        if mood=='tired': g.rect(ex-20+look[0]*8,ey+4,40,14,'plum',7); g.rr(ex-40,ey-40,80,38,6); g.fill(skin); g.line([(ex-36,ey-2),(ex+36,ey-2)],'plum',6)
        else: g.rect(ex-21+look[0]*10,ey-9+look[1]*10,42,18,'plum',8)
    if mood=='tired': g.c.new_path(); g.c.arc(0,96,15,pi+.3,tau-.3); g.stroke('plum',7)
    elif mood=='happy': g.c.new_path(); g.c.arc(0,64,20,.3,pi-.3); g.stroke('plum',7)
    g.c.restore()
def heart(g,x,y,r,col):
    c=g.c; c.new_path(); c.move_to(x,y+r*.95); c.curve_to(x-r*1.7,y-.1*r,x-r*.9,y-r*1.25,x,y-r*.45); c.curve_to(x+r*.9,y-r*1.25,x+r*1.7,y-.1*r,x,y+r*.95); c.close_path(); g.fill(col); g.ell(x-r*.5,y-r*.4,r*.2,r*.14,'white',.65,-.6)
# ------------------------------------------------------------ OCTOPUS
@scene('octopus','hearts',sfx=[('pop',.45),('pop',.75),('pop',1.05),('womp',(1,.75))])
def _(g,t,c,T):
    seabg(g,t); st=t>c[1]+.7; octo(g,540,900,1.45,t,xray=ease(t,.2,.6),hearts=[(-1 if st else 1)*max(.01,pop(t,.45)),pop(t,.75),pop(t,1.05)],look=(0,-1))
    g.text('3 HEARTS',540,330,170,'white',out='plum',sc=pop(t,.3) if t>.0 else 0)
    if st: g.tag('STOPPED!',790,560,70,'plum','white',pop(t,c[1]+.7),.08)
@scene('octopus','pump',sfx=[('pop',(0,.1)),('pop',(1,0))])
def _(g,t,c,T):
    g.bg('#17407F','#0E2352'); b=c[1]-.15
    C1,C2,HB=(250,930),(830,930),(540,560); on=ease(t,b,b+.4)
    for i,(hx,hy) in enumerate((C1,C2)):
        sd=-1 if i==0 else 1
        gx=hx+sd*-0; 
        for q in range(7): g.curve((hx-120+q*40,1200),(hx-130+q*40,1270+sin(t*3+q)*10),(hx-110+q*40,1310),(hx-120+q*40,1370),'pink',20)
        g.line([(hx,hy),(hx,1210)],'#3E7FD0',44); g.line([(hx-125,1200),(hx+125,1200)],'#3E7FD0',30)
        g.curve((hx,1210),(hx+sd*170,1100),(hx+sd*150,650),(540,560),'#3E7FD0',36)
        for n in range(5):
            k=(t*.9+n/5)%1; g.circ(hx,lerp(hy,1200,k),12,'sky')
    for n,(ex,ey) in enumerate(((540,180),(180,260),(900,260))):
        g.line([HB,(ex,ey)],'#3E7FD0',36,.35+.65*on)
        for q in range(5):
            k=(t*.9+q/5)%1; g.circ(lerp(540,ex,k),lerp(560,ey,k),13*on,'mint')
    be=lambda p:1+.14*max(0,sin(t*7+p))**3
    heart(g,*C1,105*be(0),'tom'); heart(g,*C2,105*be(0),'tom'); heart(g,*HB,lerp(120,185,on)*be(1.6),'tom')
    g.tag('GILLS',540,1290,66,'pink','plum',pop(t,c[0]+.9)); g.tag('WHOLE BODY',540,790,66,'mint','plum',pop(t,c[1]+.8))
@scene('octopus','swim',sfx=[('whoosh',.05),('womp',(0,1.7)),('thud',(1,.05))])
def _(g,t,c,T):
    seabg(g,t,1); a=c[1]-.1
    if t<a:
        k=t/a; g.c.save(); 
        for i in range(12): y=(i*190+t*1500)%2100-100; g.line([(80+(i*173)%920,y),(80+(i*173)%920,y+140)],'white',7,.3)
        st=t>c[0]+1.7; octo(g,540+sin(t*2)*40,930-60*k,1.12,t,'swim',xray=1,hearts=[-1 if st else 1,1,1],look=(0,-1),mood='happy'); g.c.restore()
        # ecg
        g.rect(110,250,860,190,'deep',34,.88); pts=[]
        for i in range(160):
            tt=t-(159-i)*.012; q=(tt*1.35)%1; live=tt<c[0]+1.7; yv=0
            if live: yv=-60*exp(-((q-.3)/.03)**2)+30*exp(-((q-.38)/.025)**2)
            pts.append((140+i*5,345+yv))
        g.line(pts,'tom' if st else 'mint',9); heart(g,905,300,34,'grey' if st else 'tom')
    else:
        u=t-a; g.ell(540,1420,900,150,'#C79A52'); g.rect(0,1410,W,H,'#C79A52'); octo(g,lerp(250,760,u/(T-a)),lerp(600,1090,eout(u,0,.35)),1.0,t,'crawl',mood='tired',look=(1,0))
        ox=lerp(250,760,u/(T-a))
        for i in range(3): k=(u*.9+i/3)%1; g.ell(ox+150+k*90,900-k*110+i*20,10,16,'sky',1-k)
        g.text('NOPE.',540,400,170,'white',out='plum',sc=pop(u,.25)); g.text('walking it is',540,540,80,'mint',sc=pop(u,1.6),out='plum',ow=.2)
@scene('octopus','blood',sfx=[('pop',(0,.1)),('splash',(1,.1)),('splash',(1,1.4))])
def _(g,t,c,T):
    g.bg('vio','plum'); 
    def tube(x,col,lab,sub,s,fillk):
        if s<=0: return
        g.c.save(); g.c.translate(x,820); g.c.scale(max(s,.001),max(s,.001)); g.rr(-120,-330,240,720,120); g.fill('white',.16); g.c.save(); g.rr(-104,-314,208,688,104); g.c.clip()
        lv=374-560*fillk; pts=[(-110+i*11,lv+sin(t*4+i*.6)*9) for i in range(21)]; g.poly(pts+[(110,400),(-110,400)],col)
        for i in range(9): yy=370-((t*110+i*77)%560)*fillk; g.circ(-70+(i*61)%140,yy,16,'white',.28)
        g.c.restore(); g.rr(-120,-330,240,720,120); g.stroke('white',10); g.text(lab,0,120,130,'white',out='plum'); g.text(sub,0,470,72,'white'); g.c.restore()
    s1=pop(t,c[1]-.1)
    if t<c[1]+.05: 
        k=1-ease(t,c[1]-.3,c[1]); y=780+sin(t*4)*10; q=pop(t,.05)*k
        if q>0: g.c.new_path(); g.c.move_to(540,y-380*q); g.c.curve_to(560*1,y-200*q,540+230*q,y-20*q,540+230*q,y+110*q); g.c.arc(540,y+110*q,230*q,0,pi); g.c.curve_to(540-230*q,y-20*q,520,y-200*q,540,y-380*q); g.fill('#2F6BE8'); g.ell(460,y+90*q,34*q,70*q,'white',.4,.3); g.text('BLUE!',540,y+130,120*q,'white')
    tube(300,'tom','Fe','iron',s1,ease(t,c[1],c[1]+.9)); tube(780,'#2F6BE8','Cu','copper',pop(t,c[1]+1.2),ease(t,c[1]+1.3,c[1]+2.2))
    g.text('US',300,380,96,'white',sc=s1); g.text('OCTOPUS',780,380,96,'white',sc=pop(t,c[1]+1.2))
@scene('octopus','arms',sfx=[('magic',(0,.3)),('ding',(0,2.6)),('pop',(1,.6)),('pop',(1,1.0)),('pop',(1,1.5))])
def _(g,t,c,T):
    g.bg('#132A66','deep'); k=ease(t,c[0]+.4,c[0]+3.2); fl=[-1,1,6,3][(t>c[1]+.6)+(t>c[1]+1.0)+(t>c[1]+1.5)]
    octo(g,540,945,1.3,t*.8,neuro=k,look=(-1,1) if fl==1 else (1,1) if fl==6 else (0,.6),flash=fl)
    if t<c[1]-.1: g.text('2/3',540,310,230,'inn',out='plum',sc=pop(t,.15)); g.text('of its neurons',540,455,80,'white',sc=pop(t,.3))
    g.tag('TOUCH',210,1290,72,'mint','plum',pop(t,c[1]+.6),-.06); g.tag('TASTE',850,1290,72,'pink','plum',pop(t,c[1]+1.0),.06); g.tag('REACT',540,1375,72,'gold','plum',pop(t,c[1]+1.5))
@scene('octopus','alien',tail=.9,sfx=[('whoosh',.1),('boing',(1,.3)),('ding',(1,1.6))])
def _(g,t,c,T):
    g.bg('deep','vio'); g.stars(t,120,seed=3); g.ell(540,1900,1000,420,'#2B1C52'); g.circ(850,330,90,'inn'); g.circ(885,310,80,'deep')
    a=c[1]; k=ease(t,a-.1,a+.6)
    lookb=t>a+1.4
    g.wobbo(400,1240,1.5,0,t,'happy' if not lookb else 'wow',look=(.8,-1) if not lookb else (1,.3),arms=(.3,.95))
    if True: g.line([(560,1290),(600,1500)],'grey',14); g.line([(560,1290),(500,1500)],'grey',14); g.c.save(); g.c.translate(560,1200); g.c.rotate(-.7); g.rect(-120,-34,300,68,'lav',16); g.rect(170,-46,60,92,'white',14); g.c.restore()
    octo(g,lerp(1400,850,k),1010+sin(t*2)*14,.85,t,look=(-1,0),mood='happy')
    if lookb: g.text('Hi.',860,640,130,'white',sc=pop(t,a+1.45),out='plum')
    if t<a: 
        for i,(tx,q) in enumerate((('3 HEARTS',.1),('BLUE BLOOD',.75),('THINKING ARMS',1.3))): g.tag(tx,430,300+i*150,76,['tom','sky','inn'][i],'white' if i==0 else 'plum',pop(t,c[0]+q),(-.04,.03,-.02)[i])
# ------------------------------------------------------------ VENUS
def venus(g,x,y,R,rot=0,face=None,t=0):
    g.glow(x,y,R*1.5,'inn',.35); g.circ(x,y,R,'#F0B24B'); c=g.c; c.save(); c.new_path(); c.arc(x,y,R,0,tau); c.clip()
    for i in range(7):
        yy=y-R+R*2*(i+.5)/7
        for j in range(4):
            ph=((rot/tau+j/4+i*.13)%1); xx=x-R*1.6+ph*R*3.2; g.ell(xx,yy,R*.55,R*.075,'#FFD98A' if i%2 else '#D98A34',.8)
    g.ell(x+R*.55,y+R*.4,R*1.1,R*1.1,'plum',0); c.new_path(); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.arc(x,y,R*1.01,0,tau); c.new_sub_path(); c.arc(x-R*.25,y-R*.2,R*1.06,0,tau); g.fill('plum',.22); c.set_fill_rule(C.FILL_RULE_WINDING); c.restore()
def sun(g,x,y,R,t):
    g.glow(x,y,R*2.3,'gold',.6)
    for i in range(12): a=i*tau/12+t*.3; g.poly([(x+cos(a-.13)*R*1.1,y+sin(a-.13)*R*1.1),(x+cos(a)*R*1.42,y+sin(a)*R*1.42),(x+cos(a+.13)*R*1.1,y+sin(a+.13)*R*1.1)],'gold')
    g.circ(x,y,R,'inn')
@scene('venus','claim',tail=.35,sfx=[('whoosh',.05),('pop',.75),('ding',1.5)])
def _(g,t,c,T):
    g.bg('plum','vio'); g.stars(t,110); s=pop(t,-.1,.5); venus(g,540,900,360*s,-t*.5); g.text('1 DAY',540,330,190,'gold',out='plum',sc=pop(t,.7)); g.text('> 1 YEAR',540,1340-1340+520,150,'white',out='plum',sc=pop(t,1.4))
    g.wobbo(540,900-0+0,1.15,0,t,'wow',look=(0,-1),arms=(.8,.8))
@scene('venus','orbit',sfx=[('tick',(0,.6)),('tick',(1,.4)),('ding',(2,.7)),('womp',(2,2.0))])
def _(g,t,c,T):
    g.bg('deep','plum'); g.stars(t,110,seed=2); x,y=540,745; E=c[2]+1.0; k=cl(t/E) ; days=225*k*1.0
    over=ease(t,E+.8,T-.2)*18; days+=over
    g.ring(x,y,360,'lav',5,.5); sun(g,x,y,120,t)
    a=-pi/2-days/225*tau; 
    g.c.new_path(); g.c.arc_negative(x,y,360,-pi/2,a if days<225 else -pi/2-tau+.001); g.stroke('gold',14)
    vx,vy=x+cos(a)*360,y+sin(a)*360; venus(g,vx,vy,82,0,t=t)
    sp=-pi/2+days/243*tau; g.line([(vx,vy),(vx+cos(sp)*120,vy+sin(sp)*120)],'white',12); g.circ(vx+cos(sp)*120,vy+sin(sp)*120,18,'tom')
    for i,(lab,mx,col) in enumerate((('ONE YEAR',225,'gold'),('ONE SPIN',243,'mint'))):
        s=pop(t,[.2,c[1]][i])
        if s<=0: continue
        yy=1235+i*110; f=min(1,days/mx); g.text(lab,90,yy-2,56,'white',al=0,sc=min(s,1)); g.rect(370,yy-34,620,68,'white',34,.16); g.rect(370,yy-34,max(68,620*f),68,col,34); g.text(f'{int(min(days,mx)+.01)} days',680,yy,46,'plum' if f>.6 else 'white')
    if E<t<E+1.8: g.text('YEAR OVER!',540,215,120,'gold',out='plum',sc=pop(t,E))
@scene('venus','back',sfx=[('whoosh',(0,.1)),('ding',(1,2.6))])
def _(g,t,c,T):
    a=c[1]-.12
    if t<a:
        g.bg('deep','plum'); g.stars(t,110,seed=4); g.globe(540,520,230,t*1.6); venus(g,540,1110,230,-t*2.2)
        for yy,d,cc in((520,1,'white'),(1110,-1,'tom')):
            g.c.save(); g.c.translate(540,yy); g.c.scale(d,1); g.c.scale(1,.3); g.c.new_path(); g.c.arc_negative(0,0,310,pi*.95,pi*.12); g.c.identity_matrix(); g.stroke(cc,18); g.c.restore()
            hx,hy=540+d*310*cos(pi*.12),yy+93*sin(pi*.12); g.poly([(hx+d*34,hy-40),(hx+d*-40,hy-8),(hx+d*22,hy+42)],cc)
        g.text('EARTH',190,300,72,'white'); g.text('VENUS',190,870,72,'gold')
    else:
        u=(t-a)/(T-a); an=pi+u*pi; k=sin(u*pi); g.bg(mix('#8A3B1E','#F0A646',k),mix('#D96A2B','#FFD98A',k)); sun(g,540+cos(an)*400,1230+sin(an)*760,105,t)
        g.rect(0,1230,W,H,'#8E4A25'); g.ell(200,1240,420,70,'#8E4A25'); g.ell(900,1240,380,100,'#8E4A25'); g.rect(0,1420,W,H,'#6B341C')
        g.wobbo(540,1190,1.15,0,t,'wow',look=(cos(an),-.8*k),arms=(.4,.4)); g.tag('WEST',170,1330,70,'white','plum',pop(t,a+.5)); g.tag('EAST',910,1330,70,'white','plum',pop(t,a+2.3))
@scene('venus','jog',sfx=[('step',(0,.3)),('ding',(0,4.4)),('pop',(1,.1))])
def _(g,t,c,T):
    g.bg('#F0A646','#D96A2B'); R=1000; x,y=540,2150
    for i in range(6): g.ell((i*260+t*60)%1500-200,300+(i*97)%420,190,38,'#FFD98A',.55)
    g.circ(x,y,R+12,'#6B341C'); g.circ(x,y,R,'#A85A2C'); rot=-t*.05
    for i in range(40): a=i*tau/40+rot; q=R-60-(i*53%200); g.ell(x+cos(a)*q,y+sin(a)*q,52,22,'#8E4A25',1,a+pi/2)
    ah=t>c[1]-.1; wx=540+60*sin(t)+ (260*ease(t,c[1],T) if ah else 0); wy=y-sqrtR(R,wx-x)-150-abs(sin(t*10))*14
    g.wobbo(wx,wy,1.35,.1,t,'joy' if ah else 'happy',look=(1,0),run=t*10)
    g.text('VENUS SPINS AT',540,330,84,'plum',sc=pop(t,.2)); g.text('6.5 km/h',540,480,190,'white',out='plum',sc=pop(t,c[0]+3.6)); 
    if ah: g.tag('WOBBO: 9 km/h',540,660,76,'mint','plum',pop(t,c[1]+.1),-.03)
def sqrtR(R,d): return math.sqrt(R*R-d*d)
@scene('venus','hot',tail=1.0,sfx=[('womp',(0,.2)),('sizzle',(1,.2)),('ding',(1,1.3))])
def _(g,t,c,T):
    k=ease(t,c[1],c[1]+1.6); g.bg(mix('#D96A2B','tom',k),mix('#8E4A25','#7A1C22',k))
    for i in range(7): g.line([(120+i*140+sin(yy*.02+t*4+i)*18,yy) for yy in range(250,1350,40)],'inn',10,.18*k+.05)
    g.rect(0,1330,W,H,'#4A1A1E'); m=ease(t,c[1]+1.7,T-.4)
    # lead block melting
    g.ell(300,1335,170+170*m,26+14*m,'grey',m); hgt=250*(1-m*.86); g.rect(180-30*m,1335-hgt,240+60*m,hgt,'grey',20+50*m); 
    if m<.6: g.text('LEAD',300,1335-hgt/2,76*(1-.3*m),'white',sc=1); 
    g.rect(860,420,110,700,'white',55); g.circ(915,1150,100,'white'); g.circ(915,1150,72,'tom'); g.rect(888,1090-600*k,54,640*k,'tom',27)
    g.text(f'{int(20+445*k)} °C',480,400,180,'white',out='plum',sc=pop(t,c[1]-.05))
    g.wobbo(620,1180+30*k,1.25,.05*sin(t*30)*k,t,'worry' if t<c[1]+.6 else 'dizzy',look=(1,-.5),arms=(.1,.1),sq=.12*k)
    for i in range(4): q=(t*1.2+i/4)%1; g.ell(520+i*66,1080+q*120,9,15,'sky',(1-q)*k)
# ------------------------------------------------------------ BERRY
def banana(g,x,y,s,rot=0):
    c=g.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(s,.001),max(s,.001)); c.new_path(); c.move_to(-190,-90); c.curve_to(-150,120,90,190,210,20); c.curve_to(222,0,205,-22,185,-8); c.curve_to(80,60,-70,20,-140,-110); c.curve_to(-155,-140,-198,-125,-190,-90); c.close_path(); g.fill('#FFD43B')
    c.new_path(); c.move_to(-165,-90); c.curve_to(-110,70,80,125,195,8); g.stroke('#E5A91E',9); g.rect(-190,-150,34,50,'brown',10); g.circ(203,4,15,'brown'); c.restore()
def straw(g,x,y,s,rot=0,cutk=0,seeds=1):
    c=g.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(s,.001),max(s,.001))
    def sh(m=1): c.new_path(); c.move_to(0,190*m); c.curve_to(-90*m,150*m,-190*m,0,-165*m,-90*m); c.curve_to(-140*m,-165*m,-50*m,-150*m,0,-130*m); c.curve_to(50*m,-150*m,140*m,-165*m,165*m,-90*m); c.curve_to(190*m,0,90*m,150*m,0,190*m); c.close_path()
    sh(); g.fill('#EF3B45'); 
    if cutk>0: sh(.86); g.fill('#FF9AA0',cutk); sh(.45); g.fill('#FFE3E0',cutk)
    r=0
    for row in range(6):
        yy=-95+row*48; wd=[140,150,132,104,68,28][row]; n=[5,6,5,4,3,1][row]
        for i in range(n):
            xx=0 if n==1 else -wd+2*wd*i/(n-1)
            if cutk<.5 or abs(xx)>wd*.95: g.ell(xx,yy,8,13,'#FFE17A',seeds)
    for i in range(5): a=-pi/2+(i-2)*.62; g.ell(cos(a)*70,-140+sin(a)*20+10,58,20,'#3FAE5A',1,a)
    g.line([(0,-140),(10,-205)],'#3FAE5A',14); c.restore()
def tomato(g,x,y,s):
    g.ell(x,y,170*s,145*s,'#EE4A33'); g.ell(x-70*s,y-50*s,40*s,24*s,'white',.4,-.6)
    for i in range(5): a=-pi/2+(i-2)*.7; g.ell(x+cos(a)*50*s,y-125*s+sin(a)*14*s+8*s,46*s,14*s,'#3FAE5A',1,a)
def melon(g,x,y,s):
    c=g.c; c.save(); c.translate(x,y); c.scale(max(s,.001),max(s,.001)); g.ell(0,0,230,165,'#2F8F4E'); c.new_path(); c.save(); c.scale(230,165); c.arc(0,0,1,0,tau); c.restore(); c.clip()
    for i in(-2,-1,0,1,2): g.ell(i*92,0,17,190,'#1E6B3A',1,-i*.12)
    c.restore(); g.ell(x-90*s,y-85*s,60*s,24*s,'white',.25,-.4)
def stamp(g,t,at,ok,x,y,big=1,txt=None):
    k=cl((t-at)/.16)
    if k<=0: return
    s=lerp(2.4,1,k)*big; txt=txt or('BERRY' if ok else 'NOPE'); col='#1E9E57' if ok else 'tom'
    g.c.save(); g.c.translate(x,y); g.c.rotate(-.16); g.c.scale(max(s,.001),max(s,.001)); w=g.tw(txt,120)+80; g.rect(-w/2,-90,w,180,'white',26,k); g.rr(-w/2+12,-78,w-24,156,20); g.stroke(col,10,k); g.text(txt,0,2,120,col,a=k); g.c.restore()
def spot(g,t,a,b): 
    g.bg(a,b)
    for i in range(18): q=i*tau/18+t*.15; g.poly([(540,850),(540+cos(q)*1500,850+sin(q)*1500),(540+cos(q+.17)*1500,850+sin(q+.17)*1500)],'white',.12)
@scene('berry','claim',tail=.3,sfx=[('pop',.05),('stamp',(0,.75)),('pop',(1,-.05)),('stamp',(1,.75))])
def _(g,t,c,T):
    spot(g,t,'#36C2A8','#1C8F86'); b=c[1]-.1; s=pop(t,-.12)
    if t<b: banana(g,540,820+sin(t*3)*10,2.1*s,-.05); stamp(g,t,c[0]+.72,1,560,1150)
    else: straw(g,540,830+sin(t*3)*10,2.0*pop(t,b),.08); stamp(g,t,c[1]+.72,0,560,1150)
@scene('berry','rule',sfx=[('pop',(0,.9)),('pop',(0,2.0)),('ding',(0,3.9))])
def _(g,t,c,T):
    g.bg('#FFE9A8','#FFC84D'); k=ease(t,c[0]+3.1,c[0]+3.7); x,y=540,760
    if k<1:
        a=1-k; g.line([(x,y+100),(x,1300)],'#3FAE5A',26); g.ell(x+95,1180,100,34,'#3FAE5A',1,-.4)
        for i in range(6): q=i*tau/6+sin(t)*.05; g.ell(x+cos(q)*190*a,y+sin(q)*190*a,150*a,86*a,'white',1,q)
        g.circ(x,y,100*a,'gold')
        s=pop(t,c[0]+1.9)*a; g.ell(x,y+10,52*s,72*s,'#3FAE5A'); g.line([(x,y-60*s),(x,y-110*s)],'#3FAE5A',14,min(1,s)); 
        if s>.5: g.line([(x+60,y),(820,600)],'plum',7); g.tag('ONE OVARY',800,560,60,'plum','white',s)
        g.tag('ONE FLOWER',290,420,60,'plum','white',pop(t,c[0]+2.6)*a,-.04)
    if k>0:
        R=290*k; g.circ(x,y,R*1.06,'#7B3FA0'); g.circ(x,y,R*.93,'#B884D6')
        for i in range(7): q=i*tau/7+.3; g.ell(x+cos(q)*R*.48,y+sin(q)*R*.48,R*.13,R*.075,'#FFF1C9',1,q)
        g.tag('SEEDS INSIDE',540,1210,76,'plum','white',pop(t,c[0]+3.9),.03)
@scene('berry','test',sfx=[('stamp',(0,.6)),('stamp',(1,.6)),('stamp',(2,1.6)),('stamp',(3,.72))])
def _(g,t,c,T):
    i=sum(t>=x-.12 for x in c)-1; i=max(0,i); spot(g,t,['#36C2A8','#FFB627','#58B9F7','#5B3AA8'][i],['#1C8F86','#F48A1D','#2C6FC0','#24123F'][i]); a=c[i]-.12; s=pop(t,a,.35); y=800
    if i==0: banana(g,540,y,2.1*s,-.05); stamp(g,t,c[0]+.58,1,540,1150)
    elif i==1: tomato(g,540,y,1.9*s); stamp(g,t,c[1]+.58,1,540,1150)
    elif i==2: melon(g,540,y,1.85*s); stamp(g,t,c[2]+1.55,1,540,1150)
    else: straw(g,540,y,2.0*s,.05*sin(t*30)*(t<c[3]+.7)); stamp(g,t,c[3]+.7,0,540,1150)
    g.wobbo(890,420,.95,0,t,'joy' if i<3 else 'worry',look=(-1,.7),arms=(.8,.8) if i<3 else (.1,.1)); g.text('BERRY OR NOT?',430,300,84,'white',out='plum')
@scene('berry','straw',sfx=[('slice',(0,.4)),('pop',(0,2.3)),('whoosh',(1,-.1)),('pop',(1,2.0)),('ding',(1,3.6))])
def _(g,t,c,T):
    a=c[1]-.15; z=ease(t,a,a+.7)
    g.bg('#58B9F7','#2C6FC0'); 
    if z<1:
        k=ease(t,c[0]+.5,c[0]+.9); g.c.save(); g.c.translate(540,820); g.c.scale(1+2.2*z,1+2.2*z); g.c.translate(-540,-820); straw(g,540,820,2.3,0,k); 
        if k<1 and k>0: g.line([(540,320),(540,320+1000*k)],'white',12)
        g.c.restore(); g.tag('NOT THE FRUIT',540,400,76,'plum','white',pop(t,c[0]+.9)*(1-z),-.04); g.tag('SWOLLEN FLOWER BASE',540,1310,64,'pink','plum',pop(t,c[0]+2.3)*(1-z),.02)
    if z>0:
        g.c.save(); g.c.new_path(); g.c.arc(540,800,430*z,0,tau); g.c.clip(); g.bg('#EF3B45'); 
        for dx,dy in((-330,-260),(330,-280),(-350,250),(340,270)): g.ell(540+dx,800+dy,74,110,'#C92A36'); g.ell(540+dx,800+dy,58,92,'#FFE17A')
        s=1; g.ell(540,800,170,245,'#C92A36'); g.ell(540,800,140,212,'#FFE17A'); g.ell(500,730,26,70,'white',.5,.2); g.curve((540,600),(560,520),(610,500),(640,460),'#D9A93A',12)
        o=ease(t,c[1]+3.2,c[1]+3.7); g.ell(540,830,86*o,130*o,'#B07A2B'); g.ell(540,830,62*o,104*o,'#FFF1C9'); g.c.restore(); g.ring(540,800,430*z,'white',22)
        g.tag('A WHOLE FRUIT',540,310,80,'gold','plum',pop(t,c[1]+2.0),-.03); g.tag('SEED INSIDE',540,1300,72,'white','plum',pop(t,c[1]+3.6),.03)
@scene('berry','end',tail=1.0,sfx=[('magic',(0,.5)),('ding',(0,1.7)),('boing',(1,-.05))])
def _(g,t,c,T):
    spot(g,t,'#FF8FA8','#F4503F'); b=c[1]-.15; k=ease(t,b,b+.3); r=random.Random(3); n=int(200*ease(t,c[0]+.4,c[0]+2.0))
    if k<1:
        yy=860
        for i in range(n):
            a=i*2.39996; q=30+19*math.sqrt(i)*1.42; g.ell(540+cos(a+t*.12)*q,yy+sin(a+t*.12)*q*1.05,13,19,'#FFE17A',1-k,a); 
        straw(g,540,yy,.62*(1-k)+.001,0,0,1); g.text(f'{n} fruits',540,350,170,'white',out='plum',sc=pop(t,c[0]+.3)*(1-k)+.0001)
    if k>0:
        g.c.save(); g.c.translate(0,900*(1-k)); g.rect(0,1330,W,H,'#8A4B2F'); g.rect(0,1330,W,26,'#A9623F'); g.wobbo(540,1080,2.0,0,t,'joy',arms=(.7,.95)); g.rect(250,1250,580,95,'white',46); g.ell(540,1252,290,44,'ice')
        for i in range(5): straw(g,330+i*105,1225-(i%2)*24,.33,(i-2)*.2)
        g.text('BON APPETIT!',540,480,140,'white',out='plum',sc=pop(t,c[1]+.1)); g.c.restore()
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='sheet':
        T=[]
        for n,f,d,cu in SC:
            if len(a)>1 and not any(n.startswith(z) for z in a[1:]): continue
            for q in(.22,.5,.72,.95): T.append(cv2.resize(render(n,f,d,W,H,d*q),(270,480),interpolation=cv2.INTER_AREA))
        while len(T)%8: T.append(T[0]*0)
        cv2.imwrite('ss.jpg',np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)])[:,:,::-1])
    else:
        for n,f,d,cu in SC:
            if not a or n in a: render(n,f,d,W,H); print(n,round(d,2),flush=True)
