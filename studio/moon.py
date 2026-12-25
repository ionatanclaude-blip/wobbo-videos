from eng import *
import shorts as SH
V='moon'; W,H=1920,1080; SC=[]; SFX={}
def scene(name,dur=None,tail=.5,sfx=()):
    def d(f):
        if dur: cu,T=[],dur
        else: cu,T=timing(V,name,tail=tail)
        SC.append((name,lambda g,t,f=f,cu=cu,T=T:f(g,t,cu,T),T,cu)); SFX[name]=[(n,(cu[k[0]]+k[1]) if isinstance(k,tuple) else k) for n,k in sfx]; return f
    return d
GAP[(V,'hook',1)]=.45; GAP[(V,'dark',3)]=.3
def moon(g,x,y,R,on=1,face=None,t=0):
    if on<=.01: return
    if on>0: g.glow(x,y,R*2.4,'#FFF6D8',.45*on)
    a,b=mix('#2B2350','#F4EED8',on),mix('#221B42','#D3CBB4',on); g.circ(x,y,R,a)
    for u,v,r in((-.42,-.38,.2),(.38,-.5,.13),(.5,.12,.22),(-.5,.42,.14),(.05,.62,.12),(-.72,.02,.09)): g.circ(x+u*R,y+v*R,r*R,b)
    if face:
        for s in(-1,1):
            if face=='happy': g.c.new_path(); g.c.arc(x+s*R*.24,y+R*.02,R*.1,pi,tau); g.stroke('plum',R*.055)
            else: g.circ(x+s*R*.24,y,R*.07,'plum')
        g.c.new_path(); g.c.arc(x,y+R*.16,R*.15,.25,pi-.25); g.stroke('plum',R*.055)
def hill(g,c1,c2,y=860): g.ell(420,y+420,1100,470,c2); g.ell(1350,y+470,1200,500,c1)
def milky(g,t,a=1):
    g.c.save(); g.c.translate(960,430); g.c.rotate(-.35)
    for w,al in((330,.10),(210,.13),(100,.16)): g.ell(0,0,1500,w*.75,'lav',al*a)
    r=random.Random(8)
    for i in range(260): u=r.gauss(0,1)*90; g.circ(-1200+r.random()*2400,u,1+2.2*r.random(),'white',a*(.4+.5*r.random()))
    g.c.restore()
def ang(g,x,y,R,a0,a1,h,w): g.c.new_path(); g.c.arc(x,y,R,min(a0,a1),max(a0,a1)); g.stroke(h,w)
@scene('hook',tail=1.0,sfx=[('stamp',(1,-.12)),('womp',(1,.55))])
def _(g,t,c,T):
    p=c[1]-.12; on=1-ease(t,p,p+.1); g.bg(mix('#120A28','#3A2A86',on),mix('#1B1236','#7A5BC8',on)); g.stars(t,150,a=.55+.5*(1-on)); moon(g,1180,330,210,on)
    hill(g,mix('#150C2B','#3C2C7A',on),mix('#100822','#2E2163',on))
    pull=ease(t,p-.35,p)*(1-ease(t,p+.12,p+.4))*60; hy=700+pull; g.line([(1180,540),(1180,hy)],'gold' if on>.5 else '#6A4C1C',7); g.circ(1180,hy+16,20,'tom' if on>.5 else '#7A2B2B')
    g.wobbo(1080,785,1.15,0,t,'happy' if t<p-.6 else 'worry' if t<p+.5 else 'scared',look=(.8,-.9) if t<p-.5 else (.6,-.2) if t<p+.1 else (0,0),arms=(.2,lerp(.35,1,ease(t,.5,1.2))-.2*pull/60))
    if on<.5: g.rect(0,0,W,H,'deep',0,.35)
    if t>p+.9: g.text('Oops.',860,600,90,'white',sc=pop(t,p+.9),rot=-.08)
@scene('title',dur=2.6,sfx=[('pop',.1),('pop',.4),('ding',.8)])
def _(g,t,c,T):
    g.bg('sky','#2C5FC0')
    for i in range(24): a=i*tau/24+t*.15; g.poly([(960,560),(960+cos(a)*1400,560+sin(a)*1400),(960+cos(a+.13)*1400,560+sin(a+.13)*1400)],'white',.12)
    g.text('WHAT IF THE MOON',960,180,150,'white',out='plum',sc=pop(t,.08),rot=-.03); g.text('DISAPPEARED?',960,370,200,'gold',out='plum',sc=pop(t,.38),rot=-.03)
    q=max(.01,pop(t,.7)); moon(g,960,1130,380*q,1); g.wobbo(960,1130-380-100,.95*q,0,t,'wow',look=(0,1),arms=(.9,.9))
