#!/usr/bin/env python3
# Islamic Door Studio - standalone companion for ARTGEN CNC Algorithm Studio
# Pure Python + Tkinter. DXF R12 classic POLYLINE output in millimetres.
import math
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

TAU=2*math.pi
def polygon(points):
    out=[]
    for x,y in points:
        p=(round(float(x),4),round(float(y),4))
        if not out or math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>0.001: out.append(p)
    if len(out)>1 and math.hypot(out[0][0]-out[-1][0],out[0][1]-out[-1][1])<0.001: out.pop()
    if len(out)<3:return None
    area=sum(out[i][0]*out[(i+1)%len(out)][1]-out[(i+1)%len(out)][0]*out[i][1] for i in range(len(out)))/2
    return out if abs(area)>0.01 else None
def add(paths,pts,layer="ORNAMENT"):
    p=polygon(pts)
    if p: paths.append((layer,p))
def polar(cx,cy,r,a): return (cx+r*math.cos(a),cy+r*math.sin(a))
def regular(cx,cy,r,n,rot=0): return [polar(cx,cy,r,rot+TAU*i/n) for i in range(n)]
def star(cx,cy,outer,inner,n=8,rot=0):
    return [polar(cx,cy,outer if i%2==0 else inner,rot+math.pi*i/n) for i in range(2*n)]
def rect(x1,y1,x2,y2): return [(x1,y1),(x2,y1),(x2,y2),(x1,y2)]
def leaf(cx,cy,length,width,angle,steps=14):
    ux,uy=math.cos(angle),math.sin(angle); nx,ny=-uy,ux; pts=[]
    for i in range(steps+1):
        t=i/steps; s=width*math.sin(math.pi*t)/2
        pts.append((cx+ux*length*t+nx*s,cy+uy*length*t+ny*s))
    for i in range(steps,-1,-1):
        t=i/steps; s=width*math.sin(math.pi*t)/2
        pts.append((cx+ux*length*t-nx*s,cy+uy*length*t-ny*s))
    return pts
def arch_outline(x0,y0,x1,y1,ratio=.48,steps=48):
    w=x1-x0; h=y1-y0; r=min(w*.5,h*ratio); spring=y1-r
    pts=[(x0,y0),(x1,y0),(x1,spring)]
    for i in range(steps+1):
        a=math.pi*i/steps; pts.append((x0+w/2+r*math.cos(a),spring+r*math.sin(a)))
    pts.append((x0,y0)); return pts
def scaled(pts,cx,cy,s): return [(cx+(x-cx)*s,cy+(y-cy)*s) for x,y in pts]
def add_rosette(paths,cx,cy,r,rot,complexity):
    for k in range(max(1,min(4,complexity))):
        rr=r*(1-.19*k)
        add(paths,star(cx,cy,rr,rr*.48,8,rot+k*math.pi/8))
        add(paths,regular(cx,cy,rr*.67,8,rot+math.pi/8+k*math.pi/8))
    add(paths,regular(cx,cy,r*.19,8,rot))
def add_girih(paths,cx,cy,r,rot,complexity):
    n=10; add(paths,regular(cx,cy,r,n,rot)); add(paths,star(cx,cy,r*.92,r*.55,n,rot+math.pi/n))
    v=regular(cx,cy,r,n,rot)
    for i in range(n):
        a,b=v[i],v[(i+1)%n]; mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
        inn=(cx+(mid[0]-cx)*.70,cy+(mid[1]-cy)*.70); add(paths,[a,mid,inn])
    if complexity>=3:add(paths,regular(cx,cy,r*.38,5,rot))
def add_floral(paths,cx,cy,r,rot,complexity):
    count=max(8,min(16,8+2*complexity))
    for i in range(count):
        a=rot+TAU*i/count; x,y=polar(cx,cy,r*.18,a); add(paths,leaf(x,y,r*.72,r*.22,a))
        if complexity>=3:
            x,y=polar(cx,cy,r*.42,a+math.pi/count); add(paths,leaf(x,y,r*.36,r*.12,a+math.pi/count,10))
    add(paths,star(cx,cy,r*.24,r*.12,8,rot))
def add_lattice(paths,x0,y0,x1,y1,cols,rows,rot,complexity):
    cw=(x1-x0)/cols; ch=(y1-y0)/rows; rr=min(cw,ch)*.39
    for ix in range(cols):
        for iy in range(rows):
            x=x0+(ix+.5)*cw; y=y0+(iy+.5)*ch
            add(paths,star(x,y,rr,rr*(.43 if complexity>2 else .50),8,rot))
            add(paths,regular(x,y,rr*.62,4,rot+math.pi/4))
            if complexity>=3:add(paths,regular(x,y,rr*.28,8,rot))
