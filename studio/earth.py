from eng import *
V='earth'; W,H=1920,1080
SIM=np.array(json.load(open('sim.json')))
def sim(sec):  # -> (pos -1 top .. +1 bottom, km/h)
    T=SIM[-1,0]; q=sec if sec<=T else 2*T-sec; q=max(q,0)
    r=np.interp(q,SIM[:,0],SIM[:,1])/6371; v=np.interp(q,SIM[:,0],SIM[:,2]); return (-r if sec<=T else r),v
fmt=lambda v:f'{int(v):,}'.replace(',',' ')
SC=[];SFX={}
def scene(name,dur=None,tail=.45,sfx=()):
    def d(f):
        if dur: cu,T=[],dur
        else: cu,T=timing(V,name,tail=tail)
        SC.append((name,lambda g,t,f=f,cu=cu,T=T:f(g,t,cu,T),T,cu)); SFX[name]=[(n,(cu[k[0]]+k[1]) if isinstance(k,tuple) else k) for n,k in sfx]; return f
    return d
GAP[(V,'hook',1)]=.35; GAP[(V,'fall',1)]=.5; GAP[(V,'fall',2)]=.3; GAP[(V,'forever',1)]=.4; GAP[(V,'twist',3)]=.5
def wipe(g,t,T,h='deep'):
    pass
@scene('hook',tail=.9,sfx=[('whoosh',1.6),('boing',(1,-.05)),('fallw',(1,.45))])
def _(g,t,c,T):
    g.bg('vio','plum'); g.stars(t); k=ease(t,1.3,2.5); z=1+.05*t/T; x,y,R=960,700,360*z
    g.globe(x,y,R,-.3+t*.12)
    if k>0:
        g.c.save(); g.c.rectangle(0,y-R*1.2,W,R*2.4*k); g.c.clip(); g.cut(x,y,R,t,1,.16); g.c.restore()
        if k<1: g.line([(x-R*1.15,y-R*1.2+R*2.4*k),(x+R*1.15,y-R*1.2+R*2.4*k)],'gold',10)
    j=t-c[1]; top=y-R-150*.8
    if j<0: g.wobbo(x-175*(1-ease(t,2.1,2.9))*1.0,top+18*(1-ease(t,2.1,2.9)),.95,-.2*(1-ease(t,2.1,2.9)),t,'happy' if t<2 else 'wow',look=(.7,1),arms=(.3,.2+.6*(t>.4)*(t<1.6)))
    else:
        yy=top-520*j+1500*j*j if j>.0 else top
        g.c.save(); g.c.rectangle(0,0,W,H); g.c.clip()
        s=.95 if yy<top+60 else max(.28,.95-(yy-top-60)/500)
        g.wobbo(x,yy,s,0,t,'joy' if j<.35 else 'scared',look=(0,1),arms=(1,1),wind=cl(j*3)); g.c.restore()
@scene('title',dur=2.5,sfx=[('pop',.1),('pop',.35),('ding',.75)])
def _(g,t,c,T):
    g.bg('gold','org')
    for i in range(24): 
        a=i*tau/24+t*.15; g.poly([(960,560),(960+cos(a)*1400,560+sin(a)*1400),(960+cos(a+.13)*1400,560+sin(a+.13)*1400)],'white',.13)
    g.text('A HOLE',960,170,200,'white',sc=pop(t,.08),rot=-.04,out='plum'); g.text('THROUGH THE EARTH',960,365,165,'white',sc=pop(t,.33),rot=-.04,out='plum')
    q=pop(t,.7); g.cut(960,1150,340*min(1,.6+.4*q),t,1,.2); g.wobbo(960,1150-340-105,.9*max(q,.01),0,t,'joy',arms=(1,1))
