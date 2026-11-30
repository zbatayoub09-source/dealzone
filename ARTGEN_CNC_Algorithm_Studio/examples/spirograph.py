def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    R,r,d=min(width,height)*0.34,min(width,height)*0.105,min(width,height)*0.22
    for i in range(5000):
        t=20*math.pi*i/5000
        x=cx+(R-r)*math.cos(t)+d*math.cos((R-r)*t/r)
        y=cy+(R-r)*math.sin(t)-d*math.sin((R-r)*t/r)
        points.append((x,y))
    return points
