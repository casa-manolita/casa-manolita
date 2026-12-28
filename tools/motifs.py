# Genera los símbolos SVG (flores, espiral, palmera, destello, ondas) que van en línea en site/index.html
import math
def closed(pts):
    n=len(pts); d='M%.0f %.0f'%pts[0]
    for i in range(n):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        d+='C%.0f %.0f %.0f %.0f %.0f %.0f'%(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    return d+'Z'
def openp(pts):
    d='M%.0f %.0f'%pts[0]
    for i in range(len(pts)-1):
        p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,len(pts)-1)]
        d+='C%.0f %.0f %.0f %.0f %.0f %.0f'%(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    return d
def flower(n,wob):
    pts=[]
    for i in range(n):
        a=2*math.pi*i/n; k=[1,.9,1.04,.94,1.02,.92,.98][i%7]; w=math.pi/n
        for t,r in ((-w,42),(-w*.5,84*k),(0,93*k),(w*.5,82*k)): pts.append((100+math.cos(a+t+wob)*r,100+math.sin(a+t+wob)*r))
    return closed(pts)
S=[]
S.append(f'<symbol id="flor" viewBox="0 0 200 200"><path d="{flower(6,.2)}"/></symbol>')
S.append(f'<symbol id="flor-7" viewBox="0 0 200 200"><path d="{flower(7,.5)}"/></symbol>')
sp=[(100+math.cos(a)*(6+a*4.15)*(1+.04*math.sin(a*1.7)),100+math.sin(a)*(6+a*4.15)) for a in [i*.6 for i in range(33)]]
S.append(f'<symbol id="espiral" viewBox="0 0 200 200"><path d="{openp(sp)}" fill="none" stroke="currentColor" stroke-width="13" stroke-linecap="round"/></symbol>')
# palmera
fr=''
for ang,L,dr in ((-172,92,46),(-146,98,30),(-114,92,8),(-78,94,4),(-44,100,24),(-14,94,44)):
    a=math.radians(ang); c=(150+math.cos(a)*L*.62,118+math.sin(a)*L*.95-14); e=(150+math.cos(a)*L*1.28,118+math.sin(a)*L+dr)
    def q(o,t):
        x=(1-t)**2*150+2*t*(1-t)*c[0]+t*t*e[0]; y=(1-t)**2*118+2*t*(1-t)*c[1]+t*t*e[1]
        dx=2*(1-t)*(c[0]-150)+2*t*(e[0]-c[0]); dy=2*(1-t)*(c[1]-118)+2*t*(e[1]-c[1]); l=math.hypot(dx,dy) or 1
        w=math.sin(math.pi*min(1,t*.93+.05))**.8*17*o; return (x-dy/l*w,y+dx/l*w)
    fr+=closed([q(1,t/6) for t in range(7)]+[q(-1,t/6) for t in range(5,0,-1)])
S.append(f'<symbol id="palmera" viewBox="0 0 300 340"><path d="{fr}"/><path d="M150 118C164 190 158 262 132 336" fill="none" stroke="currentColor" stroke-width="22" stroke-linecap="round"/></symbol>')
S.append('<symbol id="destello" viewBox="0 0 200 200"><path d="M102 8C108 68 128 90 192 98C132 108 110 130 100 192C92 132 70 110 8 102C68 92 92 70 102 8Z"/></symbol>')
w=''.join('M-20 %dC5 %d 25 %d 50 %dS95 %d 120 %dS165 %d 190 %dS215 %d 230 %d'%(y,y-34,y-34,y,y+34,y,y-34,y,y+20,y+10) for y in (30,76,122,168))
S.append(f'<symbol id="ondas" viewBox="0 0 200 200"><path d="{w}" fill="none" stroke="currentColor" stroke-width="13" stroke-linecap="round"/></symbol>')
open('motifs.svg','w').write('\n    '.join(S)); print(len('\n'.join(S)))
