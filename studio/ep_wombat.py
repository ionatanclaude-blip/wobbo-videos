from shorts import *
V='wombat'
FUR,FD,FL='#9A7B62','#7A5D48','#C2A184'
def cube(g,x,y,s,rot=0,face=None):
    """little poop cube, (x,y)=centre, s=half width"""
    c=g.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    A,B,Cc,Dd,E,F,O=(0,-1.0),(.9,-.52),(.9,.5),(0,1.02),(-.9,.5),(-.9,-.52),(0,-.02)
    for p,h in(((A,B,O,F),'#A8743F'),((F,O,Dd,E),'#86572C'),((O,B,Cc,Dd),'#6B4220')):
        g.poly(p,h); g.line(list(p)+[p[0]],h,.16)
    for a,b in((-.5,.1),(-.3,.5),(.45,.2),(.6,-.1),(.05,-.6)): g.ell(a,b,.07,.05,'#54321A',.55)
    if face: 
        for d in(-1,1): g.circ(-.45+d*.17,.12+d*.09,.09,'white'); g.circ(-.45+d*.17,.13+d*.09,.05,'plum')
    c.restore()
def wombat(g,x,y,s,t,look=0,mood='happy',walk=0,flip=1,back=0):
    """(x,y)=feet centre, faces right. back=1: seen from behind"""
    c=g.c; c.save(); c.translate(x,y); c.scale(s*flip,s); b=sin(t*2.4)*4
    if back:
        for d in(-1,1): g.rect(d*120-50,-90,100,90,FD,34); g.ell(d*120,-6,62,20,'#4A372B')
        for d in(-1,1): g.ell(d*110,-452+b,46,56,FD,1,d*.3)
        g.ell(0,-370+b,170,120,FD); g.ell(0,-215+b,250,205,FUR); g.ell(0,-160+b,190,130,FL,.45)
        g.c.restore(); return
    for i,(dx,cc) in enumerate(((-190,FD),(120,FD),(-130,FUR),(180,FUR))):
        q=sin(t*7+i*pi*.5)*22*walk; g.rect(dx-42+q,-120,84,120,cc,34); g.ell(dx+8+q,-8,54,20,'#4A372B')
    g.ell(-20,-225+b,290,175,FUR); g.ell(-70,-270+b,190,90,FL,.28,-.1); g.ell(-20,-120+b,210,60,FL,.4)
    for i in range(7): g.line([(-200+i*55,-300+(i%3)*42+b),(-222+i*55,-284+(i%3)*42+b)],FD,8,.6)
    hx,hy=235,-275+b+look*14; g.ell(hx-60,hy-122,40,48,FD,1,-.3); g.ell(hx+50,hy-118,40,48,FD,1,.35); g.ell(hx+50,hy-112,22,28,'pink',.8,.35)
    g.ell(hx,hy,150,128,FUR); g.ell(hx+62,hy+38,88,66,FL); g.ell(hx+92,hy+8,48,34,'#3B2A2A'); g.ell(hx+80,hy-2,14,8,'white',.45)
    for ex in(hx-12,hx+76): g.circ(ex,hy-46,21,'white'); g.circ(ex+6,hy-44+look*6,12,'plum'); g.circ(ex+2,hy-50+look*6,4,'white')
    g.line([(hx+92,hy+40),(hx+92,hy+58)],'#3B2A2A',7); c.new_path(); c.arc(hx+76,hy+56,17,.1,pi-.2); g.stroke('#3B2A2A',7); g.ell(hx-40,hy+22,24,15,'tom',.25)
    c.restore()
def bush(g,t,a='#FFD79A',b='#FFF1CF'):
    g.bg(a,b); g.circ(850,650,90,'#FFF8D8'); g.poly([(0,1080),(300,900),(620,1080)],'#E0A070'); g.poly([(420,1090),(820,860),(1080,1000),(1080,1090)],'#D08A5E'); g.rect(0,1070,W,H,'#C9924F'); g.ell(250,1120,700,70,'#D9A661'); g.ell(900,1700,900,260,'#B57E40')
    for x,h in((60,300),(1000,360)):
        g.curve((x,1130),(x+10,1130-h*.5),(x-14,1130-h*.7),(x+16,1130-h),'#E9DCC4',30)
        for i in range(5): g.ell(x-70+i*42,1130-h-30-(i%2)*46+sin(t+i)*5,72,52,['#5E9A5B','#78B36C'][i%2])
    for i in range(9): x=60+(i*263)%1000; y=1180+(i*97)%420; [g.line([(x+k*9,y),(x+k*16,y-34)],'#8FA050',7) for k in(-1,0,1)]
def se(x,y,rx,ry,n,a0=0,a1=tau,N=90):
    o=[]
    for i in range(N+1):
        a=lerp(a0,a1,i/N); u,v=cos(a),sin(a); o.append((x+rx*math.copysign(abs(u)**(2/n),u),y+ry*math.copysign(abs(v)**(2/n),v)))
    return o
