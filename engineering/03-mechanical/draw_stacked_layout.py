"""Render the stacked-body packaging study at 1 PDF millimetre per model millimetre."""
from pathlib import Path
import os
import argparse
from math import hypot
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--centered", action="store_true", help="Draw centred mount with battery behind the enlarged main board")
parser.add_argument("--m43", action="store_true", help="Compare a passive MFT mount to the centred C mount")
args = parser.parse_args()
centered = args.centered or args.m43
variant = "m43" if args.m43 else ("centered" if centered else "stacked")
out = Path(__file__).resolve().parent / f"EIDOS_{variant}_layout_1to1.pdf"
fonts = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
for alias, name in (("reg", "Deng.ttf"), ("bold", "Dengb.ttf")):
    pdfmetrics.registerFont(TTFont(alias, str(fonts / name)))
c = Canvas(str(out), pagesize=(297*mm, 210*mm), pageCompression=1)
c.setTitle("EIDOS | 双板叠放机械布局 | 1:1")
c.setAuthor("Project EIDOS")
ink, grey, faint = "#20282B", "#516065", "#9AA5A6"
green, greenfill = "#3F7161", "#E5F1EB"
blue, bluefill = "#3D657F", "#E6EFF5"
ochre, cream = "#93662B", "#F7EDD9"

# Coordinates in mm. X and Y as viewed from the rear (Y down). Z increases rearward.
W,H,D = (92,70,40) if centered else (104,70,34)
shell_front = 3
axis_x,axis_y = (W/2,H/2) if centered else (43.5,34)
sensor_z = 17.526
pcb_a = (axis_x-18,axis_y-16,36,32)
pcb_b = (1.5,10,86,50) if centered else (1.5,12,60,45)
az,at,bz,bt = 18.6,1.0,24,1.6
pack = (W-40,5,36,60)
pack_z,pack_t = (27.5 if centered else 10),7
screen = (7,10,70,50)
screen_z,screen_t = D-4,4
pixel_w,pixel_h = (76.2*a/hypot(3,2) for a in (3,2))
ports_y = (24,42)
plug_w, plug_t = 13,9
usb_w,usb_t,usb_d = 8.94,3.31,7.35
usb_z = bz-usb_t
flange_r = 18
assert pcb_b[0] <= pcb_a[0] and pcb_a[0]+pcb_a[2] <= pcb_b[0]+pcb_b[2]
if centered:
    assert (axis_x,axis_y)==(46,35)
    assert bz+bt < pack_z-1 and pack_z+pack_t+1 < screen_z
    assert 86*50-60*45 == 1600
else:
    assert pcb_b[0]+pcb_b[2] < pack[0]-1
assert az+at < bz < bz+bt+3 < screen_z and screen_z+screen_t == D
assert centered or axis_x+flange_r < pack[0]-1
assert ports_y[1]-ports_y[0] > plug_w
assert pack[0]+pack[2]+1 < W and pack[1]+pack[3]+1 < H

def style(color=ink, fill=None, width=.24, dash=None):
    c.setLineWidth(width*mm)
    c.setStrokeColor(HexColor(color))
    c.setFillColor(HexColor(fill or "#FFFFFF"))
    c.setDash([v*mm for v in dash] if dash else [])

def line(x,y,X,Y,col=ink,w=.24,dash=None):
    style(col,width=w,dash=dash)
    c.line(x*mm,(210-y)*mm,X*mm,(210-Y)*mm)

def box(x,y,w,h,col=ink,fill=None,lw=.25,r=0,dash=None):
    style(col,fill,lw,dash)
    c.roundRect(x*mm,(210-y-h)*mm,w*mm,h*mm,r*mm,fill=bool(fill))

def circle(x,y,r,col=ink,fill=None,lw=.24,dash=None):
    style(col,fill,lw,dash)
    c.circle(x*mm,(210-y)*mm,r*mm,fill=bool(fill))

def txt(x,y,s,size=8,col=ink,bold=False,align="left"):
    c.setFillColor(HexColor(col))
    c.setFont("bold" if bold else "reg",size)
    {"left":c.drawString,"right":c.drawRightString,"center":c.drawCentredString}[align](x*mm,(210-y)*mm,s)