@scene('kola',sfx=[('drill',(1,1.4)),('whoosh',(2,.1)),('pop',(3,0)),('whoosh',(4,-.1)),('sizzle',(4,2.2))])
def _(g,t,c,T):
    m1=ease(t,c[2]-.1,c[2]+.7); m2=ease(t,c[4]-.35,c[4]+.25)
    if m1<1 or m2>0:   # rig view
        ox=-W*m1 if m2<=0 else W*(1-m2)
        close=m2>0
        d=ease(t,c[1]+.6,c[1]+5) if not close else 1
        g.c.save(); g.c.translate(ox,0); g.bg('sky','ice'); 
        g.rect(0,360,W,H,'brown'); g.rect(0,480,W,H,'#6A3C33'); g.rect(0,640,W,H,'mant2'); g.rect(0,840,W,H,'mant'); g.rect(0,352,W,22,'white')
        r=random.Random(2)
        for i in range(70): g.ell(r.random()*W,420+r.random()*650,14+22*r.random(),8+9*r.random(),'deep',.16)
        x=700
        g.poly([(x-95,360),(x-26,70),(x+26,70),(x+95,360)],'plum'); 
        for q in range(4): g.line([(x-80+q*17,310-q*70),(x+80-q*17,310-q*70)],'gold',9)
        g.rect(x-150,300,300,56,'tom',10); g.text('KOLA',x,328,38)
        L=600*d; sh=sin(t*60)*2*(0<d<1); g.rect(x-13+sh,358,26,L,'deep'); g.rect(x-7+sh,358,14,L,'grey')
        g.poly([(x-22+sh,350+L),(x+22+sh,350+L),(x+sh,392+L)],'gold')
        if not close:
            g.arrow(x+130,370,x+130,392+max(L,40),'white',9); g.text(f'{12.262*d:.1f} km'.replace('.0 km',' km') if d<1 else '12 km',x+170,370+max(L,40)/2,130,'white',al=0,out='plum')
            g.wobbo(330,238,.95,0,t,'wow' if t<c[1]+2 else 'happy',look=(.8,.6),arms=(.2,.7))
        else:
            hh=eout(t,c[4]+.4,c[4]+3.3); g.glow(x,960,340,'inn',.9*hh); 
            g.rect(1290,150,110,660,'white',55); g.circ(1345,850,100,'white'); g.circ(1345,850,72,'tom'); g.rect(1318,780-560*hh,54,620*hh,'tom',27)
            g.text(f'{int(180*hh)} °C',1450,300,140,'white',al=0,out='plum'); 
            if t>c[4]+2.2: g.tag('TOO HOT. STOP!',1660,470,58,'tom','white',pop(t,c[4]+2.4),-.05)
            g.wobbo(330,238,.95,0,t,'worry',look=(.8,.6),arms=(.3,.3))
        g.c.restore()
    if m1>0 and m2<1:
        g.c.save(); g.c.rectangle(W*(1-m1) if m2<=0 else 0,0,W if m2<=0 else W*(1-m2),H); g.c.clip(); g.bg('vio','plum'); g.stars(t,seed=4)
        x,y,R=960,2080,1850; k=ease(t,c[2]+.8,c[2]+3.4)
        x,y,R=700,600,430; g.cut(x,y,R,t,0); 
        g.line([(x,y-R),(x,y-R+R*k)],'white',10); g.circ(x,y-R+R*k,17,'gold'); 
        g.text(f'{fmt(6371*k)} km',1210,480,150,'white',al=0); g.text('to the centre',1210,590,64,'lav',al=0)
        s=pop(t,c[2]+.4); g.circ(x,y-R,15*s,'mint'); g.line([(x+18,y-R-8),(1190,250)],'mint',6,s if s<1 else 1); g.text('12 km',1210,235,90,'mint',al=0,sc=s)
        if t>c[3]-.1: g.tag('ONLY 0.2% OF THE WAY',1500,780,62,'gold','plum',pop(t,c[3]),-.03)
        g.c.restore()
