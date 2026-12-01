import ast, math, tkinter as tk
from tkinter import ttk, filedialog, messagebox

EXAMPLES = {
"Suleimaniya 6-point Star": """def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    scale=min(width,height)*0.43
    for i in range(12):
        t=2*math.pi*i/12-math.pi/2
        r=scale if i%2==0 else scale*0.50
        points.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    points.append(points[0])
    return points
""",
"Islamic 8-point Star": """def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    scale=min(width,height)*0.43
    for i in range(16):
        t=2*math.pi*i/16-math.pi/2
        r=scale if i%2==0 else scale*0.42
        x=cx+r*math.cos(t)
        y=cy+r*math.sin(t)
        points.append((x,y))
    points.append(points[0])
    return points
""",
"Rose": """def generate(width, height):
    points=[]
    cx, cy=width/2, height/2
    scale=min(width,height)*0.43
    for i in range(2400):
        t=2*math.pi*i/2400
        r=scale*math.cos(5*t)
        points.append((cx+r*math.cos(t), cy+r*math.sin(t)))
    return points
""",
"Spirograph": """def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    R,r,d=min(width,height)*0.34,min(width,height)*0.105,min(width,height)*0.22
    for i in range(5000):
        t=20*math.pi*i/5000
        x=cx+(R-r)*math.cos(t)+d*math.cos((R-r)*t/r)
        y=cy+(R-r)*math.sin(t)-d*math.sin((R-r)*t/r)
        points.append((x,y))
    return points
""",
"Guilloche": """def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    for i in range(5000):
        t=24*math.pi*i/5000
        r=min(width,height)*(0.25+0.055*math.sin(17*t))
        points.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return points
""",
"Hypotrochoid": """def generate(width, height):
    points=[]
    cx,cy=width/2,height/2
    R,r,d=min(width,height)*0.36,min(width,height)*0.11,min(width,height)*0.24
    for i in range(6000):
        t=18*math.pi*i/6000
        x=cx+(R-r)*math.cos(t)+d*math.cos((R-r)*t/r)
        y=cy+(R-r)*math.sin(t)-d*math.sin((R-r)*t/r)
        points.append((x,y))
    return points
"""
}
SAFE_NAMES={"generate","width","height","points","cx","cy","scale","t","r","x","y","R","d","i","math","range","min","max","abs","len"}
ALLOWED=(ast.Module,ast.FunctionDef,ast.arguments,ast.arg,ast.Assign,ast.Name,ast.Load,ast.Store,ast.Call,ast.Attribute,ast.For,ast.Expr,ast.Return,ast.Constant,ast.BinOp,ast.UnaryOp,ast.Add,ast.Sub,ast.Mult,ast.Div,ast.Pow,ast.Mod,ast.USub,ast.UAdd,ast.Tuple,ast.List,ast.IfExp,ast.Compare,ast.Eq,ast.If,ast.Subscript)