STYLES=["Moroccan 8-Fold Door","Andalusian Interlace Door","Persian Girih Arch Door","Ottoman Floral Door","Muqarnas Crown Door","Zellige Tile Door","Three-Panel Carved Door","Double-Leaf Door"]
def build_design(style,w,h,cols,rows,rotation,complexity,rail):
    p=[]; m=max(12,min(w,h)*.035); outer=arch_outline(m,m,w-m,h-m)
    add(p,outer,"FRAME"); cx,cy=w/2,h/2; add(p,scaled(outer,cx,cy,.91),"FRAME")
    ar=min((w-2*m)*.5,(h-2*m)*.48); spring=h-m-ar
    left=m+(w-2*m)*.10; right=w-m-(w-2*m)*.10; bottom=m+(h-2*m)*.08; top=spring-h*.035
    if top<=bottom:top=bottom+(h-2*m)*.55
    add(p,rect(left,bottom,right,top),"FRAME")
    q=max(5,rail*.65); add(p,rect(left+q,bottom+q,right-q,top-q),"FRAME")
    rot=math.radians(rotation); crown_y=min(h-m-ar*.18,top+ar*.36); crown_r=min(w*.12,ar*.28)
    if style=="Moroccan 8-Fold Door":
        add_rosette(p,cx,crown_y,crown_r,rot,complexity); add_lattice(p,left+2*q,bottom+2*q,right-2*q,top-2*q,cols,rows,rot,complexity)
    elif style=="Andalusian Interlace Door":
        add_rosette(p,cx,crown_y,crown_r*.92,rot,complexity); add_lattice(p,left+2*q,bottom+2*q,right-2*q,top-2*q,cols,rows,rot+math.pi/8,complexity)
    elif style=="Persian Girih Arch Door":
        add_girih(p,cx,crown_y,crown_r,rot,complexity); cw=(right-left)/cols; ch=(top-bottom)/rows
        for ix in range(cols):
            for iy in range(rows):add_girih(p,left+(ix+.5)*cw,bottom+(iy+.5)*ch,min(cw,ch)*.37,rot,complexity)
    elif style=="Ottoman Floral Door":
        add_floral(p,cx,crown_y,crown_r,rot,complexity); cw=(right-left)/cols; ch=(top-bottom)/rows
        for ix in range(cols):
            for iy in range(rows):add_floral(p,left+(ix+.5)*cw,bottom+(iy+.5)*ch,min(cw,ch)*.36,rot,complexity)
    elif style=="Muqarnas Crown Door":
        for k in range(1,6+complexity):add(p,scaled(outer,cx,cy,.90-k*.065),"ORNAMENT")
        add_lattice(p,left+2*q,bottom+2*q,right-2*q,top-2*q,cols,rows,rot,complexity); add_rosette(p,cx,crown_y,crown_r*.65,rot,complexity)
    elif style=="Zellige Tile Door":
        cw=(right-left)/cols; ch=(top-bottom)/rows
        for ix in range(cols):
            for iy in range(rows):
                x=left+(ix+.5)*cw; y=bottom+(iy+.5)*ch; rr=min(cw,ch)*.40
                add(p,regular(x,y,rr,4,rot+math.pi/4)); add(p,star(x,y,rr*.90,rr*.46,8,rot))
                if complexity>=3:add(p,regular(x,y,rr*.52,8,rot+math.pi/8))
        add_rosette(p,cx,crown_y,crown_r*.78,rot,complexity)
    elif style=="Three-Panel Carved Door":
        ph=(top-bottom)/3
        for j in range(3):
            y0=bottom+j*ph; y1=y0+ph; add(p,rect(left+2*q,y0+q,right-2*q,y1-q),"FRAME")
            r=min(w*.11,ph*.34); yy=(y0+y1)/2
            if j==0:add_floral(p,cx,yy,r,rot,complexity)
            elif j==1:add_rosette(p,cx,yy,r,rot,complexity)
            else:add_girih(p,cx,yy,r,rot,complexity)
    elif style=="Double-Leaf Door":
        mid=w/2; add(p,[(mid,m+q),(mid,h-m-q)],"FRAME")
        for side in (0,1):
            sx=left if side==0 else mid; ex=mid if side==0 else right
            add(p,rect(sx+q,bottom+q,ex-q,top-q),"FRAME")
            add_rosette(p,(sx+ex)/2,crown_y,crown_r*.70,rot,complexity)
            add_lattice(p,sx+2*q,bottom+2*q,ex-2*q,top-2*q,max(1,cols//2),rows,rot,complexity)
    return p
def dedupe(paths):
    seen=set(); out=[]
    for layer,pts in paths:
        p=polygon(pts)
        if not p:continue
        key=(layer,min(tuple(p),tuple(reversed(p))))
        if key not in seen:seen.add(key);out.append((layer,p))
    return out
def write_dxf(filename,paths):
    lines=["0","SECTION","2","HEADER","9","$ACADVER","1","AC1009","9","$INSUNITS","70","4","0","ENDSEC",
           "0","SECTION","2","TABLES","0","TABLE","2","LAYER","70","2",
           "0","LAYER","2","FRAME","70","0","62","7","6","CONTINUOUS",
           "0","LAYER","2","ORNAMENT","70","0","62","7","6","CONTINUOUS","0","ENDTAB","0","ENDSEC",
           "0","SECTION","2","ENTITIES"]
    for layer,pts in paths:
        lines+=["0","POLYLINE","8",layer,"66","1","70","1","10","0","20","0","30","0"]
        for x,y in pts:lines+=["0","VERTEX","8",layer,"10",f"{x:.4f}","20",f"{y:.4f}","30","0"]
        lines+=["0","SEQEND","8",layer]
    lines+=["0","ENDSEC","0","EOF"]
    with open(filename,"w",encoding="ascii",newline="\n") as f:f.write("\n".join(lines)+"\n")
def write_svg(filename,paths,w,h):
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">','<rect width="100%" height="100%" fill="white"/>']
    for layer,pts in paths:
        xy=" ".join(f"{x:.3f},{h-y:.3f}" for x,y in pts); s.append(f'<polygon points="{xy}" fill="none" stroke="#202020" stroke-width="0.65"/>')
    s.append("</svg>")
    with open(filename,"w",encoding="utf-8") as f:f.write("\n".join(s))
class DoorStudio:
    def __init__(self,root):
        self.root=root; root.title("ARTGEN CNC - Islamic Door Studio"); root.geometry("1220x790"); root.minsize(980,650)
        self.paths=[]; self.width=tk.StringVar(value="900"); self.height=tk.StringVar(value="2100"); self.style=tk.StringVar(value=STYLES[0])
        self.cols=tk.StringVar(value="3"); self.rows=tk.StringVar(value="5"); self.rotation=tk.StringVar(value="0"); self.complexity=tk.StringVar(value="3"); self.rail=tk.StringVar(value="18")
        self.status=tk.StringVar(value="Ready - choose a door style and press Generate"); self.build()
    def build(self):
        top=ttk.Frame(self.root,padding=10); top.pack(fill="x")
        ttk.Label(top,text="Door design",font=("Segoe UI",12,"bold")).grid(row=0,column=0,sticky="w",padx=4,pady=4)
        ttk.Combobox(top,textvariable=self.style,values=STYLES,state="readonly",width=28).grid(row=0,column=1,sticky="w",padx=4)
        ttk.Label(top,text="Width mm").grid(row=0,column=2,padx=(14,3)); ttk.Entry(top,textvariable=self.width,width=9).grid(row=0,column=3)
        ttk.Label(top,text="Height mm").grid(row=0,column=4,padx=(10,3)); ttk.Entry(top,textvariable=self.height,width=9).grid(row=0,column=5)
        labels=[("Columns",self.cols),("Rows",self.rows),("Rotation °",self.rotation),("Complexity 1-4",self.complexity),("Frame rail mm",self.rail)]
        for i,(lab,var) in enumerate(labels):
            row=1 if i<3 else 2; col=(i*2 if i<3 else (i-3)*2)
            ttk.Label(top,text=lab).grid(row=row,column=col,padx=4,pady=6,sticky="w"); ttk.Entry(top,textvariable=var,width=8).grid(row=row,column=col+1,sticky="w")
        ttk.Button(top,text="Standard 900×2100",command=lambda:self.preset(900,2100)).grid(row=2,column=4,padx=2)
        ttk.Button(top,text="Wide 1000×2200",command=lambda:self.preset(1000,2200)).grid(row=2,column=5,padx=2)
        body=ttk.Panedwindow(self.root,orient="horizontal"); body.pack(fill="both",expand=True,padx=10,pady=6)
        side=ttk.Frame(body,padding=8); view=ttk.Frame(body,padding=8); body.add(side,weight=0); body.add(view,weight=1)
        ttk.Label(side,text="TOOLS",font=("Segoe UI",11,"bold")).pack(anchor="w",pady=(0,8))
        ttk.Button(side,text="Generate design",command=self.generate).pack(fill="x",pady=3)
        ttk.Button(side,text="Export DXF for Aspire",command=self.export_dxf).pack(fill="x",pady=3)
        ttk.Button(side,text="Save SVG preview",command=self.export_svg).pack(fill="x",pady=3)
        ttk.Button(side,text="Clear preview",command=self.clear).pack(fill="x",pady=3)
        ttk.Separator(side).pack(fill="x",pady=10); ttk.Label(side,text="8 door families",font=("Segoe UI",10,"bold")).pack(anchor="w")
        for st in STYLES:ttk.Label(side,text="• "+st,wraplength=190).pack(anchor="w",pady=2)
        ttk.Label(side,text="DXF contains closed polylines in mm. No G-code is generated.",foreground="#555",wraplength=190).pack(anchor="w",pady=(14,4))
        ttk.Label(view,text="2D vector preview",font=("Segoe UI",11,"bold")).pack(anchor="w")
        self.canvas=tk.Canvas(view,bg="#f7f7f5",highlightthickness=1,highlightbackground="#bbb"); self.canvas.pack(fill="both",expand=True,pady=6)
        ttk.Label(self.root,textvariable=self.status,relief="sunken",padding=6).pack(fill="x")
    def preset(self,w,h):self.width.set(str(w));self.height.set(str(h));self.generate()
    def values(self):
        w=float(self.width.get());h=float(self.height.get());c=int(self.cols.get());r=int(self.rows.get());rot=float(self.rotation.get());co=int(self.complexity.get());rail=float(self.rail.get())
        if not(250<=w<=3000 and 500<=h<=5000):raise ValueError("Width 250-3000 mm; height 500-5000 mm.")
        if not(1<=c<=8 and 1<=r<=12):raise ValueError("Columns 1-8 and rows 1-12.")
        if not(1<=co<=4):raise ValueError("Complexity must be 1-4.")
        if not(2<=rail<=100):raise ValueError("Frame rail must be 2-100 mm.")
        return w,h,c,r,rot,co,rail
    def generate(self):
        try:
            w,h,c,r,rot,co,rail=self.values(); paths=dedupe(build_design(self.style.get(),w,h,c,r,rot,co,rail))
            if not paths:raise ValueError("No valid geometry generated.")
            self.paths=paths;self.draw();nf=sum(1 for layer,_ in paths if layer=="FRAME")
            self.status.set(f"Generated {len(paths)} closed vectors | frame {nf} | ornament {len(paths)-nf} | {w:g} × {h:g} mm")
        except Exception as e:
            self.paths=[];self.canvas.delete("all");messagebox.showerror("Design error",str(e));self.status.set("Generation failed")
    def draw(self):
        self.canvas.delete("all");self.root.update_idletasks();w,h,*_=self.values()
        cw=max(100,self.canvas.winfo_width());ch=max(100,self.canvas.winfo_height());pad=28;s=min((cw-2*pad)/w,(ch-2*pad)/h);ox=(cw-w*s)/2;oy=(ch-h*s)/2
        self.canvas.create_rectangle(ox,oy,ox+w*s,oy+h*s,outline="#777",width=2)
        for layer,pts in self.paths:
            xy=[]
            for x,y in pts:xy.extend((ox+x*s,oy+(h-y)*s))
            xy.extend(xy[:2]);self.canvas.create_line(*xy,fill="#7a4b20" if layer=="FRAME" else "#183f68",width=1)
    def ensure(self):
        if not self.paths:self.generate()
        return bool(self.paths)
    def export_dxf(self):
        if not self.ensure():return
        fn=filedialog.asksaveasfilename(defaultextension=".dxf",filetypes=[("DXF R12","*.dxf")])
        if not fn:return
        try:
            write_dxf(fn,self.paths);self.status.set("DXF exported - inspect vectors and toolpaths in Aspire.")
            messagebox.showinfo("DXF ready","Exported in millimetres with closed polylines. Check dimensions, intersections and toolpaths in Aspire before cutting.")
        except Exception as e:messagebox.showerror("Export error",str(e))
    def export_svg(self):
        if not self.ensure():return
        w,h,*_=self.values();fn=filedialog.asksaveasfilename(defaultextension=".svg",filetypes=[("SVG preview","*.svg")])
        if not fn:return
        try:write_svg(fn,self.paths,w,h);self.status.set("SVG preview saved")
        except Exception as e:messagebox.showerror("Export error",str(e))
    def clear(self):self.paths=[];self.canvas.delete("all");self.status.set("Preview cleared")
if __name__=="__main__":
    root=tk.Tk();DoorStudio(root);root.mainloop()