def horiz(x,X,y,base,s):
    for p in (x,X):
        line(p,base,p,y,grey,.13); line(p-.85,y+1,p+.85,y-1,grey,.2)
    line(x,y,X,y,grey,.15)
    txt((x+X)/2,y-1.2,s,7.7,grey,align="center")

def vert(x,y,Y,base,s):
    for p in (y,Y):
        line(base,p,x,p,grey,.13); line(x-.8,p+.9,x+.8,p-.9,grey,.2)
    line(x,y,x,Y,grey,.15)
    c.saveState()
    c.translate((x-1.25)*mm,(210-(y+Y)/2)*mm); c.rotate(90)
    c.setFillColor(HexColor(grey)); c.setFont("reg",7.7); c.drawCentredString(0,0,s)
    c.restoreState()

def head(title,sub,page):
    txt(12,14,title,18,bold=True)
    txt(12,21,sub,8.8,grey)
    txt(285,13,"EIDOS   /   结构设计",10,bold=True,align="right")
    version = "M43" if args.m43 else ("B" if centered else "A")
    pages = 4 if centered and not args.m43 else 3
    txt(285,20,f"2026-12-04     ·     方案 {version}     ·     {page} / {pages}",8,grey,align="right")
    line(12,26,285,26,ink,.35)

def foot():
    line(12,193,285,193,ink,.26)
    txt(12,200,"A4 横向   ·   单位 mm   ·   原尺寸 100% 打印",8.5,bold=True)
    txt(12,205,"打印后量取右侧标尺。屏幕预览的显示比例随设备变化。",8,grey)
    for i in range(5):
        box(235+i*10,199,10,1.3,ink,ink if i%2==0 else "#FFFFFF",.16)
    txt(235,205,"0",7,grey); txt(285,205,"50 mm",7,grey,align="right")
    c.showPage()

def title(x,y,s): txt(x,y,s,11,bold=True)
def lines(x,y,texts,step=5.1):
    for i,s in enumerate(texts): txt(x,y+i*step,s,8.3,grey)

