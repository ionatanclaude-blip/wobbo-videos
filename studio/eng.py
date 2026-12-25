import cairocffi as C, math, json, subprocess, os, sys, random
import numpy as np, cv2
from math import sin,cos,pi,tau,exp,hypot,atan2
P=dict(plum='#24123F',deep='#150A2B',vio='#5B3AA8',lav='#A78BEA',gold='#FFB627',org='#F48A1D',tom='#F4503F',mint='#5FE0B7',sky='#58B9F7',white='#F9F6FF',ice='#D8F1FF',mant='#D8493B',mant2='#B8353A',outc='#FF962B',inn='#FFE480',sea='#2C8FE0',land='#58C878',pink='#FF8FA8',grey='#8D84A6',brown='#7A4A35')
def rgb(h):
    h=P.get(h,h).lstrip('#'); return [int(h[i:i+2],16)/255 for i in (0,2,4)]
def mix(a,b,k):
    a,b=rgb(a),rgb(b); k=max(0,min(1,k)); return '#%02x%02x%02x'%tuple(round(255*(x+(y-x)*k)) for x,y in zip(a,b))
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ease(t,a=0,b=1): k=cl((t-a)/(b-a)); return k*k*(3-2*k)
def eout(t,a,b): k=cl((t-a)/(b-a)); return 1-(1-k)**3
def ein(t,a,b): k=cl((t-a)/(b-a)); return k**3
def pop(t,a,d=.45):
    k=cl((t-a)/d)
    if k<=0: return 0
    q=k-1; return 1+2.4*q**3+1.4*q*q
lerp=lambda a,b,k:a+(b-a)*k
_sc=C.Context.scale
def _safe(self,x,y=None):
    y=x if y is None else y; f=lambda v: v if abs(v)>1e-3 else 1e-3
    return _sc(self,f(x),f(y))