@scene('cheat',tail=.7,sfx=[('magic',(1,0)),('pop',(1,1.0)),('pop',(1,2.1)),('boing',(2,-.1)),('ding',(2,.3))])
def _(g,t,c,T):
    g.bg('vio','plum'); g.stars(t,seed=6); x,y,R=960,560,420; k=ease(t,c[1]-.1,c[1]+.9)
    g.c.save(); sh=ease(t,c[2]-.3,c[2]+.3); g.c.translate(-330*sh,0)
    g.cut(x,y,R,t,k,.09,'plum',glowk=.95)
    r=random.Random(3)
    for i in range(40):
        ph=(t*.8+r.random())%1; yy=y-R+r.random()*2*R; 
        if (yy-y+R)/(2*R)<k: g.circ(x+(r.random()-.5)*150*(.4+ph),yy,9*(1-ph)*r.random()+2,'mint',1-ph)
    if k<1 and k>0: g.glow(x,y-R+2*R*k,150,'mint',.9)
    g.tag("CAN'T MELT",x-520+230*sh*0,400,64,'mint','plum',pop(t,c[1]+1.0)*(1-sh),-.05); g.tag("CAN'T COLLAPSE",x+560,640,64,'mint','plum',pop(t,c[1]+2.1)*(1-sh),.04); g.c.restore()
    j=t-c[2]+.3
    if j>0:
        yy=lerp(1300,560,eout(j,0,.45))+ (sin(cl((j-.45)/.3)*pi)*-26); g.wobbo(1390,yy,2.6,0,t,'joy' if t<c[2]+1.0 else 'worry',look=(-.4,0),arms=(.2,.55+.35*sin(t*9)*(t<c[2]+1.2)),sq=.09*sin(cl((j-.4)/.25)*pi))
        g.tag('WOBBO',1390,960,90,'white','plum',pop(t,c[2]+.25),-.03)
def tunnel(g,off,cA='mant2',cB='mant',bgc='deep',x0=560,x1=1360):
    g.bg(bgc); g.rock(-10,x0,off,cA,cB,seed=3,side=1); g.rock(x1,W+10,off,cA,cB,seed=8,side=-1)
@scene('air',sfx=[('pop',(0,0)),('ding',(1,2.0)),('thud',(2,2.9)),('suck',(3,.1)),('pop',(3,1.6))])
def _(g,t,c,T):
    # speed profile
    sp=lambda u: ease(u,.0,c[1]+1.6)*(1-ease(u,c[2]+.2,c[2]+3.0))
    off=sum(sp(i/30) for i in range(int(t*30)+1))/30*1700
    tunnel(g,off); den=ease(t,c[2],c[2]+2.8)*(1-ease(t,c[3]+.1,c[3]+1.3)); base=.18*(1-ease(t,c[3]+.1,c[3]+1.3)); r=random.Random(9)
    suck=ein(t,c[3]+.1,c[3]+1.3)
    g.rect(585,0,750,H,'sky',0,.45*den)
    for i in range(420):
        a,b,q=r.random(),r.random(),r.random()
        if q<base+den*.82: g.circ(600+a*720+sin(t*2+i)*5,((b*1200-off*.9)%1200)-60-suck*1300,7+9*r.random(),'sky',.75)
    v=sp(t)
    if v>.1:
        for i in range(16): X=600+(i*137%720); Y=(i*331-off*2.2)%1500-250; g.line([(X,Y),(X,Y+170*v)],'white',5,.35*v)
    stopd=t>c[2]+2.9
    m='scared' if t<c[2]+1 else 'worry' if not stopd else 'dizzy' if t<c[3] else 'happy' if t<c[3]+1.5 else 'joy'
    hy=560+sin(t*2.2)*12; g.wobbo(960,hy,1.65,.12*sin(t*3)*v,t,m,look=(0,.8),arms=(1*v+.4,1*v+.4) if v>.15 else (.35,.35 if t<c[3]+1.5 else .9),wind=v,helmet=pop(t,c[3]+1.55),sq=.12*max(0,1-abs(t-c[2]-3)/.25))
    g.tag('PROBLEM 1: AIR',310,120,56,'gold','plum',pop(t,c[0]))
    if t<c[3]: 
        g.rect(1420,90,440,190,'plum',36,.92); g.text(fmt(200*v if v<.995 else 200),1640,165,120,'white' if v<.97 else 'gold'); g.text('km/h',1640,245,46,'lav')
    if stopd and t<c[3]: g.tag('STUCK.',1640,400,90,'tom','white',pop(t,c[2]+2.9),.05)
    if t>c[3]+1.4: g.tag('NO AIR, NO DRAG',1630,170,54,'mint','plum',pop(t,c[3]+1.6))
