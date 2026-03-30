import pygame,random, math, time
pygame.init()
W,H = 1000,700
s = pygame.display.set_mode((W,H), pygame.DOUBLEBUF|pygame.HWSURFACE)
c = pygame.time.Clock()
t0=time.time()
G,WHT=(0,255,0),(255,255,255)
msh =[]
for x in range(-10,11):
    for z in range(-10,11):
        msh.append([x*80,0,z*80,random.uniform(0,6.28)])
run = True
while run:
    t = time.time()-t0
    if t > 15:run = False
    for e in  pygame.event.get():
        if e.type == pygame.QUIT: run = False
    v_ov = pygame.Surface((W,H))
    v_ov.set_alpha(170)
    v_ov.fill([0,0,0])
    s.blit(v_ov,(0,0))
    sc = int(t//3.75)
    ra,rb = t*1.4,t*0.6
    f_p = []
    for i in range(len(msh)):
        lx,ly,lz,ph = msh[i]
        ly = math.sin(t*4+(lx+lz)*0.01)*120
        if sc >= 1:
            ang = t*2
            nx = lx*math.cos(ang)-ly*math.sin(ang)
            ny = lx*math.sin(ang)+ly*math.cos(ang)
            lx,ly = nx,ny
        rx = lx*math.cos(ra)-lz*math.sin(ra)
        rz = lx*math.sin(ra)+lz*math.cos(ra)
        ry = ly*math.cos(rb)-rz*math.sin(rb)
        rz = ly*math.sin(rb)+rz*math.cos(rb)
        if sc >= 3:
            z_m = 1+(t-11.25)*45
            rx.ry,rz = rx*z_m,ry*z_m.rz*z_m
        cz = rz + 1600
        v = 2800/max(1,cz)
        px,py = int(W/2 + rx*v), int(H/2+ry*v)
        f_p.append((px,py,v,lx,ly,lz))
    for i in range(len(f_p)):
        p1 = f_p[i]
        if i % 21 !=20 and i+1<len(f_p):
            p2 = f_p[i+1]
            d = math.hypot(p1[0]-p2[0],p1[1]-p2[1])
            if d < 450*p1[2]:
                cl = G if math.sin(t*10+(p1[3]+p1[5])*0.01)>0 else WHT
            pygame.draw.line(s,cl,(p1[0],p1[1]),(p2[0],p2[1]),max(1,int(4*p1[2])))
        if sc >= 2 and i%15==0:
            sz = int(12*p1[2])
            pygame.draw.rect(s,WHT,(p1[0]-sz,p1[1]-sz,sz*2,sz*2),1)
    if t > 14.994: s.fill(WHT)
    pygame.display.flip()
    c.tick(60)
pygame.quit()