if args.m43:
    # Keep the entire rear assembly in B coordinates; move only the flange forward.
    flange = sensor_z - 19.25
    ring_r = 29
    rear_to_flange = D-flange
    lens_length, lens_diam = 57.9,72.5
    assert round(rear_to_flange,3) == 41.724 and H/2-ring_r == 6
    head("居中卡口正面对照","机身均为 92 × 70。左为上一版 C 口，右为被动 M43；按同一比例从镜头一侧观察。",1)
    for x,r,name in ((23,18,"C 口  ·  原方案 B"),(170,ring_r,"M43  ·  被动卡口")):
        y=49
        cx,cy=x+W/2,y+H/2
        title(x,37,name)
        box(x,y,W,H,ink,None,.42,4)
        circle(cx,cy,r,ink,"#EEF0EF",.36)
        if r==ring_r:
            # Schematic bayonet seat and release: only the stated outside envelope is controlled.
            circle(cx,cy,21,grey,"#FFFFFF",.24)
            for a in (16,140,261):
                style(grey,width=.8)
                c.arc((cx-20.2)*mm,(210-cy-20.2)*mm,(cx+20.2)*mm,(210-cy+20.2)*mm,a,42)
            box(cx+r-.5,cy-3.2,3.6,6.4,grey,"#DDE1DF",.24,.65)
            vert(x+W+6,y,y+6,cx,"6")
        else:
            circle(cx,cy,12.7,grey,"#FFFFFF",.28)
        box(cx-6.5664,cy-4.3776,13.1328,8.7552,blue,bluefill,.24)
        line(cx,y-2,cx,y+H+2,grey,.13,[3,1,.5,1])
        line(x-2,cy,x+W+2,cy,grey,.13,[3,1,.5,1])
        horiz(cx-r,cx+r,y+H+9,cy+r,f"Ø{2*r:g}")
    title(23,148,"同一个机身，座圈直径增加 22 mm")
    lines(23,156,["C 口承力环 Ø36 为方案 B 的设计占位。","M43 外径按 XIMEA 被动座的名义 Ø58 画出。","两版的 IMX283 有效记录区均为 13.13 × 8.76。"])
    title(170,148,"上、下各余 6 mm；左、右各余 17 mm")
    lines(170,156,["释放拨杆在图中占用右侧空间，装镜后须实测手指行程。","爪形、内圈和拨杆仅示位置。圆周余量以承力环计算。","卡口载荷传至前框；传感器板单独调平。"])
    foot()

    head("光轴侧剖面与装镜厚度","法兰面向镜头方向移动 1.724；保持传感器、两张 PCB、电池与屏幕相对于前壳的位置。",2)
    title(12,36,"穿过光轴  ·  镜头在左，背屏在右")
    title(164,36,"握柄剖面  ·  主板、电池与屏幕")
    u,v=76,49
    def section(z,y,d,h,col,fill=None,lw=.23,dash=None):
        box(u+z,v+y,d,h,col,fill,lw,dash=dash)
    def housing():
        section(shell_front,0,D-shell_front,H,ink,None,.42)
    housing()
    line(u+shell_front,v+axis_y-20,u+shell_front,v+axis_y+20,"#FFFFFF",.7)
    section(flange-lens_length,axis_y-lens_diam/2,lens_length,lens_diam,grey,"#F5F6F6",.22,[2,1])
    for y in (axis_y-ring_r,axis_y+20):
        section(flange,y,14,9,ink,"#DCE1DF",.22,[1,.5])
    section(14,axis_y-9,.8,18,ochre,cream)
    section(sensor_z+.92-2.62,axis_y-8.368,2.62,16.8,blue,bluefill)
    section(az,pcb_a[1],at,pcb_a[3],blue,bluefill)
    section(bz,pcb_b[1],bt,pcb_b[3],green,greenfill)
    section(screen_z,screen[1],screen_t,screen[3],blue,bluefill)
    line(u+sensor_z,v+axis_y-4.38,u+sensor_z,v+axis_y+4.38,blue,.4)
    line(u+flange-lens_length-1,v+axis_y,u+D+1,v+axis_y,grey,.14,[3,1,.5,1])
    txt(u+flange-lens_length/2,v+axis_y-5,"Samyang 12 mm F2.0",9,grey,True,"center")
    txt(u+flange-lens_length/2,v+axis_y+6,"M43 版镜筒包络  Ø72.5",8,grey,align="center")
    horiz(u+flange,u+sensor_z,v+H+6,v+axis_y,"19.25")
    horiz(u+flange-lens_length,u+flange,v+H+12,v+H-1,"57.9")
    horiz(u+flange,u+D,v+H+12,v+H,"41.72")
    horiz(u+flange-lens_length,u+D,v+H+20,v+H+13,"装镜约 99.6")
    u=199
    housing()
    section(bz,pcb_b[1],bt,pcb_b[3],green,greenfill)
    section(pack_z-1,4,pack_t+2,62,ochre,None,.16,[1,.65])
    section(pack_z,pack[1],pack_t,pack[3],ochre,cream)
    section(screen_z,screen[1],screen_t,screen[3],blue,bluefill)
    horiz(u+shell_front,u+D,v+H+12,v+H,"壳体 37")
    txt(168,141,"绿为主板，橙为电池，蓝为显示模组。",8.3,grey)
    title(12,153,"光路与安装")
    lines(12,161,["M43 法兰距 19.25，C 口 17.526。此版把法兰外移，凸出前壳约 4.72。","虚线卡口块取 Ø58 × 14 的名义包络；内腔、锁销和紧固件另核。","滤镜及其光程、镜头后伸、四角合焦和暗角须用选定镜头实测。"],5)
    title(164,153,"装镜尺寸为这支镜头的估算")
    lines(164,161,["Samyang 12 mm F2.0 NCS CS 的 M43 版标长 57.9、重 255 g。","按标长估算从背屏到镜头前端，遮光罩与盖另计。","最大镜筒 Ø72.5，在居中机身的上、下各多出约 1.25。"],5)
    foot()

    head("机内叠放与双 USB-C","沿用居中版的大主板、握柄侧电池叠放和 3.0 英寸背屏。虚线表示不同深度部件的投影。",3)
    title(12,36,"从机背观察  ·  布局投影")
    title(164,36,"非握柄侧  ·  端口位置")
    ox,oy=24,50
    def rear(rect,col,fill=None,dash=None):
        x,y,w,h=rect
        box(ox+x,oy+y,w,h,col,fill,.23,dash=dash)
    box(ox,oy,W,H,ink,None,.4,4)
    rear(pcb_b,green,greenfill)
    rear(pcb_a,blue,bluefill)
    rear(pack,ochre,cream)
    rear(pcb_a,blue,None,[1,.8])
    rear(screen,grey,None,[2,1])
    circle(ox+axis_x,oy+axis_y,ring_r,grey,lw=.22,dash=[1,1])
    for i,y in enumerate(ports_y,1):
        rear((.7,y-usb_w/2,usb_d,usb_w),ink,"#DCE1DF")
        txt(ox+9,oy+y+1,f"C{i}",7)
    txt(ox+11,oy+17,"系统主板",8,green,True)
    txt(ox+31,oy+37,"传感器板",8,blue,True)
    txt(ox+70,oy+45,"电池",9,ochre,True,"center")
    horiz(ox,ox+W,oy+H+8,oy+H,"92"); vert(ox-6,oy,oy+H,ox,"70")
    u,v=195,50
    housing()
    section(flange,axis_y-ring_r,shell_front-flange,2*ring_r,grey,"#E6E9E9")
    for i,y in enumerate(ports_y,1):
        mid=usb_z+usb_t/2
        section(mid-plug_t/2,y-plug_w/2,plug_t,plug_w,grey,None,.18,[1,.7])
        section(usb_z,y-usb_w/2,usb_t,usb_w,ink,"#DCE1DF")
        txt(u+D+4,v+y+1,f"C{i}   "+("充电 / 数据" if i==1 else "附件"),8)
    horiz(u+flange,u+D,v+H+8,v+H,"41.72")
    title(12,147,"机内占位")
    lines(12,155,["B 板 86 × 50，A 板 36 × 32；电池包 60 × 36 × 7。","点线大圆为卡口外径投影；虚线矩形为 70 × 50 的屏模组占位。","双口中心距 18；屏背至电池仓的名义间隙仅 0.5。"])
    title(164,147,"数据依据")
    lines(164,155,["XIMEA ME-ADPT-MQ-M43-MOUNT 的公开规格与尺寸图。","Samyang US 产品表的 Micro 4/3 列；Sony E17Y03 第 7、86 页。","Ø58 属于此款座；螺孔、爪形、后部台阶及按钮均待样件核对。"])
    foot()
    c.save()
    raise SystemExit(0)