@scene('spin',sfx=[('pop',(0,0)),('whoosh',(1,0)),('bonk',(2,2.15)),('whoosh',(3,-.1)),('ding',(3,1.9))])
def _(g,t,c,T):
    a1=ease(t,c[2]-.35,c[2]+.15); a2=ease(t,c[3]-.3,c[3]+.2)
    if a1<1:  # seen from above the north pole
        g.bg('vio','plum'); g.stars(t,seed=12); x,y,R=800,570,430; g.circ(x,y,R*1.05,'sky',.25); g.circ(x,y,R,'sea')
        g.circ(x,y,R*.93,'mant2'); g.circ(x,y,R*.8,'mant'); g.circ(x,y,R*.55,'outc'); g.circ(x,y,R*.22,'inn')
        for i in range(7): b=i*tau/7-t*.5; g.c.new_path(); g.c.arc(x,y,R*.965,b,b+.42); g.c.set_line_cap(C.LINE_CAP_BUTT); g.col('land'); g.c.set_line_width(R*.07); g.c.stroke()
        for i,(q,w) in enumerate(((.965,20),(.68,15),(.39,10))):
            if t>c[1]-.3+(i>0)*4.6+i*.25:
                for n in range(3):
                    b=n*tau/3-t*.5*1-.35*i; ln=.62
                    g.c.new_path(); g.c.arc_negative(x,y,R*q,b,b-ln); g.stroke('white',w,.95); e=b-ln; ex,ey=x+cos(e)*R*q,y+sin(e)*R*q; d=e-pi/2; z=w*2.3
                    g.poly([(ex+cos(d)*z,ey+sin(d)*z),(ex+cos(e)*z*.85,ey+sin(e)*z*.85),(ex-cos(e)*z*.85,ey-sin(e)*z*.85)],'white')
        g.tag('PROBLEM 2: THE SPIN',360,90,56,'gold','plum',pop(t,c[0]))
        s=pop(t,c[1]+1.9); g.text('1 670 km/h',1310,330,104,'white',al=0,sc=s); g.text('at the surface',1335,425,54,'lav',al=0,sc=s)
        s=pop(t,c[1]+5.4); g.text('slower',1330,600,96,'inn',al=0,sc=s); g.text('deeper down',1335,685,54,'lav',al=0,sc=s)
    if a1>0 and a2<1:
        g.c.save(); g.c.rectangle(0,H*(1-a1),W,H); g.c.clip(); j=t-c[2]; hit=2.15; off=(min(j,hit)+.35)*1500
        tunnel(g,off,'mant2','mant',x0=520,x1=1400); k=ein(j,.1,hit); x=lerp(1080,680,k); m='worry' if j<1.3 else 'scared'
        if j>hit: m='dizzy'; x=684+30*ease(j,hit,hit+.3)
        for i in range(12):
            if j<hit: X=560+(i*137%800); Y=(i*331-off*2)%1500-250; g.line([(X,Y),(X,Y+190)],'white',5,.3)
        g.wobbo(x,560,1.5,-.25*k,t,m,look=(-1,.2),arms=(1,1),wind=1 if j<hit else 0,helmet=1,sq=-.2*max(0,1-abs(j-hit)/.16))
        if j<hit: g.arrow(x-150,560,x-150-60-90*k,560,'gold',16)
        else:
            q=pop(t,c[2]+hit,.3); pts=[(560+cos(i*pi/8)*(190 if i%2 else 100)*q,540+sin(i*pi/8)*(190 if i%2 else 100)*q) for i in range(16)]; 
            if j<hit+.9: g.poly(pts,'gold'); g.text('BONK!',560,540,76,'plum',sc=q,rot=-.1)
        g.c.restore()
    if a2>0:
        g.c.save(); g.c.rectangle(0,0,W,H*a2); g.c.clip(); g.bg('vio','plum'); g.stars(t,seed=5); x,y,R=800,560,390; k=ease(t,c[3]+.9,c[3]+2.2)
        g.c.save(); g.c.translate(x,y); g.c.rotate(.41); g.line([(0,-R*1.3),(0,R*1.3)],'white',8,.7); g.cut(0,0,R,t,k,.1,'plum',glowk=.95)
        g.c.save(); g.c.translate(0,-R*1.2); g.c.scale(1,.32); g.c.new_path(); q=-t*2.5; g.c.arc(0,0,95,q,q+4.6); g.c.restore(); g.stroke('gold',13); g.c.restore()
        g.text('POLE TO POLE',1290,470,92,'white',al=0,sc=pop(t,c[3]+1.1)); g.text('no sideways push',1295,565,56,'mint',al=0,sc=pop(t,c[3]+2.2)); g.c.restore()
