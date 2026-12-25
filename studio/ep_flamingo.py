from shorts import *
V='flamingo'
def flam(g,x,y,s,t,k=1,chick=0,eat=0,flip=1):
    """k: 0 grey .. 1 pink. (x,y)=feet"""
    a=mix('#B9B4C4','#FF6F9C',k); b=mix('#9A94A8','#E8487E',k); lt=mix('#D9D5E0','#FFA9C4',k); c=g.c; c.save(); c.translate(x,y); c.scale(s*flip,s)
    if chick:
        for d in(-1,1): g.line([(d*26,0),(d*22,-70)],b,12); g.line([(d*26,0),(d*26+26,0)],b,12)
        g.ell(0,-130,105,88,a); g.ell(-40,-125,48,38,b,.6,-.2); g.curve((60,-160),(100,-200),(66,-230),(74,-262),a,46); g.circ(80,-282,52,a); g.circ(98,-292,13,'white'); g.circ(101,-291,8,'plum'); g.poly([(124,-296),(172,-276),(160,-250),(122,-268)],'#4A4358')
        for i in range(5): g.line([(-90+i*10,-190+i*-6),(-100+i*12,-212-i*6)],lt,8)
    else:
        g.line([(-14,0),(-10,-300)],b,15); g.line([(-14,0),(30,0)],b,13); g.line([(20,-300),(70,-190),(-6,-150)],b,15)
        g.ell(0,-390,175,108,a,1,-.12); g.ell(-60,-385,120,70,b,.55,-.25); 
        for i in range(4): g.ell(-120-i*16,-372+i*10,62,17,[lt,b][i%2],1,-.35+i*.06)
        if eat: g.curve((130,-430),(300,-560),(330,-220),(250,-120),a,44); hx,hy=246,-112; hr=2.1
        else: g.curve((130,-430),(300,-470),(60,-640),(190,-730+sin(t*2)*8),a,44); hx,hy=200,-745+sin(t*2)*8; hr=0
        c.translate(hx,hy); c.rotate(hr*.5 if eat else 0); g.circ(0,0,50,a); g.circ(14,-10,15,'white'); g.circ(18,-9,9,'plum'); g.poly([(38,-26),(112,-6),(104,52),(74,20),(36,24)],lt); g.poly([(92,-12),(112,-6),(104,52),(82,28)],'#2A1033')
    c.restore()
def shrimp(g,x,y,s,r,t):
    c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.new_path(); c.arc(0,0,34,pi*.9,pi*1.95); g.stroke('#FF7A4D',26)
    for i in range(4): a=pi*1.1+i*.55; g.line([(cos(a)*22,sin(a)*22),(cos(a)*2,sin(a)*2+6)],'#FFB08F',6)
    g.circ(33,-8,16,'#FF7A4D'); g.circ(39,-12,5,'plum'); g.line([(44,-16),(74,-34+sin(t*6)*5)],'#FFB08F',5); c.restore()
def lake(g,t,a='#8EDCF2',b='#D8F6FF'):
    g.bg(a,b); g.circ(860,360,100,'#FFF3B8'); g.poly([(0,1130),(260,960),(520,1130)],'#A9C9E8'); g.poly([(420,1130),(760,900),(1080,1130)],'#94B8DE'); g.rect(0,1120,W,H,'#2FA7C9')
    for i in range(16): y=1170+i*47; x=(i*237+t*30)%1300-150; g.line([(x,y),(x+110+i*3,y)],'white',7,.3)
@scene(V,'egg',tail=.35,sfx=[('pop',(0,.2)),('stamp',(1,.1))])
def _(g,t,c,T):
    spot(g,t,'#FFB3CB','#F06A98'); k=1-ease(t,c[1]-.15,c[1]+.1); flam(g,540,1290,1.75*pop(t,-.12),t,k,1); 
    if t>c[1]: stamp(g,t,c[1]+.1,0,540,560,1,'GREY!')
    else: g.text('PINK?',540,420,190,'white',out='plum',sc=pop(t,.15),rot=-.04)