@scene('far',sfx=[('tick',(1,.1)),('ding',(1,2.6)),('pop',(2,1.9))])
def _(g,t,c,T):
    g.bg('plum','deep'); g.stars(t,140,seed=2); z=ease(t,c[1]-.5,c[1]+.1); x0,x1=lerp(560,150,z),lerp(1330,1770,z); R0,R1=lerp(240,30,z),lerp(150,8.2,z); y=540
    g.globe(x0,y,R0,t*.3); van=ease(t,c[2]+.8,c[2]+1.2); 
    if van<1: moon(g,x1,y,R1*(1-van),1); 
    if z>=1:
        n=int(30*cl((t-c[1]-.1)/2.3)); sp=(1770-150-30)/30.
        for i in range(n): g.globe(150+30+sp*(i+.5)-0,y,24,i); 
        k=1-ease(t,c[2]-.1,c[2]+.3)
        if k>0: g.text(str(n),960,330,220,'gold',sc=k); g.text('Earths',960,750,100,'white',sc=k)
        if van<1: g.ring(x1,y,42,'white',5,.7); g.text('Moon',x1,y+90,46,'white')
        if t>c[2]+.2: g.wobbo(960,800,1.1*pop(t,c[2]+.2)+.001,0,t,'happy' if t<c[2]+2.6 else 'worry',look=(.9,-.7),arms=(.6,.6))
        if van>=1: 
            q=pop(t,c[2]+1.2); g.text('poof',x1-20,y-80,60,'lav',sc=q,rot=.1)
            d=ease(t,c[2]+2.9,c[2]+3.8); g.rect(0,0,W,H,'#07030F',0,.8*d)
    elif t<c[1]-.5: g.text('Earth',560,860,60,'white'); g.text('Moon',1330,860,60,'white'); g.text('(not really this close)',945,960,54,'lav',sc=pop(t,c[0]+1.2))
@scene('dark',tail=1.1,sfx=[('ding',(0,.3)),('pop',(0,4.3)),('womp',(1,.4)),('magic',(2,0)),('bonk',(3,1.35))])
def _(g,t,c,T):
    a,b,d=c[1]-.15,c[2]-.15,c[3]-.2
    if t<a:
        g.bg('plum','deep'); g.stars(t,130,seed=3); moon(g,560,480,250,1); g.text('FULL MOON',560,850,80,'white'); s=pop(t,c[0]+3.4); g.circ(1400,480,9*s,'white'); g.glow(1400,480,60,'white',.7*s); g.text('VENUS',1400,850,80,'gold',sc=s); g.tag('1000x DIMMER',1400,660,64,'gold','plum',pop(t,c[0]+4.4),.04)
    elif t<b:
        u=t-a; k=ease(u,.1,1.6); g.bg(mix('#3A2A86','#0B0618',k),mix('#7A5BC8','#120A24',k)); g.stars(t,150,a=.5); hill(g,mix('#3C2C7A','#0D071B',k),mix('#2E2163','#090413',k)); 
        for hx,hh in((420,150),(640,110),(1380,130)): 
            g.rect(hx,800-hh,150,hh+90,mix('#24123F','#0A0515',k)); g.poly([(hx-20,800-hh),(hx+75,720-hh),(hx+170,800-hh)],mix('#1B0C31','#080411',k)); g.rect(hx+50,835-hh,46,46,'gold')
        g.wobbo(1010,775,1.05,0,t,'worry',look=(sin(t*2),-.4),arms=(.3,.3)); g.rect(0,0,W,H,'deep',0,.55*k)
    elif t<d:
        g.bg('#140A30','#33206E'); milky(g,t); g.stars(t,220,seed=5); hill(g,'#1A0F38','#130A2B'); g.line([(1080,770),(1030,930)],'grey',12); g.line([(1080,770),(1130,930)],'grey',12); g.c.save(); g.c.translate(1080,750); g.c.rotate(-.75); g.rect(-110,-32,290,64,'lav',14); g.rect(160,-44,54,88,'white',12); g.c.restore(); g.wobbo(900,795,1.2,0,t,'joy',arms=(.5,.95)); q=(t-b)*1.1
        if .2<q<1.2: k=(q-.2); g.line([(500+k*700,160+k*180),(400+k*700,134+k*180)],'white',6,1-k)
    else:
        u=t-d; hit=c[3]+1.35-d; g.bg('#07030F'); x=lerp(620,1010,ease(u,0,hit)); 
        for sd in(-1,1):
            if u<hit: g.ell(x+sd*42,560,36,38,'white'); g.circ(x+sd*42+13,566,17,'plum')
            else: 
                for q in(-1,1): g.line([(x+sd*42-20,560-q*20),(x+sd*42+20,560+q*20)],'white',10)
        if u>=hit: g.text('OW.',x+20,360,150,'gold',sc=pop(u,hit,.3),rot=-.08)
        else: g.text('hello?',x+230,470,60,'lav',sc=pop(u,.25))