STF,SOF='#4C8DF0','#FF9DB5'
def gut(g,x,y,R,k,ps=0,pf=0,poop=1,wet=1):
    """cross-section. k: 0 round .. 1 square; ps = stretchy squeeze, pf = stiff squeeze"""
    n=2+6*k; rx,ry=R*(1-.07*ps),R*(1-.09*pf)
    g.circ(x,y,R*1.62,'#8E2F4C',.35); g.poly(se(x,y,rx*1.3,ry*1.3,n),'#D9587B')
    q=pi/4
    for a,cc,w in((0,SOF,.2),(pi,SOF,.2),(pi/2,STF,.3),(-pi/2,STF,.3)): g.line(se(x,y,rx*1.14,ry*1.14,n,a-q+.09,a+q-.09,30),cc,R*w)
    if poop:
        g.poly(se(x,y,rx*.93,ry*.93,n),mix('#7A4E28','#9C6A38',wet)); r=random.Random(4)
        for i in range(14): g.ell(x+(r.random()-.5)*rx*1.2,y+(r.random()-.5)*ry*1.2,R*.05,R*.035,'#5A3819',.55,r.random()*3)
@scene(V,'cube',tail=.3,sfx=[('pop',(0,.05)),('pop',(0,.35)),('pop',(0,.65)),('ding',(1,2.2))])
def _(g,t,c,T):
    if t<c[1]-.12:
        spot(g,t,'#FFC84D','#F48A1D'); 
        for i,(x,y,s) in enumerate(((540,1110,235),(300,1290,0),(540,1290,0))[:1]): cube(g,x,y-20*abs(sin(t*4)),s*pop(t,-.15),sin(t*3)*.05,1)
        g.text('CUBE',540,400,200,'white',out='plum',sc=pop(t,.12),rot=-.04); g.text('POOP?!',540,600,170,'tom',out='plum',sc=pop(t,.45),rot=.03)
    else:
        bush(g,t); u=t-c[1]; n=int(cl((u-1.0)/1.9)*22); r=random.Random(8)
        for i in range(n):
            row=0; m=i
            while m>=8-row: m-=8-row; row+=1
            q=pop(u,1.0+i*1.9/22,.25); cube(g,110+row*31+m*62,1395-row*52,33*q)
        wombat(g,620,1255,1.12*pop(t,c[1]-.2),t); g.tag('WOMBAT',540,300,110,'white','plum',pop(t,c[1]+.25),-.03)
        g.tag('UP TO 100 A DAY',540,520,84,'gold','plum',pop(t,c[1]+2.2),.03)
@scene(V,'gut',sfx=[('womp',(0,.3)),('stamp',(0,1.75)),('whoosh',(1,-.1)),('pop',(1,1.9)),('pop',(1,3.0))])
def _(g,t,c,T):
    b=c[1]-.12
    if t<b:
        bush(g,t); wombat(g,540,1330,1.5,t,back=1); 
        k=ease(t,c[0]+1.55,c[0]+1.8); x,y=540,985; s=150
        g.line(se(x,y,s,s,lerp(9,2,k))+[(x+s,y)],'white',20); g.text('?' if k<.5 else 'ROUND',x,y,170 if k<.5 else 88,'white',out='plum',sc=1 if k<.5 else pop(t,c[0]+1.65))
    else:
        g.bg('#5B2346','#2E1030'); 
        for i in range(9): g.ring(540,820,460+i*110+((t*40)%110),'#8E2F4C',26,.25)
        gut(g,540,800,250*pop(t,b),0); g.text('INSIDE THE GUT',540,300,96,'white',out='plum',sc=pop(t,b+.1))
        s=pop(t,c[1]+1.9); g.tag('2 STIFF SIDES',540,1220,76,STF,'white',s)
        if s>0: g.arrow(540,1160,540,1105,'white',14); 
        s=pop(t,c[1]+3.0); g.tag('2 STRETCHY SIDES',540,1355,76,SOF,'plum',s)
        if s>0: [g.arrow(540+d*470,800,540+d*395,800,'white',14) for d in(-1,1)]
