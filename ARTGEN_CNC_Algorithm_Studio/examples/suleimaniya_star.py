def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    scale=min(width,height)*0.43

    # Six-point Suleimaniya-style star outline
    for i in range(12):
        angle=2*math.pi*i/12-math.pi/2
        radius=scale if i%2==0 else scale*0.50
        x=cx+radius*math.cos(angle)
        y=cy+radius*math.sin(angle)
        points.append((x,y))

    points.append(points[0])
    return points