def crab(g,x,y,s,t,sad=0):
    c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
    for sd in(-1,1):
        for i in range(3): g.line([(sd*70,20+i*12),(sd*(112+i*8),34+i*16+sin(t*8+i)*5),(sd*(120+i*6),70+i*6)],'#C43A2C',11)
        yy=-60+(30 if sad else sin(t*5+sd)*10); g.line([(sd*80,-5),(sd*130,yy+30)],'#C43A2C',15); g.circ(sd*140,yy,36,'tom'); g.poly([(sd*140-12,yy-48),(sd*140,yy-6),(sd*140+12,yy-48)],'#F2DCA0')
        g.line([(sd*28,-40),(sd*30,-76)],'tom',10); g.circ(sd*30,-86,20,'white'); g.circ(sd*30,-82+4*sad,9,'plum')
    g.ell(0,10,102,66,'tom'); c.new_path()
    if sad: c.arc(0,42,20,pi+.3,tau-.3)
    else: c.arc(0,8,22,.3,pi-.3)
    g.stroke('plum',8); c.restore()
def star5(g,x,y,r,col,t): 
    p=[(x+cos(-pi/2+i*pi/5)*(r if i%2==0 else r*.5),y+sin(-pi/2+i*pi/5)*(r if i%2==0 else r*.5)) for i in range(10)]; g.poly(p,col); g.line(p+[p[0]],col,r*.28); g.circ(x-r*.17,y-r*.05,r*.08,'plum'); g.circ(x+r*.17,y-r*.05,r*.08,'plum')
@scene('tides',tail=.6,sfx=[('splash',(0,1.0)),('whoosh',(0,2.6)),('womp',(1,3.6)),('pop',(2,.1))])
def _(g,t,c,T):
    a=c[1]-.15; b=c[2]-.15
    if t<a:
        g.bg('plum','deep'); g.stars(t,120,seed=6); x,y=720,540; an=-.25+.2*sin(t*.8); mx,my=x+cos(an)*760,y+sin(an)*560; an2=atan2(my-y,mx-x); k=ease(t,c[0]+1.0,c[0]+2.4)
        g.ell(x,y,300+75*k,300-10*k,'#6FC3FA',.95,an2); g.globe(x,y,268,t*.5); moon(g,mx,my,100,1)
        for q in(-46,0,46): 
            if k>.1: X=x+cos(an2)*395-sin(an2)*q; Y=y+sin(an2)*395+cos(an2)*q; g.arrow(X,Y,X+cos(an2)*(110+16*sin(t*5))*k,Y+sin(an2)*(110+16*sin(t*5))*k,'gold',13)
        g.tag('THE MOON PULLS THE SEA',960,985,62,'gold','plum',pop(t,c[0]+2.2))
    else:
        g.bg('sky','ice'); u=t-a; f=1-.67*ease(t,c[1]+3.0,c[1]+4.2); osc=sin(u*2.0); lv=640-osc*150*f; gone=ease(t,a+.2,a+.7)
        sunx=1660; g.glow(sunx,170,220,'gold',.5); g.circ(sunx,170,85,'#FFE27A')
        if gone<1: moon(g,1340,170,70*(1-gone),1)
        g.poly([(0,600),(700,640),(1500,1000),(1920,1080),(0,1080)],'#E9C77E'); g.poly([(0,600),(700,640),(900,730),(0,760)],'#F3D998')
        g.line([(760,640-150),(1880,640-150)],'white',5,.6); g.line([(760,640+150),(1880,640+150)],'white',5,.6)
        pts=[(780-(640-lv)*.0+i*60,lv+sin(t*3+i*.7)*9) for i in range(21)]; g.c.save(); g.c.new_path(); [g.c.line_to(*p) for p in [(690,634),(900,728),(1500,1000),(1920,1080),(1920,0),(600,0)]]; g.c.close_path(); g.c.clip(); g.poly([(560,lv+5)]+[(620,lv)]+pts+[(1980,lv),(1980,1080),(560,1080)],'sea',.88); g.line([(620,lv)]+pts,'white',9,.8); g.c.restore()
        if t<b:
            y0,y1=640-150*f,640+150*f; g.line([(1800,y0),(1800,y1)],'tom',14); g.line([(1770,y0),(1830,y0)],'tom',14); g.line([(1770,y1),(1830,y1)],'tom',14)
            g.tag('TIDES WITHOUT THE MOON: ABOUT 1/3',760,150,62,'plum','white',pop(t,c[1]+3.9)); g.wobbo(300,475,1.05,0,t,'wow' if f>.9 else 'worry',look=(1,.4),arms=(.3,.5)); crab(g,620,560,.62,t)
        else:
            s=pop(t,b+.05); crab(g,420,760,1.5*max(s,.01),t,1); star5(g,790,860,95*pop(t,b+1.6),'org',t); 
            q=pop(t,b+1.0); g.ell(165,915,85*q,26*q,'#B08A5A'); g.circ(150,880,52*q,'lav'); g.ring(150,880,28*q,'vio',9); g.line([(232,905),(250,872)],'#B08A5A',10,min(1,q)); g.circ(250,868,9*q,'plum')
            g.tag('WHERE DID THE BEACH GO?',900,210,72,'plum','white',pop(t,b+2.4),-.02)