@scene(V,'squeeze',sfx=[('boing',(0,.2)),('boing',(0,1.8)),('tick',(1,.1)),('magic',(1,2.2))])
def _(g,t,c,T):
    g.bg('#5B2346','#2E1030'); k=ease(t,c[1],c[1]+2.6)
    for i in range(9): g.ring(540,760,460+i*110+((t*40)%110),'#8E2F4C',26,.25)
    pf=max(0,sin(t*9))**2; ps=max(0,sin(t*3.6))**2; gut(g,540,760,260,k,ps,pf,wet=1-k)
    for d in(-1,1):
        g.arrow(540,760+d*(430-30*pf),540,760+d*(350-30*pf),STF,22); g.arrow(540+d*(475-40*ps),760,540+d*(395-40*ps),760,SOF,22)
    if t<c[1]-.05: g.tag('FAST',540,270,84,STF,'white',pop(t,c[0]+.5)); g.tag('SLOW',540,1300,84,SOF,'plum',pop(t,c[0]+2.0))
    else:
        r=random.Random(3)
        for i in range(12):
            q=(t*.6+r.random())%1; a=r.random()*tau; x,y=540+cos(a)*(150+q*290),760+sin(a)*(150+q*290); g.ell(x,y,11,15,'sky',(1-q)*(1-k*.6))
        s=pop(t,c[1]+2.0)
        if s>0: [g.ring(540+dx*232,760+dy*232,62*s,'gold',13) for dx in(-1,1) for dy in(-1,1)]; g.tag('CORNERS!',540,1300,110,'gold','plum',s,-.03)
@scene(V,'rock',sfx=[('step',(0,.0)),('pop',(0,2.0)),('pop',(1,.2)),('stamp',(1,2.3)),('fallw',(1,3.5))])
def _(g,t,c,T):
    b=c[1]-.12; bush(g,t,'#8C7BD0','#FFC9A0')
    if t<b:
        g.ell(300,1390,300,170,'#8D8796'); g.ell(260,1330,180,80,'#A9A3B3'); g.rect(0,1440,W,H,'#B57E40')
        x=lerp(430,730,ease(t,0,1.9)); wombat(g,x,1400,.8,t,walk=1-ease(t,1.7,2.0))
        for i,(dx,dy) in enumerate(((-70,-2),(20,0),(-25,-68))): cube(g,270+dx,1222+dy,44*pop(t,c[0]+1.9+i*.18))
        s=pop(t,c[0]+2.9)
        for i in range(3): u=(t*.5+i/3)%1; x0=170+i*85; g.curve((x0,1110-u*90),(x0+40,1070-u*90),(x0-40,1030-u*90),(x0+10,980-u*90),'#9ED36A',13,(1-u)*min(1,s)) if s>0 else None
        if s>0: g.c.save(); g.c.translate(440,560); g.c.scale(s,s); g.rect(-300,-140,600,250,'white',60); g.poly([(-170,100),(-60,100),(-170,210)],'white'); g.text('I WAS HERE!',0,-15,98,'plum'); g.c.restore()
    else:
        g.rect(0,1070,W,H,'#C9924F'); g.poly([(0,900),(1080,1290),(1080,1440),(0,1440)],'#8D8796'); g.poly([(0,900),(1080,1290),(1080,1330),(0,940)],'#A9A3B3'); sl=atan2(390,1080)
        cube(g,300,935,82*pop(t,c[1]+.1),sl); g.tag('STAYS',300,730,84,'#1E9E57','white',pop(t,c[1]+2.3),-.03)
        a=c[1]+3.4; k=max(0,t-a); d=420*k*k*1.1+60*k; bx,by=680+d*cos(sl),1068+d*sin(sl); s=pop(t,c[1]+.9); g.circ(bx,by,78*s,'#86572C'); 
        for i in range(4): q=d/78+i*tau/4; g.ell(bx+cos(q)*44*s,by+sin(q)*44*s,12*s,9*s,'#54321A')
        g.tag('ROLLS AWAY',740,500,84,'tom','white',pop(t,a),.04)
@scene(V,'end',tail=1.3,sfx=[('tick',(0,.2)),('bonk',(1,.75)),('womp',(1,1.1))])
def _(g,t,c,T):
    bush(g,t); b=c[1]+.7
    g.ell(540,1370,430,46,'#8A5A2A',.35)
    wombat(g,800,1330,.72,t,flip=-1,look=-.2)
    if t<b:
        g.wobbo(270,1130,1.75,0,t,'joy',look=(.8,.2),arms=(.4,.95+.05*sin(t*14))); r=abs(sin(t*9))
        for i in range(2): cube(g,455+i*62,985-r*70-i*40,48,t*7+i)
        if t<c[1]-.05: g.text('DICE?',540,420,190,'white',out='plum',sc=pop(t,c[0]+1.1),rot=-.04)
    else:
        g.wobbo(270,1130,1.75,0,t,'worry',look=(1,.6),arms=(.15,.15)); 
        for i in range(2): cube(g,470+i*100,1345,48,0)
        for i in range(3): u=(t*.6+i/3)%1; x0=440+i*70; g.curve((x0,1270-u*90),(x0+34,1235-u*90),(x0-34,1200-u*90),(x0+8,1160-u*90),'#9ED36A',12,1-u)
    s=pop(t,c[1]+.75)
    if s>0: g.text('NOT DICE!',540,420,180,'tom',out='white',sc=s,rot=-.03)