C.Context.scale=_safe
class G:
    def __init__(s,W,H): s.W,s.H=W,H; s.sf=C.ImageSurface(C.FORMAT_RGB24,W,H); s.c=C.Context(s.sf)
    def col(s,h,a=1): s.c.set_source_rgba(*rgb(h),a)
    def fill(s,h,a=1): s.col(h,a); s.c.fill()
    def stroke(s,h,w,a=1): s.col(h,a); s.c.set_line_width(w); s.c.set_line_cap(C.LINE_CAP_ROUND); s.c.set_line_join(C.LINE_JOIN_ROUND); s.c.stroke()
    def bg(s,a,b=None):
        g=C.LinearGradient(0,0,0,s.H); g.add_color_stop_rgb(0,*rgb(a)); g.add_color_stop_rgb(1,*rgb(b or a)); s.c.set_source(g); s.c.paint()
    def circ(s,x,y,r,h,a=1): 
        if r>0: s.c.new_path(); s.c.arc(x,y,r,0,tau); s.fill(h,a)
    def ring(s,x,y,r,h,w,a=1):
        if r>0: s.c.new_path(); s.c.arc(x,y,r,0,tau); s.stroke(h,w,a)
    def ell(s,x,y,rx,ry,h,a=1,rot=0):
        if rx<=0 or ry<=0: return
        s.c.save(); s.c.translate(x,y); s.c.rotate(rot); s.c.scale(rx,ry); s.c.new_path(); s.c.arc(0,0,1,0,tau); s.c.restore(); s.fill(h,a)
    def rect(s,x,y,w,h,col,r=0,a=1): s.rr(x,y,w,h,r); s.fill(col,a)
    def rr(s,x,y,w,h,r=0):
        c=s.c; c.new_path(); r=min(r,abs(w)/2,abs(h)/2)
        if r<=0: c.rectangle(x,y,w,h); return
        c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
    def line(s,pts,h,w,a=1):
        s.c.new_path()
        for p in pts: s.c.line_to(*p)
        s.stroke(h,w,a)
    def poly(s,pts,h,a=1):
        s.c.new_path()
        for p in pts: s.c.line_to(*p)
        s.c.close_path(); s.fill(h,a)
    def curve(s,p0,p1,p2,p3,h,w,a=1): s.c.new_path(); s.c.move_to(*p0); s.c.curve_to(*p1,*p2,*p3); s.stroke(h,w,a)
    def glow(s,x,y,r,h,a=.6):
        g=C.RadialGradient(x,y,0,x,y,r); q=rgb(h); g.add_color_stop_rgba(0,*q,a); g.add_color_stop_rgba(.4,*q,a*.4); g.add_color_stop_rgba(1,*q,0); s.c.set_source(g); s.c.new_path(); s.c.arc(x,y,r,0,tau); s.c.fill()
    def arrow(s,x0,y0,x1,y1,h,w=12,a=1):
        d=atan2(y1-y0,x1-x0); L=hypot(x1-x0,y1-y0); q=w*2.6
        if L<q: return
        bx,by=x1-cos(d)*q*.9,y1-sin(d)*q*.9; s.line([(x0,y0),(bx,by)],h,w,a)
        s.poly([(x1,y1),(x1-cos(d-.55)*q*1.35,y1-sin(d-.55)*q*1.35),(x1-cos(d+.55)*q*1.35,y1-sin(d+.55)*q*1.35)],h,a)
    def text(s,t,x,y,size,h='white',f='Lilita One',al=.5,sc=1,rot=0,out=None,ow=.16,a=1):
        if sc<=0 or a<=0: return
        c=s.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc)
        c.select_font_face(f,weight=C.FONT_WEIGHT_BOLD if 'Nunito' in f else C.FONT_WEIGHT_NORMAL); c.set_font_size(size); e=c.text_extents(t)
        c.new_path(); c.move_to(-e[4]*al,size*.35); c.text_path(t)
        if out: s.col(out,a); c.set_line_width(size*ow); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke_preserve()
        s.fill(h,a); c.restore()
    def tw(s,t,size,f='Lilita One'):
        s.c.select_font_face(f,weight=C.FONT_WEIGHT_BOLD if 'Nunito' in f else C.FONT_WEIGHT_NORMAL); s.c.set_font_size(size); return s.c.text_extents(t)[4]
    def tag(s,t,x,y,size,bgc='gold',fg='plum',sc=1,rot=0):
        if sc<=0: return
        w=s.tw(t,size)+size*1.0; h=size*1.55
        s.c.save(); s.c.translate(x,y); s.c.rotate(rot); s.c.scale(sc,sc); s.rect(-w/2,-h/2+size*.12,w,h,'deep',size*.35,.45); s.rect(-w/2,-h/2,w,h,bgc,size*.35); s.text(t,0,0,size,fg); s.c.restore()
    def stars(s,t,n=90,seed=1,dy=0,a=1):
        r=random.Random(seed)
        for i in range(n):
            x,y,z=r.random()*s.W,(r.random()*s.H+dy)%s.H,r.random(); s.circ(x,y,1.2+2.6*z*z,'white',a*(.35+.35*sin(t*1.5+i)*z+.2*z))
    # ---- Wobbo -----------------------------------------------------------
    def wobbo(s,x,y,sc=1,rot=0,t=0,mood='happy',look=(0,0),arms=(.5,.5),legs=(0,0),helmet=0,sq=0,wind=0,run=None,flip=1):
        """origin = body centre. feet at about y+118*sc. arms: 0 down .. 1 up. wind: scarf/antenna drag (>0 = falling down)"""
        c=s.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc*flip*(1+sq),sc*(1-sq)); W=wind
        # legs
        for i,sd in enumerate((-1,1)):
            sw=legs[i]; 
            if run is not None: sw=sin(run+i*pi)*.9
            hx=sd*26; kx,ky=hx+sw*22,86; fx,fy=hx+sw*46,112-abs(sw)*10-(max(0,cos(run+i*pi))*18 if run is not None else 0)
            if W: fx,fy=hx+sd*10+sin(t*17+i*2)*8, 108-W*8+sin(t*15+i)*6
            s.curve((hx,58),(hx,80),(kx,ky),(fx,fy),'#C9661C',15); s.ell(fx+8,fy+3,21,12,'tom')
        # antenna
        ax=sin(t*3)*7; ay=-134-W*26+ (sin(t*21)*4 if W else 0)
        s.curve((0,-78),(2,-100),(ax*.4,-112),(ax,ay),'#C9661C',8); s.circ(ax,ay,13,'tom'); s.circ(ax-4,ay-4,4,'white',.7)
        # back arm
        def arm(sd,up):
            an=lerp(1.15,-1.05,up)+(sin(t*16+sd)*.12 if W else sin(t*2.2+sd)*.05)
            if run is not None: an=.6+sin(run+(0 if sd>0 else pi))*.7
            ex,ey=sd*(62+cos(an)*54),8+sin(an)*54
            s.curve((sd*58,8),(sd*(72),14),(sd*(62+cos(an)*30),8+sin(an)*40+8),(ex,ey),'#C9661C',14); s.circ(ex,ey,13,'gold')
        arm(-1,arms[0]); arm(1,arms[1])
        # body
        def body():
            c.new_path(); c.move_to(0,-86); c.curve_to(50,-86,76,-34,76,8); c.curve_to(76,52,44,74,0,74); c.curve_to(-44,74,-76,52,-76,8); c.curve_to(-76,-34,-50,-86,0,-86); c.close_path()
        body(); s.fill('gold'); c.save(); body(); c.clip(); s.ell(-26,-20,104,104,'#FFC955',.9); 
        s.ell(0,70,48,34,'#FFE3A0'); 
        c.restore()
        # scarf
        c.save(); body(); c.clip(); s.rect(-90,30,180,20,'tom'); c.restore()
        fl=sin(t*12)*8 if W else sin(t*2.5)*4
        sx=-62; s.c.new_path(); c.move_to(sx,34); 
        if W: c.curve_to(sx-30,20,sx-24+fl,-40*W,sx-34-fl,-92*W); c.line_to(sx-12-fl,-96*W); c.curve_to(sx-4+fl,-40*W,sx-4,20,sx+10,48)
        else: c.curve_to(sx-26,34,sx-46,52+fl,sx-62,56+fl); c.line_to(sx-56,78+fl); c.curve_to(sx-38,72+fl,sx-18,62,sx+8,50)
        c.close_path(); s.fill(mix('tom','plum',.15))
        # face
        bl=1
        k=(t+.7)%3.1
        if k<.14 and mood!='dizzy': bl=abs(k-.07)/.07
        lx,ly=look
        for sd in(-1,1):
            ex,ey=sd*25+lx*7,-24+ly*6; er=22 if mood not in('scared','wow') else 26
            if mood=='dizzy': 
                s.line([(ex-13,ey-13),(ex+13,ey+13)],'plum',7); s.line([(ex+13,ey-13),(ex-13,ey+13)],'plum',7); continue
            if mood=='joy':
                c.new_path(); c.arc(ex,ey+6,15,pi,tau); s.stroke('plum',7); continue
            s.ell(ex,ey,er,er*max(.08,bl)*1.08,'white')
            if bl>.3: s.ell(ex+lx*9,ey+ly*10,11 if mood!='scared' else 7,(12 if mood!='scared' else 7)*bl,'plum'); s.circ(ex+lx*9-4,ey+ly*10-4,3.6,'white')
            if mood in('worry','scared'): s.line([(ex-sd*13,ey-37),(ex+sd*13,ey-29)],'plum',6)
            if mood=='smug': s.line([(ex-15,ey-15),(ex+15,ey-15)],'#FFC955',16); s.line([(ex-17,ey-9),(ex+17,ey-9)],'plum',6)
        mx,my=lx*8,10+ly*4
        if mood in('happy','smug'): c.new_path(); c.arc(mx,my-6,15,.25,pi-.25); s.stroke('plum',6.5)
        elif mood=='joy': c.new_path(); c.arc(mx,my-6,18,0,pi); c.close_path(); s.fill('plum'); s.ell(mx,my+6,9,5,'tom')
        elif mood in('scared','wow'): s.ell(mx,my+3,11,14+sin(t*20)*1.5,'plum'); s.ell(mx,my+10,7,5,'tom')
        elif mood=='worry': c.new_path(); c.arc(mx,my+12,13,pi+.35,tau-.35); s.stroke('plum',6.5)
        elif mood=='dizzy': s.line([(mx-15,my+4),(mx-7,my-2),(mx+1,my+4),(mx+9,my-2),(mx+16,my+4)],'plum',6)
        s.ell(-50,4,10,7,'tom',.35); s.ell(50,4,10,7,'tom',.35)
        if helmet>0:
            c.save(); c.translate(0,-34); c.scale(helmet,helmet); s.circ(0,0,92,'sky',.2); s.ring(0,0,92,'white',8,.95); c.new_path(); c.arc(0,0,74,pi*1.08,pi*1.36); s.stroke('white',9,.75); s.rect(-60,74,120,20,'white',10); c.restore()
        c.restore()
    # ---- Earth ----------------------------------------------------------
    def globe(s,x,y,R,spin=0):
        c=s.c; s.circ(x,y,R*1.05,'sky',.25); s.circ(x,y,R,'sea'); c.save(); c.new_path(); c.arc(x,y,R,0,tau); c.clip()
        B=[(0,-.35,.34,.26),(.18,.05,.22,.3),(.9,-.45,.42,.2),(1.05,-.1,.2,.16),(1.5,.35,.2,.13),(-.8,-.3,.26,.24),(-.65,.2,.17,.34),(-1.9,.1,.25,.2)]
        for lo,la,rx,ry in B:
            a=(lo+spin+pi)%tau-pi
            if abs(a)<1.75: s.ell(x+sin(a)*R*.95,y+la*R,rx*R*max(.06,cos(a)+.12),ry*R,'land',1,.3*sin(lo*5))
        s.ell(x,y-R*.98,R*.42,R*.13,'white'); s.ell(x,y+R*.98,R*.5,R*.14,'white')
        s.ell(x+R*.45,y+R*.35,R*1.25,R*1.25,'white',0); c.new_path(); c.arc(x,y,R,0,tau); c.arc_negative(x-R*.28,y-R*.2,R*1.08,tau,0); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); s.fill('deep',.28); c.set_fill_rule(C.FILL_RULE_WINDING); c.restore()
    def cut(s,x,y,R,t=0,tun=0,tw=.075,tc='plum',ice=0,glowk=0):
        c=s.c; s.circ(x,y,R*1.045,'sky',.25); s.circ(x,y,R,'sea')
        for a0,a1 in((-2.6,-1.75),(-1.2,-.35),(.15,.8),(1.9,2.7),(3.0,3.3)): c.new_path(); c.arc(x,y,R*.985,a0,a1); c.set_line_cap(C.LINE_CAP_BUTT); s.col('land'); c.set_line_width(R*.035); c.stroke()
        for a0,a1 in((-pi/2-.22,-pi/2+.22),(pi/2-.3,pi/2+.3)): c.new_path(); c.arc(x,y,R*.99,a0,a1); s.col('white'); c.set_line_width(R*.035); c.stroke()
        s.circ(x,y,R*.965,'brown'); s.circ(x,y,R*.945,'mant2'); s.circ(x,y,R*.86,'mant'); s.circ(x,y,R*.70,'#E45E42'); s.circ(x,y,R*.546,'outc'); s.circ(x,y,R*.36,'#FFAE45'); s.glow(x,y,R*.5,'inn',.7); s.circ(x,y,R*(.19+.004*sin(t*4)),'inn')
        r=random.Random(5)
        for i in range(26):
            a=r.random()*tau; q=.58+.33*r.random(); s.ell(x+cos(a)*R*q,y+sin(a)*R*q,R*.022,R*.012,'mant2',.6,a)
        if ice: # south cap, exaggerated
            c.new_path(); c.arc(x,y,R*(1+.10*ice),pi/2-.34,pi/2+.34); c.arc_negative(x,y,R*.965,pi/2+.42,pi/2-.42); c.close_path(); s.fill('white'); 
        if tun>0:
            w=R*tw; y0=y-R*1.0; L=R*(2+.1*ice)*tun
            if glowk: s.rect(x-w*.5-8,y0,w+16,L,'mint',4,glowk)
            s.rect(x-w/2,y0-2,w,L+4,tc,3)
    def rock(s,x0,x1,off,cA,cB,H=None,seed=3,side=1):
        """vertical tunnel wall between x0..x1, scrolled by off"""
        H=H or s.H; s.rect(x0,0,x1-x0,H,cA); r=random.Random(seed); per=1500
        for i in range(34):
            bx=x0+r.random()*(x1-x0); by=(r.random()*per-off)%per-150; s.ell(bx,by,30+50*r.random(),16+26*r.random(),cB,.55,r.random()*.8)
        e=x1 if side>0 else x0
        pts=[(e,-200)]
        for i in range(24):
            q=random.Random(seed*100+i).random(); pts.append((e+side*(8+20*q),(i*per/20-off%(per/20)*1)-75))
        pts.append((e,H+200)); s.poly(pts,mix(cA,'deep',.35))
FPS=30
D=json.load(open('durs.json')) if os.path.exists('durs.json') else {}
from script import S
GAP={}
def timing(v,sc,lead=.35,gap=.26,tail=.45):
    ss=dict(S[v])[sc]; cu=[];x=lead
    for i in range(len(ss)):
        g=GAP.get((v,sc,i),0); x+=g; cu.append(x); x+=D[f'{v}_{sc}_{i}']+gap
    return cu,x-gap+tail
def render(name,fn,dur,W,H,still=None):
    g=G(W,H); n=round(dur*FPS)
    def frame(t):
        g.c.identity_matrix(); g.c.reset_clip(); fn(g,t); g.sf.flush()
        return cv2.cvtColor(np.frombuffer(g.sf.get_data(),np.uint8).reshape(H,g.sf.get_stride()//4,4)[:,:W],cv2.COLOR_BGRA2RGB)
    if still is not None: return frame(still)
    tmp=f'scenes/{name}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(tmp,f'scenes/{name}.mp4')