def beetle(g,x,y,s,t,d=1,hat=0,sad=0):
    c=g.c; c.save(); c.translate(x,y); c.scale(s*d,s); r=t*5; g.circ(150,-20,92,'#6B4426'); 
    for i in range(6): a=r+i*tau/6; g.ell(150+cos(a)*56,-20+sin(a)*56,16,10,'#52331C',1,a)
    for i in range(3): X=-50+i*42; q=sin(t*14+i*2)*12; g.line([(X,20),(X+q,72)],'#1D1430',11)
    g.line([(40,10),(80,-20+sin(t*14)*8)],'#1D1430',12); g.ell(-20,-6,92,58,'#33255C'); g.ell(-34,-24,52,20,'lav',.35,-.2); g.line([(-96,-10),(40,-18)],'#1D1430',5); g.circ(62,-14,38,'#1D1430'); g.circ(74,-26,15,'white'); g.circ(78,-24 if not sad else -32,7,'plum'); g.poly([(80,8),(108,-2),(98,20)],'#1D1430'); c.restore()
@scene('beetle',tail=.7,sfx=[('pop',(0,.1)),('ding',(1,2.9)),('womp',(2,.6)),('magic',(3,.4))])
def _(g,t,c,T):
    a,b=c[2]-.15,c[3]-.15
    on=1 if t<a else 0; g.bg('#2B1E66' if on else '#0E0720','#6A4FB5' if on else '#1C1140')
    if t>=b: g.bg('#140A30','#33206E'); milky(g,t)
    g.stars(t,150,seed=9,a=.6 if t<b else 1)
    if on: 
        moon(g,1450,260,130,1); g.poly([(1370,360),(1530,360),(1100+0,820),(300,820)],'#FFF6D8',.07)
    g.rect(0,800,W,H,'#8A6A44' if on else '#33251F' if t<b else '#54402F'); g.ell(300,810,520,40,'#8A6A44' if on else '#33251F' if t<b else '#54402F')
    if on:
        x=lerp(-150,1250,cl(t/a)); g.line([(0,892),(max(0,x-60),892)],'gold',7,.8); beetle(g,x,820,1.35,t); g.tag('DUNG BEETLE',430,180,80,'gold','plum',pop(t,c[0]+.9)); 
        if t>c[1]+2.6: g.tag('STRAIGHT LINE!',430,330,64,'mint','plum',pop(t,c[1]+2.8),-.04)
    elif t<b:
        u=t-a; f=lambda q:(960+430*sin(q*2.3),880+95*sin(q*4.6)); p=[f(q*.02) for q in range(int(u/.02)+1)]
        if len(p)>1: g.line(p,'gold',7,.8)
        x,y=p[-1]; beetle(g,x,y-72,1.2,t,1 if cos(u*2.3)>0 else -1,sad=1); g.text('?',x,y-320,200,'white',rot=sin(t*5)*.2)
    else:
        u=t-b; x=lerp(200,1250,u/(T-b)); g.line([(0,892),(x-60,892)],'gold',7,.8); beetle(g,x,820,1.35,t); g.tag('COUSIN',x-10,660,52,'pink','plum',pop(t,b+.2)); g.text('MILKY WAY',960,170,110,'white',out='plum',sc=pop(t,b+1.2)); g.wobbo(1650,690,1.0,0,t,'joy',look=(-1,.3),arms=(.9,.9))