head("光轴居中的叠板布局" if centered else "双板叠放布局",
     "从机背观察。电池位于大主板与背屏之间，卡口和感光面在机身中心相对。" if centered else "法兰朝前，系统主板偏左，电池放在右手握柄侧。两图均从机背观察，左右方向一致。",1)
title(12,36,"01   拆去后盖与屏幕后的投影")
title(162,36,"02   背屏与握持区")
ox,oy = 21,49
def part(frame,col,fill,r=0,dash=None,lw=.28):
    x,y,w,h=frame
    box(ox+x,oy+y,w,h,col,fill,lw,r,dash)
part((0,0,W,H),ink,None,4,lw=.45)
part(pcb_b,green,greenfill,1); part(pcb_a,blue,bluefill,.6)
part((pack[0]-1,4,38,62),ochre,None,2,[1,.8],.17); part(pack,ochre,cream,2)
if centered:
    part(pcb_b,green,None,1,[1,.8],.18)
    part(pcb_a,blue,None,.6,[1,.8],.18)
for y in ports_y:
    part((.7,y-usb_w/2,usb_d,usb_w),ink,"#DFE3E3",.5)
    txt(ox+9,oy+y+1,f"C{1 if y==ports_y[0] else 2}",7,bold=True)
# Package mirrored horizontally in rear projection (Sony p.7 is front view).
part((axis_x-9.664,axis_y-8.368,20,16.8),blue,"#FFFFFF")
circle(ox+axis_x,oy+axis_y,flange_r,grey,lw=.25,dash=[2,1])
circle(ox+axis_x,oy+axis_y,12.7,grey,lw=.16,dash=[1,1])
for x,y in ((axis_x-15.2,axis_y-13.5),(axis_x+15.2,axis_y-13.5),(axis_x,axis_y+13.2)):
    circle(ox+x,oy+y,1.05,blue)