def calculate(source,w,h):
    # The studio already provides the math module. Ignore a harmless top-level
    # "import math" so users can paste complete standalone algorithms.
    cleaned=[]
    for line in source.splitlines():
        if line.strip()=="import math":
            continue
        cleaned.append(line)
    source="\n".join(cleaned)
    tree=ast.parse(source,mode="exec")
    for n in ast.walk(tree):
        if not isinstance(n,ALLOWED): raise ValueError("تعليمة غير مسموحة: "+type(n).__name__)
        if isinstance(n,ast.Name) and (n.id.startswith("__") or n.id not in SAFE_NAMES): raise ValueError("اسم غير مسموح: "+n.id)
        if isinstance(n,ast.Attribute):
            math_attr = isinstance(n.value,ast.Name) and n.value.id=="math" and n.attr in {"sin","cos","tan","sqrt","pi","exp","log","atan2"}
            list_append = isinstance(n.value,ast.Name) and n.value.id=="points" and n.attr=="append"
            if not (math_attr or list_append): raise ValueError("استعمل فقط دوال math المسموحة و points.append")
        if isinstance(n,ast.Call):
            fn=n.func.id if isinstance(n.func,ast.Name) else None
            if fn not in {"range","min","max","abs","len"} and not (isinstance(n.func,ast.Attribute) and ((isinstance(n.func.value,ast.Name) and n.func.value.id=="math") or (isinstance(n.func.value,ast.Name) and n.func.value.id=="points" and n.func.attr=="append"))): raise ValueError("استدعاء دالة غير مسموح")
            if fn=="range" and n.args and isinstance(n.args[0],ast.Constant) and isinstance(n.args[0].value,int) and n.args[0].value>10000: raise ValueError("range أكبر من 10000 غير مسموح")
    env={"__builtins__":{},"math":math,"range":range,"min":min,"max":max,"abs":abs,"len":len}
    exec(compile(tree,"<algorithm>","exec"),env,env)
    if "generate" not in env: raise ValueError("خاص دالة generate(width, height)")
    pts=env["generate"](w,h)
    if not isinstance(pts,(list,tuple)) or len(pts)<2 or len(pts)>10000: raise ValueError("عدد النقاط خاصو يكون بين 2 و10000")
    out=[]
    for p in pts:
        if not isinstance(p,(list,tuple)) or len(p)!=2: raise ValueError("كل نقطة خاصها تكون (x,y)")
        x,y=float(p[0]),float(p[1])
        if not math.isfinite(x) or not math.isfinite(y): raise ValueError("إحداثيات غير صالحة")
        out.append((x,y))
    return out