@scene(V,'food',sfx=[('splash',(0,.3)),('pop',(1,.2)),('pop',(1,1.0)),('ding',(1,3.9))])
def _(g,t,c,T):
    lake(g,t); b=c[1]-.15
    if t<b: flam(g,420,1330,1.35,t,1,eat=1); [g.ring(760,1250,40+((t*70+i*50)%150),'white',6,.6-((t*70+i*50)%150)/260) for i in range(3)]
    else:
        g.rect(0,0,W,H,'#0F6E8F',0,.88); r=random.Random(2)
        for i in range(12): x=120+r.random()*840; y=380+r.random()*620; shrimp(g,x+sin(t*2+i)*24,y+cos(t*1.6+i)*16,(1.1+r.random()*.8)*pop(t,b+.1+i*.05),r.random()*6,t)
        for i in range(26): g.circ(80+r.random()*920+sin(t+i)*14,340+r.random()*760,8+10*r.random(),'#58C878',.85)
        g.tag('CAROTENOIDS',540,1180,84,'#FF7A4D','white',pop(t,c[1]+2.0),-.03); s=pop(t,c[1]+3.9)
        if s>0: g.c.save(); g.c.translate(540,760); g.c.rotate(.5); g.c.scale(s*1.5,s*1.5); [g.ell(0+q*34,-190,20,80,'#3FAE5A',1,q*.35) for q in(-1,0,1)]; g.poly([(-85,-130),(85,-130),(12,220),(-12,220)],'#FF8A1F'); g.circ(-78,-128,10,'#FF8A1F'); g.ell(0,-130,86,30,'#FF8A1F'); [g.line([(-40+i*8,-60+i*60),(5+i*6,-60+i*60)],'#D96A0C',7) for i in range(4)]; g.c.restore()
@scene(V,'change',sfx=[('magic',(0,1.2)),('tick',(1,.1)),('ding',(1,1.7))])
def _(g,t,c,T):
    lake(g,t); k=ease(t,c[0]+.8,c[1]+1.7); flam(g,470,1360,1.38,t,k); r=random.Random(5)
    for i in range(22):
        q=(t*.7+r.random())%1; g.circ(470+(r.random()-.5)*460,1000-q*320,8+9*r.random(),'#FF6F9C',(1-q)*.9)
    if t>c[1]-.1: n=min(3,1+int(max(0,t-c[1])/.7)); g.tag(f'YEAR {n}'+('+' if n==3 else ''),270,340,96,'white','plum',pop(t,c[1]),-.04)
@scene(V,'fade',sfx=[('womp',(0,.8)),('pop',(1,.2)),('magic',(1,1.0))])
def _(g,t,c,T):
    b=c[1]-.15; 
    if t<b: lake(g,t,'#B9CBD8','#E8EEF2'); flam(g,470,1360,1.38,t,1-.8*ease(t,c[0]+.5,b)); g.tag('NO SHRIMP',290,330,72,'plum','white',pop(t,c[0]+.2),-.03)
    else:
        spot(g,t,'#58C8A0','#2A8F78'); k=.25+.75*ease(t,c[1]+.9,c[1]+1.8); flam(g,430,1370,1.08,t,k); q=pop(t,b+.1); g.ell(820,1330,170*q,50*q,'#C9661C'); g.poly([(650,1330),(990,1330),(940,1430),(700,1430)],'tom' ,min(1,q))
        for i in range(9): g.circ(720+(i*47)%200,1310-(i%3)*18,20*q,'#FF7A4D')
        g.wobbo(860,1060,1.1,0,t,'joy',look=(-1,.2),arms=(.8,.5)); g.text('ZOO MENU',540,300,130,'white',out='plum',sc=pop(t,c[1]+.3))
@scene(V,'end',tail=1.1,sfx=[('ding',(0,.4)),('boing',(1,.9))])
def _(g,t,c,T):
    spot(g,t,'#FFC84D','#F48A1D'); b=c[1]-.15
    if t<b: flam(g,470,1370,1.08,t,1); g.text('YOU ARE',540,260,120,'white',out='plum',sc=pop(t,c[0]+.2)); g.text('WHAT YOU EAT',540,390,110,'white',out='plum',sc=pop(t,c[0]+.6))
    else:
        k=ease(t,c[1]+.8,c[1]+1.05); 
        if k<.5: g.wobbo(540,900,2.5*(1-k),0,t,'happy',look=(.4,.5),arms=(.3,.7)); 
        else:
            s=pop(t,c[1]+.92); x,y=540,900; g.poly([(x-330*s,y-260*s),(x+330*s,y-260*s),(x,y+400*s)],'#FFC93B'); g.line([(x-330*s,y-265*s),(x+330*s,y-265*s)],'#C97A2B',80*s)
            for dx,dy in((-170,-130),(150,-150),(10,190)): g.circ(x+dx*s,y+dy*s,50*s,'tom')
            for d in(-1,1): g.ell(x+d*75*s,y-60*s,52*s,56*s,'white'); g.circ(x+d*75*s,y-50*s,26*s,'plum')
            g.ell(x,y+65*s,26*s,34*s,'plum'); g.line([(x,y-300*s),(x,y-400*s)],'#C9661C',18*s); g.circ(x,y-415*s,30*s,'tom')