@scene('eclipse',tail=.6,sfx=[('whoosh',(0,.2)),('magic',(1,-.4)),('pop',(1,2.6))])
def _(g,t,c,T):
    k=eout(t,.1,c[1]+.2); mx=lerp(1700,960,k); ov=ease(k,.86,1); g.bg(mix('sky','#150B32',ov),mix('ice','#4A2F7A',ov)); g.stars(t,90,seed=4,a=ov)
    g.glow(960,430,620,'gold',.55); 
    if ov>0:
        for i in range(28): a=i*tau/28+t*.03; L=300+70*sin(i*2.7+t); g.poly([(960+cos(a-.07)*215,430+sin(a-.07)*215),(960+cos(a)*L*1.12,430+sin(a)*L*1.12),(960+cos(a+.07)*215,430+sin(a+.07)*215)],'white',.35*ov)
    g.circ(960,430,215,'#FFE27A'); g.circ(mx,430,221,mix('#C9C3B0','#0D0620',ease(k,.45,.8)))
    g.rect(0,900,W,H,mix('#58C878','#1A1238',ov)); g.wobbo(420,790,1.1,0,t,'wow',look=(.8,-.9),arms=(.6,.6)); g.c.save(); g.c.translate(420+7,790-28); g.rect(-60,-22,120,44,'deep',14); g.rect(-50,-14,44,28,'tom',8); g.rect(6,-14,44,28,'tom',8); g.c.restore()
    g.tag('NO MOON, NO TOTAL ECLIPSE',1290,985,66,'gold','plum',pop(t,c[1]+2.0)); g.text('Always use eclipse glasses!',420,955,40,'white')
@scene('tilt',tail=.7,sfx=[('pop',(1,.5)),('ding',(1,4.2)),('womp',(2,.1)),('boing',(2,2.4))])
def _(g,t,c,T):
    g.bg('vio','plum'); g.stars(t,120,seed=7); b=c[2]-.1; w=ease(t,b,b+.8); base=.41; an=base+w*.175*sin((t-b)*2.0) if t>b else base; x,y,R=700,560,300
    if t<c[1]-.1: g.text('VERY, VERY SLOWLY…',1370,480,80,'gold',sc=pop(t,c[0]+1.2)); 
    s=pop(t,c[1]+.6); g.line([(x,y-R*1.4),(x,y+R*1.4)],'lav',5,.5*min(1,s))
    g.c.save(); g.c.translate(x,y); g.c.rotate(an*ease(t,0,.6)); g.line([(0,-R*1.42),(0,R*1.42)],'white',12); g.globe(0,0,R,t*.7); g.c.restore()
    if s>0: ang(g,x,y,R*1.3,-pi/2,-pi/2+an,'gold',13); g.text('23°' if w==0 else '23° … ?',x+110,y-R*1.3-56,80,'gold',al=0,sc=s)
    if t>c[1]-.1 and w<1:
        k=1-w; q=pop(t,c[1]+3.2); mx=1500; moon(g,mx,560,130*k*max(q,.01),1,'happy',t); 
        if q>.5 and k>.1: g.curve((mx-130*k,560),(mx-230,500),(x+R+180,600),(x+R+15,560),'#F4EED8',22,k); g.circ(x+R+15,560,28*k,'#F4EED8'); g.tag('I GOT YOU',mx,790,60,'white','plum',pop(t,c[1]+4.2)*k)
    if t>b+1.0:
        m=int((t-b)*1.6)%2; s=pop(t,b+1.0); g.rect(1180,300,600,480,'sky' if m else '#FFB93B',40); g.c.save(); g.rr(1180,300,600,480,40); g.c.clip(); g.rect(1180,690,600,100,'white' if m else '#58C878')
        if m: [g.circ(1190+(i*83)%590,300+((t*160+i*57)%400),8,'white') for i in range(26)]
        else: g.circ(1690,390,60,'#FFF3B8')
        g.wobbo(1480,585,.95,.04*sin(t*40)*m,t,'worry' if m else 'dizzy',arms=(.2,.2)); g.c.restore(); g.text('WINTER?' if m else 'SUMMER?',1480,860,90,'white')