class Studio:
    def __init__(self,root):
        self.root=root; root.title("ARTGEN CNC - Algorithm Studio"); root.geometry("1100x740")
        self.points=[]; self.w=tk.StringVar(value="1000"); self.h=tk.StringVar(value="1000"); self.kind=tk.StringVar(value="Rose")
        top=ttk.Frame(root,padding=8); top.pack(fill="x")
        ttk.Label(top,text="الخوارزمية").pack(side="left")
        cb=ttk.Combobox(top,textvariable=self.kind,values=list(EXAMPLES),state="readonly",width=16); cb.pack(side="left",padx=5); cb.bind("<<ComboboxSelected>>",lambda e:self.load())
        ttk.Label(top,text="العرض mm").pack(side="left",padx=(14,3)); ttk.Entry(top,textvariable=self.w,width=8).pack(side="left")
        ttk.Label(top,text="الطول mm").pack(side="left",padx=(8,3)); ttk.Entry(top,textvariable=self.h,width=8).pack(side="left")
        ttk.Button(top,text="فتح .py",command=self.open_code).pack(side="left",padx=6); ttk.Button(top,text="حفظ .py",command=self.save_code).pack(side="left")
        pane=ttk.Panedwindow(root,orient="horizontal"); pane.pack(fill="both",expand=True,padx=8,pady=4)
        left=ttk.Frame(pane); right=ttk.Frame(pane); pane.add(left,weight=3); pane.add(right,weight=2)
        ttk.Label(left,text="الصق الكود هنا: دالة generate(width, height) وترجع نقاط (x,y)").pack(anchor="w")
        self.editor=tk.Text(left,font=("Consolas",10),undo=True); self.editor.pack(fill="both",expand=True,pady=5)
        row=ttk.Frame(left); row.pack(fill="x")
        ttk.Button(row,text="Generate Preview",command=self.generate).pack(side="left")
        ttk.Button(row,text="Export DXF",command=self.dxf).pack(side="left",padx=5)
        ttk.Button(row,text="Export SVG",command=self.svg).pack(side="left")
        ttk.Label(right,text="معاينة").pack(anchor="w")
        self.canvas=tk.Canvas(right,bg="white",highlightthickness=1,highlightbackground="#aaa"); self.canvas.pack(fill="both",expand=True,pady=5)
        self.status=tk.StringVar(value="جاهز"); ttk.Label(root,textvariable=self.status,relief="sunken",padding=5).pack(fill="x")
        self.load()
    def dims(self):
        w,h=float(self.w.get()),float(self.h.get())
        if not (1<=w<=10000 and 1<=h<=10000): raise ValueError("الأبعاد بين 1 و10000 mm")
        return w,h
    def load(self):
        self.editor.delete("1.0","end"); self.editor.insert("1.0",EXAMPLES[self.kind.get()])
    def generate(self):
        # Clear previous geometry so a failed algorithm cannot export stale DXF.
        self.points=[]
        self.canvas.delete("all")
        try:
            w,h=self.dims()
            self.points=calculate(self.editor.get("1.0","end-1c"),w,h)
            self.draw()
            self.status.set(f"تولّد {len(self.points)} نقطة | {w:g} × {h:g} mm")
        except Exception as e:
            self.points=[]
            self.canvas.delete("all")
            self.status.set("فشل توليد الرسم - راجع الخوارزمية")
            messagebox.showerror("خطأ في الخوارزمية",str(e))
    def draw(self):
        self.canvas.delete("all"); self.root.update_idletasks()
        cw,ch=max(100,self.canvas.winfo_width()),max(100,self.canvas.winfo_height()); w,h=self.dims(); pad=22
        s=min((cw-2*pad)/w,(ch-2*pad)/h); ox=(cw-w*s)/2; oy=(ch-h*s)/2
        self.canvas.create_rectangle(ox,oy,ox+w*s,oy+h*s,outline="#999")
        coords=[]
        for x,y in self.points: coords.extend((ox+x*s,oy+(h-y)*s))
        self.canvas.create_line(*coords,fill="#174a78",width=1)
    def ensure(self):
        if not self.points: self.generate()
        if not self.points: return False
        return True
    def open_code(self):
        p=filedialog.askopenfilename(filetypes=[("Python","*.py")])
        if p:
            self.editor.delete("1.0","end"); self.editor.insert("1.0",open(p,encoding="utf-8").read())
    def save_code(self):
        p=filedialog.asksaveasfilename(defaultextension=".py",filetypes=[("Python","*.py")])
        if p: open(p,"w",encoding="utf-8").write(self.editor.get("1.0","end-1c"))
    def svg(self):
        if not self.ensure(): return
        w,h=self.dims(); p=filedialog.asksaveasfilename(defaultextension=".svg",filetypes=[("SVG","*.svg")])
        if not p:return
        coords=" ".join(f"{x:.4f},{h-y:.4f}" for x,y in self.points)
        with open(p,"w",encoding="utf-8") as f: f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}"><polyline points="{coords}" fill="none" stroke="black" stroke-width="0.2"/></svg>')
        self.status.set("تم تصدير SVG")
    def dxf(self):
        if not self.ensure(): return
        p=filedialog.asksaveasfilename(defaultextension=".dxf",filetypes=[("DXF","*.dxf")])
        if not p:return
        # Add explicit DXF version and millimetre units. Use the closed flag
        # instead of duplicating the first point at the end of a closed curve.
        dxf_points=list(self.points)
        closed=False
        if len(dxf_points)>2:
            first,last=dxf_points[0],dxf_points[-1]
            if math.hypot(first[0]-last[0],first[1]-last[1])<1e-6:
                closed=True
                dxf_points=dxf_points[:-1]
        with open(p,"w",encoding="ascii",errors="strict") as f:
            f.write("0\nSECTION\n2\nHEADER\n9\n$ACADVER\n1\nAC1015\n9\n$INSUNITS\n70\n4\n0\nENDSEC\n0\nSECTION\n2\nENTITIES\n0\nLWPOLYLINE\n8\n0\n90\n"+str(len(dxf_points))+"\n70\n"+("1" if closed else "0")+"\n")
            for x,y in dxf_points:f.write(f"10\n{x:.6f}\n20\n{y:.6f}\n")
            f.write("0\nENDSEC\n0\nEOF\n")
        self.status.set("تم تصدير DXF - راجع المقاس في Aspire")

if __name__=="__main__":
    root=tk.Tk(); Studio(root); root.mainloop()
