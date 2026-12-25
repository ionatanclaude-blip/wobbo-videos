from eng import *
N=2048
def rad(g,x,y,r,stops,fx=None,fy=None):
    q=C.RadialGradient(fx if fx is not None else x,fy if fy is not None else y,0,x,y,r)
    for o,h,a in stops: q.add_color_stop_rgba(o,*rgb(h),a)
    return q
def eye(g,x,y,rx,ry,lx,ly,s):
    g.ell(x,y+s*.02,rx*1.07,ry*1.06,'#D97F12',.38); g.ell(x,y,rx,ry,'#FFFFFF')
    c=g.c; c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,tau); c.restore(); c.save(); c.clip()
    g.ell(x,y-ry*1.55,rx*1.5,ry*.9,'#B9A9E8',.35)
    px,py=x+lx*rx,y+ly*ry; g.ell(px,py,rx*.60,ry*.60,'#2A1550'); c.set_source(rad(g,px,py+ry*.3,rx*.6,[(0,'#7A55D8',.95),(1,'#2A1550',0)])); c.new_path(); c.arc(px,py,rx*.56,0,tau); c.fill(); g.ell(px,py,rx*.32,ry*.32,'#150A2B')
    g.ell(px-rx*.2,py-ry*.22,rx*.19,ry*.19,'#FFFFFF'); g.ell(px+rx*.22,py+ry*.2,rx*.08,ry*.08,'#FFFFFF',.9); c.restore()
def head(g,x,y,s,scarf=1,ant=1):
    c=g.c
    if ant:
        g.curve((x,y-s*.98),(x+s*.02,y-s*1.12),(x+s*.10,y-s*1.2),(x+s*.13,y-s*1.30),'#C9661C',s*.085)
        ax,ay=x+s*.14,y-s*1.36; g.circ(ax,ay,s*.15,'#F4503F'); c.set_source(rad(g,ax,ay,s*.15,[(0,'#FF9A85',.95),(1,'#F4503F',0)],ax-s*.05,ay-s*.05)); c.new_path(); c.arc(ax,ay,s*.15,0,tau); c.fill()
    def body(): c.new_path(); c.move_to(x,y-s); c.curve_to(x+s*.60,y-s,x+s*.93,y-s*.38,x+s*.93,y+s*.14); c.curve_to(x+s*.93,y+s*.72,x+s*.54,y+s,x,y+s); c.curve_to(x-s*.54,y+s,x-s*.93,y+s*.72,x-s*.93,y+s*.14); c.curve_to(x-s*.93,y-s*.38,x-s*.60,y-s,x,y-s); c.close_path()
    body(); c.set_source(rad(g,x,y,s*1.35,[(0,'#FFD873',1),(.5,'#FFBE38',1),(1,'#F0901A',1)],x-s*.35,y-s*.5)); c.fill()
    c.save(); body(); c.clip()
    g.ell(x-s*.40,y-s*.66,s*.30,s*.13,'#FFFFFF',.38,-.62)
    if scarf:
        c.new_path(); c.move_to(x-s*1.1,y+s*.50); c.curve_to(x-s*.4,y+s*.76,x+s*.4,y+s*.76,x+s*1.1,y+s*.50); c.line_to(x+s*1.1,y+s*1.2); c.line_to(x-s*1.1,y+s*1.2); c.close_path(); g.fill('#F4503F')
        c.new_path(); c.move_to(x-s*1.1,y+s*.78); c.curve_to(x-s*.4,y+s*1.03,x+s*.4,y+s*1.03,x+s*1.1,y+s*.78); g.stroke('#C9352B',s*.035)
    c.restore()
    for d in(-1,1): g.ell(x+d*s*.64,y+s*.24,s*.13,s*.085,'#F4503F',.38)
def smile(g,x,y,s):
    c=g.c
    def m(): c.new_path(); c.move_to(x-s*.25,y); c.curve_to(x-s*.12,y+s*.045,x+s*.12,y+s*.045,x+s*.25,y); c.curve_to(x+s*.22,y+s*.31,x-s*.22,y+s*.31,x-s*.25,y); c.close_path()
    m(); g.fill('#2A1033'); c.save(); m(); c.clip(); g.ell(x,y+s*.27,s*.17,s*.12,'#FF6F61'); g.rect(x-s*.17,y-s*.02,s*.34,s*.075,'#FFFFFF',s*.02); c.restore(); m(); g.stroke('#2A1033',s*.03)
def face(g,x,y,s,look=(.18,-.2)): 
    for d in(-1,1): eye(g,x+d*s*.345,y-s*.20,s*.315,s*.355,*look,s)
    smile(g,x,y+s*.27,s)
def bgv(g,a='#7B4FE0',b='#24123F'): g.bg(b); g.c.set_source(rad(g,1024,820,1450,[(0,a,1),(1,b,1)])); g.c.paint()
def A(g,t): # helmet = the circle
    bgv(g,'#6E45D6','#1C0E38'); r=random.Random(4)
    for i in range(46): a=r.random()*tau; q=560+r.random()*330; g.circ(1024+cos(a)*q,1000+sin(a)*q,3+8*r.random()**2,'white',.75)
    head(g,1024,1230,650,1,1); face(g,1024,1210,650)
    g.ring(1024,1024,925,'#D9D0F2',150); g.ring(1024,1024,937,'#FFFFFF',112); g.ring(1024,1024,858,'#1C0E38',16,.35)
    for i in range(8): a=i*tau/8+tau/16; g.circ(1024+cos(a)*934,1024+sin(a)*934,20,'#B7A8DF')
    g.c.new_path(); g.c.arc(1024,1024,775,pi*1.10,pi*1.30); g.stroke('white',46,.6); g.c.new_path(); g.c.arc(1024,1024,775,pi*1.345,pi*1.375); g.stroke('white',46,.6)
def B(g,t): # clean close-up
    bgv(g); g.glow(1024,1100,1000,'#B79BFF',.55); head(g,1024,1310,800,1,1); face(g,1024,1282,800)
def Cc(g,t): # face fills everything
    g.bg('#FFBE38'); g.c.set_source(rad(g,1024,1024,1350,[(0,'#FFD873',1),(.5,'#FFBE38',1),(1,'#EE8A16',1)],760,600)); g.c.paint()
    for d in(-1,1): g.ell(1024+d*720,1210,130,88,'#F4503F',.35)
    face(g,1024,1000,1130)
for n,f in(('1 Explorer helmet',A),('2 Close-up',B),('3 Face only',Cc)):
    im=cv2.resize(render('x',f,1,N,N,0),(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1]; cv2.imwrite(f'out/logo2/{n}.png',im)
fs=['1 Explorer helmet','2 Close-up','3 Face only']; sheet=np.full((760,1500,3),255,np.uint8); sheet[380+200:]=24
def circ(im,s,bgc): 
    a=cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA); m=np.zeros((s*4,s*4),np.uint8); cv2.circle(m,(s*2,s*2),s*2-2,255,-1); m=cv2.resize(m,(s,s),interpolation=cv2.INTER_AREA)[...,None]/255.; return (a*m+bgc*(1-m)).astype(np.uint8)
for i,n in enumerate(fs):
    im=cv2.imread(f'out/logo2/{n}.png'); x=20+i*500; sheet[20:480,x:x+460]=circ(im,460,255)
    for s,yy,xx,b in((98,490-5,x,255),(48,505,x+130,255),(28,515,x+210,255),(98,620,x,24),(48,640,x+130,24),(28,650,x+210,24)): sheet[yy:yy+s,xx:xx+s]=circ(im,s,b)
cv2.imwrite('out/logo2/sheet.png',sheet)