def hud(g,sec,v,y=90,a=1):
    g.rect(60,y-40,430,330,'plum',36,.92); g.text(f'{int(sec//60):02d}:{int(sec%60):02d}',275,y+45,130,'white'); g.text('minutes',275,y+118,40,'lav'); g.text(fmt(v),275,y+190,92,'gold'); g.text('km/h',275,y+250,40,'lav')
def mini(g,p,t,x=1690,y=860,R=165): g.circ(x,y,R*1.18,'plum',.92); g.cut(x,y,R,t,1,.1); g.circ(x,y+p*R*.95,17,'white'); g.circ(x,y+p*R*.95,11,'gold')
LAY=[(0,'brown','#6A3C33'),(.055,'mant2','mant'),(.14,'mant','mant2'),(.454,'outc','org'),(.81,'inn','gold')]
def layer(dep):
    for i in range(len(LAY)-1,-1,-1):
        if dep>=LAY[i][0]:
            if i and dep<LAY[i][0]+.03: k=(dep-LAY[i][0])/.03; return mix(LAY[i-1][1],LAY[i][1],k),mix(LAY[i-1][2],LAY[i][2],k)
            return LAY[i][1:]
@scene('fall',tail=.35,sfx=[('boing',(0,.1)),('fallw',(0,.6)),('ding',(1,2.5)),('riser',(2,1.2))])
def _(g,t,c,T):
    j=t-c[0]; cutt=c[1]-.35
    if t<cutt:
        g.bg('sky','ice'); g.circ(1580,210,90,'#FFF3B8'); g.rect(0,760,W,H,'white'); g.ell(960,770,1300,60,'white'); g.rect(790,772,340,H,'plum'); g.ell(960,772,170,34,'plum'); g.rect(775,800,15,H,'mint'); g.rect(1130,800,15,H,'mint')
        g.line([(1330,770),(1330,480)],'brown',16); g.rect(1220,440,250,96,'gold',14); g.text('NORTH POLE',1345,488,42,'plum')
        if j<.1: x,y,r=650,640,0; m='worry' if t<.25 else 'joy'; sq=.18*ease(j,-.3,.1)
        else: u=j-.1; x=650+310*cl(u/.5); y=640-1050*u+2300*u*u; m='joy' if u<.45 else 'scared'; sq=-.08
        g.wobbo(x,y,1.1,0,t,m,look=(.8,.6),arms=(1,1) if j>.1 else (.2,.2),helmet=1,wind=cl(j*2),sq=sq)
        g.rect(0,1010,0,0,'white'); return
    # time mapping
    A,B=c[1]+2.6,c[2]+3.9
    sec=60*ease(t,cutt,A) if t<A else 60+ (1145.5-60)*ein(t,A,B)**.75 if t<B else 1145.5
    sec=min(sec,1145.3); p,v=sim(sec); dep=1+p; cA,cB=layer(dep); vis=lambda u:700+3600*ease(u,cutt,B)
    off=(t-cutt)*900+1100*(t-cutt)**1.6; q=cl((t-cutt)/(B-cutt))
    tunnel(g,off,cA,cB)
    if dep>.45: g.rect(0,0,W,H,'gold',0,.12)
    for i in range(26): X=600+(i*137%740); L=150+420*q; Y=(i*331-off*2.2)%(H+2*L)-L; g.line([(X,Y),(X,Y+L)],'white',5,.4)
    sh=q*9; g.wobbo(960+sin(t*47)*sh,540+cos(t*53)*sh,1.6,.1*sin(t*3),t,'wow' if t<A else 'scared',look=(0,1),arms=(1,1),wind=1,helmet=1)
    hud(g,sec,v); mini(g,p,t)
    if A-.1<t<c[2]: g.tag('FASTER THAN A JET',1630,140,56,'gold','plum',pop(t,A-.1),.03)
    if t>B: g.tag('THE CENTRE!',1640,140,70,'inn','plum',pop(t,B),.03)