line(ox+axis_x,oy+axis_y-4,ox+axis_x,oy+axis_y+4,grey,.18)
line(ox-2,oy+axis_y,ox+W+2,oy+axis_y,grey,.14,[3,.9,.45,.9])
line(ox+axis_x,oy-2,ox+axis_x,oy+H+2,grey,.14,[3,.9,.45,.9])
txt(ox+axis_x+1,oy-1,"B",7,grey); txt(ox+axis_x+1,oy+H+2,"B",7,grey)
txt(ox-3,oy+axis_y-1,"A",7,grey,align="right"); txt(ox+W+2,oy+axis_y-1,"A",7,grey)
txt(ox+3,oy+16,"系统主板 B",8,green,True)
txt(ox+axis_x,oy+pcb_a[1]+4,"传感器板 A",6.8,blue,True,"center")
txt(ox+pack[0]+19,oy+22,"电池",12,ochre,True,"center")
txt(ox+pack[0]+19,oy+28,"36 × 60",8,ochre,align="center")
txt(ox+axis_x,oy+axis_y+5,"IMX283",6.6,blue,align="center")
horiz(ox,ox+W,oy+H+7,oy+H,str(W)); vert(ox-6,oy,oy+H,ox,"70")
ox,oy=169,49
part((0,0,W,H),ink,None,4,lw=.45)
part(screen,grey,"#F0F3F3",1)
sx,sy,sw,sh=screen
px,py=sx+(sw-pixel_w)/2,sy+(sh-pixel_h)/2
part((px,py,pixel_w,pixel_h),blue,bluefill,.45)
txt(ox+42,oy+32,"3.0 英寸",14,blue,True,"center")
txt(ox+42,oy+38,"可视区 63.4 × 42.3",8,blue,align="center")
txt(ox+(W+77)/2,oy+35,"握持区",9,grey,align="center")
horiz(ox+77,ox+W,oy+H+7,oy+H,str(W-77))
horiz(ox+7,ox+77,oy+H+7,oy+H,"屏模组 70")
title(12,142,"板组与机身")
lines(12,149,["B 板 86 × 50，A 板 36 × 32。点划线标出居中光轴。" if centered else "B 板 60 × 45，A 板 36 × 32。前板的投影完全落入后板。",
    "虚线圆为候选卡口承力环 Ø36 和 C 口公称螺纹 Ø25.4。",
    "三个小圆为调平支点草位，须以选定紧固件核对承力和工具通道。",
    "A–A 水平剖面见第 2 页；沿 B–B 竖线的侧剖面见第 3 页。"])
title(162,142,"背屏与电池占位")
lines(162,149,["背屏暂取 3:2；70 × 50 × 4 为含触控盖板的模组估算。",
    "电池按 Adafruit 2011 公布的 60 × 36 × 7 外形摆放。",
    "图中电池仓 62 × 38 × 9。额外间隙为占位假设，待电芯厂确认。",
    "参考电池仅用于外形比对；金沙江电池尺寸、温感与线束待核。"])
txt(12,182,"控制尺寸",8,bold=True)
txt(32,182,"方案 A 为 104 × 70 × 34；本方案为 92 × 70 × 40。主板面积增加 1,600 mm²。" if centered else "宽度由主板和电池并排决定；高度由电池长边及上下装配空间决定。",8.5)
foot()

