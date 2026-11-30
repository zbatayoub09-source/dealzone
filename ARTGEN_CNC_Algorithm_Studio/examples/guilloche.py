def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    for i in range(5000):
        t=24*math.pi*i/5000
        r=min(width,height)*(0.25+0.055*math.sin(17*t))
        points.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return points