@scene('centre',sfx=[('magic',(0,0)),('ding',(0,1.5)),('whoosh',(1,.2)),('whoosh',(2,1.0))])
def _(g,t,c,T):
    g.bg('inn','outc'); g.glow(960,540,1000,'white',.6); r=random.Random(4)
    for i in range(30): g.ell(r.random()*W,(r.random()*H),40+70*r.random(),18+30*r.random(),'outc',.22,r.random()*3)
    k=ease(t,c[1],c[1]+.6)*(1-ease(t,c[2]-.1,c[2]+.4)); go=ein(t,c[2]+.7,c[2]+2.0)
    for i in range(8):
        a=i*tau/8; L=70*sin(t*4)*.3; r0,r1=290,lerp(290,440+L,k)
        if k>.05: g.arrow(960+cos(a)*r0*1.1,540+sin(a)*r0,960+cos(a)*r1*1.15,540+sin(a)*r1*1.0,'tom',24,k)
    X,Y=960+sin(t*.9)*22,540+sin(t*1.3)*20+go*1100
    if go>0:
        for i in range(10): xx=860+i*22; g.line([(xx,Y-150),(xx,Y-150-600*go)],'white',8,.6)
    g.wobbo(X,Y,1.7,lerp(sin(t*.7)*.9-.2,0,ease(t,c[2]-.2,c[2]+.4)),t,'wow' if t<c[0]+1.6 else 'joy' if t<c[2]+.4 else 'scared',look=(0,1) if t>c[2] else (0,0),arms=(.7+.2*sin(t*2),.7-.2*sin(t*2)) if go==0 else (1,1),helmet=1,wind=cl(go*4))
    if t<c[1]+.1: g.tag('YOUR WEIGHT: 0 KG',960,960,88,'plum','white',pop(t,c[0]+1.5))
    elif t<c[2]-.2: g.tag('PULL FROM EVERY SIDE = NO PULL',960,1010,62,'plum','white',pop(t,c[1]+1.9))
    else: g.tag('35 000 KM/H',400,150,88,'plum','gold',pop(t,c[2]+.2),-.04)
@scene('rise',tail=.8,sfx=[('whoosh',.1),('tick',(1,.5)),('ding',(1,4.7))])
def _(g,t,c,T):
    g.bg('vio','plum'); g.stars(t,seed=7); x,y,R=1060,545,455; g.cut(x,y,R,t,1,.1)
    k=cl((t-.1)/(c[1]+4.6-.1)); sec=1145.5+1145.5*k**.8; p,v=sim(sec)
    yy=y+p*(R-30); g.arrow(x+125,yy-10,x+125,yy-10-(70+110*min(1,p*1.6))*ease(t,c[0]+1.2,c[0]+1.7),'white',17); 
    if t>c[0]+1.5: g.text('gravity',x+170,yy-70,58,'white',al=0,out='plum')
    for i in range(3): g.circ(x,yy-40-i*34*(v/35000),11-3*i,'gold',.6*(v/35000))
    g.wobbo(x,yy,.42,pi,t,'scared' if p<.8 else 'wow',arms=(1,1),helmet=1,wind=0)
    hud(g,min(sec,2290.9),v if k<1 else 0,y=420)
    if k>=1: g.tag('38 MINUTES!',1650,930,72,'mint','plum',pop(t,c[1]+4.6),-.04)