head("光轴剖面与接口侧视","A–A 从机顶向下看，镜头在上、背屏在下。侧视图只表示非握柄侧的端口与插头包络。",2)
title(12,36,"03   A–A 光轴水平剖面")
title(164,36,"04   非握柄侧")
ox,oz=25,103
def sec(x,z,w,d,col,fill=None,lw=.25,dash=None):
    box(ox+x,oz+z,w,d,col,fill,lw,dash=dash)
def axial(z,Z,x,X,col=grey,lw=.18,dash=None):
    line(ox+x,oz+z,ox+X,oz+Z,col,lw,dash)
# The example lens is shown as an envelope, measured from its mounting shoulder.
sec(axis_x-21.5,-51.5,43,51.5,grey,"#F5F6F6",.22,[2,1])
axial(-52.75,-52.75,axis_x-21.5,axis_x+21.5,grey,.16,[1,1])
txt(ox+axis_x,oz-30,"LM12HC",11,grey,True,"center")
txt(ox+axis_x,oz-24,"镜头占位  Ø43",8,grey,align="center")
vert(ox+12,oz-51.5,oz,ox+axis_x-21.5,"51.5（无限远）")
sec(0,shell_front,W,D-shell_front,ink,None,.4)
# Housing is open for the lens and for the bonded cover glass.
axial(shell_front,shell_front,axis_x-12.7,axis_x+12.7,"#FFFFFF",.75)
for x in (axis_x-18,axis_x+12.7):
    sec(x,0,5.3,6,ink,"#DADDDD")
for x in (axis_x-17,axis_x+15):
    sec(x,6,2,9,grey,"#EFF0F0",.16)
sec(axis_x-11.45,0,22.9,5.3,grey,None,.22,[1,.6])
sec(axis_x-10,14,20,.8,ochre,cream,.18)
base=sensor_z+.92
sec(axis_x-9.664,base-2.62,20,2.62,blue,"#CBDDE9",.2)
axial(sensor_z,sensor_z,axis_x-6.57,axis_x+6.57,blue,.45)
sec(pcb_a[0],az,pcb_a[2],at,blue,bluefill)
sec(pcb_b[0],bz,pcb_b[2],bt,green,greenfill)
sec(12,bz+bt,18,2.0,green,greenfill,.18)
sec(sx,screen_z,sw,screen_t,blue,bluefill)
sec(pack[0]-1,pack_z-1,38,pack_t+2,ochre,None,.16,[1,.8])
sec(pack[0],pack_z,pack[2],pack_t,ochre,cream)
txt(ox+pack[0]+18,oz+pack_z+4.5,"电池 7",8,ochre,True,"center")
txt(ox+sx+sw/2,oz+screen_z+2.9,"屏模组 4",7,blue,align="center")
axial(-7,29,axis_x,axis_x,grey,.13,[3,.8,.4,.8])
vert(ox-5,oz,oz+D,ox,str(D))
vert(ox+W+7,oz+shell_front,oz+D,ox+W,str(D-shell_front))
vert(ox+18,oz,oz+sensor_z,ox+axis_x-14,"17.526")
txt(ox+4,oz-3,"法兰面",7,grey)
txt(ox+75,oz-3,"前壳低于法兰 3",7,grey)
txt(ox+1,oz+D+7,"蓝线：A 板",8,blue); txt(ox+24,oz+D+7,"绿线：B 板",8,green)
txt(ox+53,oz+D+7,"橙色薄片：IR 截止滤镜占位",7.8,ochre)
# Side elevation displays Z left to right and Y top to bottom.
u,v=179,48
box(u+shell_front,v,D-shell_front,H,ink,None,.4,2)
box(u,v+axis_y-18,3,36,grey,"#E6E8E8",.24)
for i,cy in enumerate(ports_y):
    mid=usb_z+usb_t/2
    box(u+mid-plug_t/2,v+cy-plug_w/2,plug_t,plug_w,grey,None,.19,1,[1,.65])
    box(u+usb_z,v+cy-usb_w/2,usb_t,usb_w,ink,"#DCE1E2",.28,1.15)
    line(u+mid,v+cy-2.7,u+mid,v+cy+2.7,grey,.26)
    txt(u+D+4,v+cy+1,("C1  供电 / 数据","C2  附件")[i],8.4,bold=True)