@scene('leaving',tail=.8,sfx=[('womp',(0,1.6)),('tick',(1,.4)),('ding',(1,2.2)),('pop',(2,.1))])
def _(g,t,c,T):
    g.bg('plum','deep'); g.stars(t,150,seed=11); mx=1300+40*ease(t,c[1],c[2]); bk=ease(t,c[2]-.1,c[2]+.4); my=400+sin(t*1.5)*12
    g.globe(330,980,380,t*.15); moon(g,mx,my,190,1,'happy' if bk>.5 else 'dot',t)
    # suitcase
    if bk<1: X,Y=mx+250,my+80; a=1-bk; g.ring(X,Y-62,24*a,'brown',9); g.rect(X-72*a,Y-55*a,144*a,115*a,'tom',14); g.rect(X-72*a,Y-10*a,144*a,14*a,'gold')
    g.wobbo(330,500,1.0,0,t,'worry' if t<c[1]+3.3 else 'wow' if bk<.5 else 'joy',look=(1,-.3) if not(c[1]+3.3<t<c[2]) else (1,.6),arms=(.4,.95 if t<c[1]+3.3 or bk>.5 else .5))
    s=pop(t,c[1]+.4)*(1-bk)
    if s>.01:
        g.c.save(); g.c.translate(1240,760); g.c.scale(s,s); g.rect(-420,-55,840,120,'gold',14)
        for i in range(41): g.line([(-400+i*20,-55),(-400+i*20,-55+(48 if i%10==0 else 34 if i%5==0 else 20))],'plum',4)
        g.rect(-400,-88,800*.95*ease(t,c[1]+.8,c[1]+2.3),22,'tom',8); g.text('3.8 cm a year',0,130,100,'white'); g.c.restore()
    if t>c[1]+4.0 and bk<1: g.tag('SAME SPEED AS YOUR NAILS',1240,1000,56,'mint','plum',pop(t,c[1]+4.0)*(1-bk))
    if bk>0: g.tag('STAYING FOR BILLIONS OF YEARS',1240,760,68,'white','plum',pop(t,c[2]+.8))
@scene('end',tail=2.6,sfx=[('stamp',.3),('magic',.45),('ding',(1,2.0))])
def _(g,t,c,T):
    p=.3; on=ease(t,p,p+.2); g.bg(mix('#120A28','#3A2A86',on),mix('#1B1236','#7A5BC8',on)); g.stars(t,150); moon(g,1180,330,210,on,'happy' if t>.7 else None,t); hill(g,mix('#150C2B','#3C2C7A',on),mix('#100822','#2E2163',on))
    pull=ease(t,0,p)*(1-ease(t,p+.1,p+.4))*60; hy=700+pull; g.line([(1180,540),(1180,hy)],'gold',7); g.circ(1180,hy+16,20,'tom'); g.wobbo(1080,785,1.15,0,t,'joy' if t>.6 else 'worry',look=(.8,-.9),arms=(.2+.6*(t>.6),.8+.15*sin(t*9)*(t>.8)))
    if t>c[0]+1.4: g.text('Hello, Moon!',620,560,100,'white',sc=pop(t,c[0]+1.5),rot=-.06,out='plum')
    g.tag('SUBSCRIBE',480,280,96,'tom','white',pop(t,c[1]+1.9)*(1+.04*sin(t*7)))
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='sheet':
        T=[]
        for n,f,d,cu in SC:
            for q in([.2,.5,.8,.95] if n in('title','hook','end','eclipse') else [.06,.2,.32,.44,.56,.68,.8,.95]): T.append(cv2.resize(render(n,f,d,W,H,d*q),(640,360),interpolation=cv2.INTER_AREA))
        while len(T)%4: T.append(T[0]*0)
        cv2.imwrite('ms.jpg',np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)])[:,:,::-1])
    else:
        for n,f,d,cu in SC:
            if not a or n in a: render('moon_'+n,f,d,W,H); print(n,round(d,2),flush=True)