@scene('forever',tail=1.0,sfx=[('pop',(0,-.1)),('fallw',(1,.1)),('whoosh',(2,-.1))])
def _(g,t,c,T):
    a=ease(t,c[2]-.4,c[2]+.1)
    if a<1:
        g.bg('sky','ice'); g.circ(340,200,80,'#FFF3B8'); g.rect(0,700,W,H,'white'); g.poly([(0,700),(300,560),(560,700)],'ice'); g.poly([(1300,700),(1640,520),(1920,700)],'ice'); 
        g.rect(800,712,320,H,'plum'); g.ell(960,712,160,32,'plum'); g.rect(785,740,15,H,'mint'); g.rect(1120,740,15,H,'mint')
        # penguin
        px,py=1330,600; lk=ease(t,c[1],c[1]+.6)*14
        g.ell(px,py,72,112,'plum'); g.ell(px-14,py+18,50,86,'white'); g.circ(px-6,py-104,52,'plum'); g.ell(px-22,py-98,34,32,'white'); g.circ(px-30,py-106+lk*.5,8,'plum'); g.poly([(px-50,py-104+lk),(px-92,py-90+lk),(px-48,py-80+lk)],'org'); g.ell(px-34,py+112,34,12,'org'); g.ell(px+30,py+112,34,12,'org'); g.c.save(); g.c.translate(px+60,py-30); g.c.rotate(-.35-.1*sin(t*5)); g.ell(0,50,18,64,'plum'); g.c.restore()
        up=eout(t,-.1,.6); d=max(0,t-c[1]-.1); yy=lerp(1150,560,up)+1500*d*d
        g.c.save(); g.rr(0,0,W,H); g.c.clip(); g.wobbo(960,yy,1.35,0,t,'worry' if t<c[1] else 'scared',look=(.9,-.1) if t<c[1] else (0,1),arms=(.6,.8+.15*sin(t*10)),helmet=1,wind=cl(d*4)); g.c.restore()
        g.rect(800,1000,320,80,'plum'); 
        g.tag('SOUTH POLE',560,640,48,'gold','plum')
        if c[0]+.7<t<c[1]+.5: g.text('Help?',1130,330,90,'plum',sc=pop(t,c[0]+.7),rot=.08)
    if a>0:
        g.c.save(); g.c.rectangle(W*(1-a),0,W,H); g.c.clip(); g.bg('vio','plum'); g.stars(t,seed=8); x,y,R=520,540,400; g.cut(x,y,R,t,1,.1)
        u=max(0,t-c[2]+.1)*2.6; f=lambda u:cos(u); g.wobbo(x,y+f(u)*(R-20),.42,0,t,'scared' if u<9 else 'dizzy',arms=(1,1),helmet=1)
        pts=[(1040+i*8.0,y+f(i*.12)*(R-20)) for i in range(int(u/.12)+1) if 1040+i*8<1870]; 
        for q in(-1,1): g.line([(1040,y+q*(R-20)),(1870,y+q*(R-20))],'lav',4,.4)
        if len(pts)>1: g.line(pts,'gold',12); g.circ(*pts[-1],18,'white')
        g.tag('38 MIN EACH WAY. FOREVER.',1440,1000,60,'white','plum',pop(t,c[2]+1.2),-.03); g.c.restore()