vert(u+13,v+ports_y[0],v+ports_y[1],u+usb_z,"18")
horiz(u,u+D,v+H+7,v+H,str(D))
txt(164,133,"虚线为两只线头的假定截面，各 13 × 9。",8.5,grey)
txt(164,139,"中心距 18，线头边沿净距 5；弯头线另核。",8.5,grey)
txt(164,145,"母座取 GCT USB4105，8.94 × 7.35 × 3.31。",8.5,grey)
title(12,156,"光轴尺寸链")
lines(12,162,["Z 从法兰面向背屏增大。感光面 17.526；A 板 18.6–19.6；",
    "B 板 24.0–25.6；电池 27.5–34.5；背屏 36.0–40.0。" if centered else "B 板 24.0–25.6；背屏 30.0–34.0。两板净距 4.4，B 板至屏背 4.4。",
    "感光面至封装底面标称 0.92；焊层、滤镜光程及调平行程留待实配。",
    "肩面至镜头前端 51.50–52.75；加机身 40，装镜厚 91.50–92.75。" if centered else "肩面至镜头前端 51.50–52.75；加机身 34，装镜厚 85.50–86.75。"],4.5)
title(164,156,"影响下轮尺寸的部件")
lines(164,162,["屏排线翻折、支架螺柱、顶控和 GNSS 天线尚待实件排布。",
    "电池仓前缘至 B 板背面仅 0.9；重合区限高，另见第 3 页。" if centered else "B 板至屏背暂给元件高度 3.0，加装配余量 1.4。",
    "Kowa 镜头在无限远至 0.3 m 两端计算，不含盖、锁紧螺钉或线头。",
    "来源：Sony E17Y03 第 7、86 页；Kowa LM12HC 原厂尺寸图；",
    "GCT USB4105 图纸；Adafruit 2011 外形。卡口和屏外框为假设。"],4.5)
foot()
head("侧剖面与板间净空","沿第 1 页 B–B 剖切并从机身侧面观察。左为镜头方向，右为屏幕方向。",3)
title(12,36,"05   B–B 侧剖面 · 穿过光轴")
title(164,36,"06   握柄电池仓 · 平行剖面")
def yzrect(Z,Y,d,h,col,fill=None,lw=.23,dash=None):
    box(u+Z,v+Y,d,h,col,fill,lw,dash=dash)
u,v=75,50
yzrect(shell_front,0,D-shell_front,H,ink,None,.4)
line(u+shell_front,v+axis_y-12.7,u+shell_front,v+axis_y+12.7,"#FFFFFF",.7)
for y in (axis_y-18,axis_y+12.7):
    yzrect(0,y,6,5.3,ink,"#DADDDD")
yzrect(-51.5,axis_y-21.5,51.5,43,grey,"#F5F6F6",.22,[2,1])
yzrect(0,axis_y-11.45,5.3,22.9,grey,None,.2,[1,.6])
yzrect(14,axis_y-9,.8,18,ochre,cream)
yzrect(base-2.62,axis_y-8.368,2.62,16.8,blue,bluefill)
yzrect(az,pcb_a[1],at,pcb_a[3],blue,bluefill)
yzrect(bz,pcb_b[1],bt,pcb_b[3],green,greenfill)
yzrect(screen_z,sy,screen_t,sh,blue,bluefill)
line(u+sensor_z,v+axis_y-4.38,u+sensor_z,v+axis_y+4.38,blue,.4)
line(u-53,v+axis_y,u+D+1,v+axis_y,grey,.14,[3,.9,.45,.9])
txt(u-28,v+axis_y-2,"参考镜头",8,grey,align="center")
# Section intersects lower proposed A-board support. Nominal mechanical space only.
yzrect(6,axis_y+12.4,az-6,1.6,grey,"#E0E2E2",.2)
yzrect(az+at,pcb_a[1]+pcb_a[3], bz-az-at,6,ochre,None,.2,[.85,.6])
line(u+22,v+56,u+14,v+66,ochre,.15)
txt(u+12,v+68,"排线区",7,ochre,align="right")
horiz(u,u+D,v+H+8,v+H,str(D)); vert(u+D+10,v,v+H,u+D,"70")
txt(12,139,"蓝：传感器、A 板与屏幕。绿：B 板。虚线框：CSI 排线弯折占位。",8,grey)
u,v=204,50
yzrect(shell_front,0,D-shell_front,H,ink,None,.4)
if centered:
    yzrect(bz,pcb_b[1],bt,pcb_b[3],green,greenfill)
    yzrect(screen_z,sy,screen_t,sh,blue,bluefill)
