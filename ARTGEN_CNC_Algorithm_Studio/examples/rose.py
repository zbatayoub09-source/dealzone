def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    scale=min(width,height)*0.43
    for i in range(2400):
        t=2*math.pi*i/2400
        r=scale*math.cos(5*t)
        points.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return points