@scene('twist',tail=1.0,sfx=[('pop',(0,0)),('ding',(1,1.9)),('fallw',(2,.1)),('whoosh',(2,1.6)),('boing',(2,2.3)),('pop',(3,.05))])
def _(g,t,c,T):
    a=ease(t,c[2]+1.35,c[2]+1.75)
    if a<1:
        g.bg('vio','plum'); g.stars(t,seed=9); x,y,R=960,500,360; ic=pop(t,c[1]+.9); j=ein(t,c[2]+.1,c[2]+1.5); g.cut(x,y,R,t,1,.1,'plum',ice=ic)
        g.wobbo(x,lerp(y+R*1.1+ (55 if ic else 0),y-R*1.2,j),.45,pi if j==0 else 0,t,'happy' if j==0 else 'scared',arms=(.8,.8),helmet=1)
        s=pop(t,c[1]+1.8); g.text('almost 3 km of ice',1330,870,76,'white',al=0,sc=min(s,1)*.95); g.line([(1310,870),(1130,880)],'white',7,min(1,s)); g.text('SOUTH',620,880,60,'lav',al=1); g.text('NORTH',620,150,60,'lav',al=1); g.text('sea level',1330,140,66,'white',al=0,sc=pop(t,c[1]+3.2)); g.line([(1310,140),(1070,140)],'white',7,cl((t-c[1]-3.2)*4))
        if t<c[1]+.4: g.tag('ONE LAST THING',960,1010,62,'gold','plum',pop(t,c[0]))
    if a>0:
        g.c.save(); g.c.rectangle(0,H*(1-a),W,H); g.c.clip(); u=t-c[2]-1.6; k=eout(u,.1,2.6); cam=k*1500
        q=k; g.bg(mix('sky','vio',q*.6),mix('ice','sky',q)); 
        g.rect(0,820+cam,W,H,'sea'); 
        for i in range(9): g.ell(i*240+60,850+cam+(i%3)*50,130,24,'white')
        g.ell(960,860+cam,330,55,'white'); g.ell(960,856+cam,120,20,'plum'); 
        for i in range(12): 
            r=random.Random(i); X=r.random()*W; Y=(r.random()*2600-1500+cam); g.ell(X,Y,130,34,'white',.75); g.ell(X+60,Y-24,80,34,'white',.75)
        d=t-c[3]; wy=lerp(1000,640,eout(u,.05,.6)); ps=pop(t,c[3]+.05); sw=sin(t*2)*.12*min(1,ps)
        g.c.save(); g.c.translate(960,wy+(40*ease(d,0,2) if d>0 else 0)); g.c.rotate(sw)
        if ps>0:
            for i in(-1,-.4,.4,1): g.line([(0,-20),(i*230*ps,-300*ps)],'white',5)
            for i in range(6):
                a0=pi+i*pi/6; g.c.new_path(); g.c.move_to(0,-290*ps); g.c.arc(0,-290*ps,245*ps,a0,a0+pi/6); g.c.close_path(); g.fill('tom' if i%2 else 'white')
        g.wobbo(0,0,1.25,0,t,'wow' if d<.1 else 'joy',look=(0,1),arms=(1,1),helmet=1,wind=-.0 if ps else 0); g.c.restore()
        if d<0:
            for i in range(14): X=(i*157)%W; Y=(i*271+cam*2.4)%1500-250; g.line([(X,Y),(X,Y+130*(1-k))],'white',6,.7*(1-k))
        g.rect(1420,120,430,190,'plum',36,.92); g.text(f'{2.8*k:.1f} km',1635,195,110,'gold'); g.text('above the ice',1635,275,44,'lav'); g.c.restore()
@scene('end',tail=2.6,sfx=[('pop',(0,-.1)),('pop',(0,.6)),('ding',(1,.1))])
def _(g,t,c,T):
    g.bg('gold','org')
    for i in range(24): a=i*tau/24+t*.1; g.poly([(420,640),(420+cos(a)*2200,640+sin(a)*2200),(420+cos(a+.13)*2200,640+sin(a+.13)*2200)],'white',.13)
    g.text('WHAT SHOULD WOBBO',960,120,104,'white',out='plum',sc=pop(t,.2)); g.text('TRY NEXT?',960,235,104,'white',out='plum',sc=pop(t,.35))
    g.ell(420,900,250,34,'plum',.25); g.wobbo(420,650,2.05,0,t,'joy',arms=(.3,.75+.2*sin(t*8)))
    s=pop(t,c[0]+.6); g.c.save(); g.c.translate(1290,600); g.c.scale(max(s,.001),max(s,.001)); g.rect(-440,-248,880,496,'plum',30); g.globe(-190,10,170,t*.4); g.circ(230,-70,95,'#D9D4E8'); [g.circ(230+a,-70+b,r,'#B9B2CF') for a,b,r in((-35,-25,20),(30,15,26),(-15,45,14))]; g.text('?',235,130,150,'gold'); g.c.restore()
    s=pop(t,c[1]+.1); b=1+.04*sin(t*7); g.tag('SUBSCRIBE',1290,955,84,'tom','white',s*b)
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='sheet':
        T=[]
        for n,f,d,cu in SC:
            if len(a)>1 and n not in a[1:]: continue
            for q in ([.15,.38,.62,.92] if len(a)<2 else [.08,.2,.32,.44,.56,.68,.8,.95]): 
                im=cv2.resize(render(n,f,d,W,H,d*q),(640,360),interpolation=cv2.INTER_AREA); T.append(im)
        while len(T)%4: T.append(T[0]*0)
        im=np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]); h=im.shape[0]//2//360*360
        cv2.imwrite('sheet1.jpg',im[:h or None][:,:,::-1]); cv2.imwrite('sheet2.jpg',im[h:][:,:,::-1])
    else:
        for n,f,d,cu in SC:
            if not a or n in a: render('earth_'+n,f,d,W,H); print(n,round(d,2),flush=True)