yzrect(pack_z-1,4,pack_t+2,62,ochre,None,.2,[1,.65])
yzrect(pack_z,5,pack_t,60,ochre,cream)
horiz(u+pack_z,u+pack_z+pack_t,v+H+8,v+65,"7")
vert(u+D+9,v+5,v+65,u+pack_z+pack_t,"60")
txt(165,139,"距左外壁 72 mm 的剖面同时穿过系统主板、电池和屏幕。" if centered else "剖切位置在右侧握柄（距左侧外壁 82 mm），只穿过电池仓。",8,grey)
title(12,155,"厚度从哪里来")
lines(12,162,[f"法兰至感光面 17.526，感光面至屏外表面 {D-sensor_z:.3f}。",
    "两板相向面净空 4.4，含去耦、连接器及排线；须按实件复核。",
    "A 板下支点向前框承力；B 板从背侧独立拆装。",
    "图中滤片厚 0.8，前表面 Z = 14，为安装假设。"],4.7)
title(164,155,"电池与大主板的重合区" if centered else "改用手机电池时")
lines(164,162,(["板背至电池包 1.9；电池包至屏模组 1.5。",
    "电池仓按前、后各 1 mm 预留；仓外余量分别为 0.9 和 0.5。",
    "板背与电池仓投影重合约 36.5 × 50 mm，按无高件区规划。",
    "屏排线、仓壁厚度、膨胀和拆卸通道待实件核对。"] if centered else ["本图仅给 36 × 60 × 7 的电池包占位。",
    "同一并排方案下，若电池宽 50、高 70，机身约增至 118 × 80。",
    "这个增量按相同余量计算。换成其他排布应重新出剖面。",
    "电池仓另须核查温感引线、接头、拆卸方向和膨胀余量。"]),4.7)
foot()
if centered:
    head("正面外形比较","均从镜头一侧正视。两图使用相同的 Ø36 承力环与 Ø25.4 螺纹，按同一比例绘制。",4)
    for x,width,cx,cy,name in ((23,104,104-43.5,34,"方案 A  ·  原偏心布局"),(171,W,W-axis_x,axis_y,"方案 B  ·  光轴居中")):
        y=53
        title(x,40,name)
        box(x,y,width,H,ink,None,.44,4)
        circle(x+cx,y+cy,18,ink,"#EEEEEC",.36)
        circle(x+cx,y+cy,12.7,ink,"#FFFFFF",.32)
        box(x+cx-6.57,y+cy-4.38,13.14,8.76,blue,bluefill,.21)
        line(x+width/2,y-2,x+width/2,y+H+2,grey,.15,[3,.8,.45,.8])
        line(x-2,y+H/2,x+width+2,y+H/2,grey,.15,[3,.8,.45,.8])
        line(x+cx-2,y+cy,x+cx+2,y+cy,ink,.23)
        line(x+cx,y+cy-2,x+cx,y+cy+2,ink,.23)
        horiz(x,x+cx,y+H+10,y+H,f"{cx:g}")
        horiz(x+cx,x+width,y+H+10,y+H,f"{width-cx:g}")
    title(23,155,"偏心 8.5 mm，向上 1 mm")
    lines(23,163,["主板 60 × 45，机身 104 × 70 × 34。","电池在主板旁侧，背屏右边留出 27 mm 握持区。"])
    title(171,155,"水平、垂直均居中")
    lines(171,163,["主板 86 × 50，机身 92 × 70 × 40。","左右各 46，上下各 35；背屏右边留出 15 mm。"])
    foot()
c.save()
