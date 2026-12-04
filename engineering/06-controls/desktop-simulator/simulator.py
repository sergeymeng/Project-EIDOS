"""EIDOS V1 interactive desktop camera simulator. Run with Python on Windows."""

import json
import math
import os
import tkinter as tk
from pathlib import Path

from PIL import Image, ImageEnhance, ImageTk

from scene import StreetScene, crop_box


ASPECTS = ("3:2", "4:3", "1:1", "16:9")
ISO = (100, 125, 160, 200, 250, 320, 400, 500, 640, 800, 1000, 1250, 1600, 2000, 2500, 3200)
SHUTTERS = (30, 60, 125, 250, 500, 1000)
APERTURES = ("—", "1.4", "2", "2.8", "4", "5.6", "8", "11", "16")
SETTINGS = {
    "Shooting": [("Image Review", "review", None)],
    "Display": [("View Mode", "mode", ("Minimal", "Pro")), ("Waveform", "wave", None),
                ("Waveform Type", "kind", ("RGB", "Luma")), ("Focus Peaking", "peaking", None)],
    "System": [("Brightness", "brightness", ("Low", "Normal", "High")),
               ("Auto Sleep", "sleep", ("3 min", "5 min", "10 min", "Never"))],
}
DEFAULTS = dict(mode="Pro", aspect="1:1", iso=400, shutter=250, aperture="2.8",
                kind="RGB", brightness="Normal", sleep="3 min", review=False,
                tab="Display", row="mode")
PREFS = Path(os.getenv("LOCALAPPDATA") or Path.home()) / "EIDOS" / "simulator" / "preferences.json"


def load_preferences(path):
    result = DEFAULTS.copy()
    allowed = dict(mode=("Minimal", "Pro"), aspect=ASPECTS, iso=ISO, shutter=SHUTTERS,
                   aperture=APERTURES, kind=("RGB", "Luma"), brightness=("Low", "Normal", "High"),
                   sleep=("3 min", "5 min", "10 min", "Never"), review=(True, False),
                   tab=tuple(SETTINGS), row=tuple(key for rows in SETTINGS.values() for _, key, _ in rows))
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(saved, dict):
            for key, values in allowed.items():
                value = saved.get(key)
                if type(value) is type(DEFAULTS[key]) and value in values:
                    result[key] = value
    except (OSError, ValueError):
        pass
    return result


class Simulator:
    def __init__(self, root, prefs=PREFS):
        self.root, self.prefs = root, prefs
        self.s = load_preferences(prefs)
        self.s.update(wave=False, peaking=False)
        self.scene = StreetScene()
        self.quick = self.settings = self.sleeping = self.reviewing = self.flash = False
        self.popup = self.expanded = self.focus = None
        self.remaining = 248
        self.sleep_timer = self.capture_timer = None
        self.zones = []
        self.photos = []
        root.title("EIDOS  |  相机桌面模拟器")
        w = min(1050, int(root.winfo_screenwidth() * .80), int((root.winfo_screenheight() - 150) * 4 / 3))
        root.geometry(f"{w}x{round(w * .75) + 46}")
        root.minsize(540, 440)
        root.configure(bg="#141414")
        self.canvas = tk.Canvas(root, bg="#111111", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        footer = tk.Frame(root, bg="#171717", pady=7, padx=12)
        footer.pack(fill="x")
        tk.Label(footer, text="点画面放大  ·  点小窗关闭  ·  Esc 返回", bg="#171717",
                 fg="#b7b7b7", font=("Microsoft YaHei UI", 9)).pack(side="left")
        tk.Button(footer, text="模拟快门  Space", command=self.capture, bg="#343434",
                  fg="white", activebackground="#565656", activeforeground="white",
                  bd=0, padx=13, pady=3, cursor="hand2").pack(side="right")
        self.canvas.bind("<Configure>", lambda _: self.draw())
        self.canvas.bind("<Button-1>", self.click)
        self.canvas.bind("<MouseWheel>", self.scroll)
        root.bind("<space>", self.key_capture)
        root.bind("<Escape>", self.back)
        self.schedule_sleep()

    def save(self):
        try:
            self.prefs.parent.mkdir(parents=True, exist_ok=True)
            temp = self.prefs.with_suffix(f".{os.getpid()}.tmp")
            temp.write_text(json.dumps({k: self.s[k] for k in DEFAULTS}), encoding="utf-8")
            temp.replace(self.prefs)
        except OSError:
            pass

    def schedule_sleep(self):
        if self.sleep_timer:
            self.root.after_cancel(self.sleep_timer)
            self.sleep_timer = None
        if self.s["sleep"] != "Never":
            self.sleep_timer = self.root.after(int(self.s["sleep"].split()[0]) * 60000, self.sleep)

    def sleep(self):
        self.sleep_timer = None
        self.sleeping = True
        self.draw()

    def wake(self):
        self.sleeping = False
        self.schedule_sleep()

    def display_color(self, value):
        gain = self.display_gain
        if not value or gain == 1:
            return value
        channels = self.root.winfo_rgb(value)
        return "#" + "".join(f"{min(255, round(c / 257 * gain)):02x}" for c in channels)

    def rect(self, x, y, w, h, fill, outline="", width=1):
        self.canvas.create_rectangle(self.ox+x*self.k, self.oy+y*self.k,
                                     self.ox+(x+w)*self.k, self.oy+(y+h)*self.k,
                                     fill=self.display_color(fill), outline=self.display_color(outline), width=width)

    def text(self, x, y, value, size=24, anchor="center", color="#f4f4f4"):
        return self.canvas.create_text(self.ox+x*self.k, self.oy+y*self.k, text=value,
                                       font=("Segoe UI", -max(9, round(size*self.k))),
                                       anchor=anchor, fill=self.display_color(color))

    def zone(self, x, y, w, h, action):
        self.zones.append(((x, y, w, h), action))

    def image(self, img, x, y, w, h):
        if self.display_gain != 1:
            img = ImageEnhance.Brightness(img).enhance(self.display_gain)
        size = (max(1, round(w*self.k)), max(1, round(h*self.k)))
        bitmap = ImageTk.PhotoImage(img.resize(size, Image.Resampling.LANCZOS))
        self.photos.append(bitmap)
        self.canvas.create_image(self.ox+x*self.k, self.oy+y*self.k, image=bitmap, anchor="nw")

    def draw(self):
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        if min(w, h) < 10:
            return
        self.k = min(w/1000, h/750)
        self.display_gain = {"Low": .68, "Normal": 1, "High": 1.15}[self.s["brightness"]]
        self.ox, self.oy = (w-1000*self.k)/2, (h-750*self.k)/2
        self.canvas.delete("all")
        self.zones.clear()
        self.photos.clear()
        self.rect(0, 0, 1000, 750, "#050505")
        if self.sleeping:
            self.text(500, 375, "Sleep   /   Click to wake", 22)
        elif self.settings:
            self.draw_settings()
        else:
            self.draw_live()

    def draw_live(self):
        s = self.s
        pro = s["mode"] == "Pro"
        top, bottom = (49, 697) if pro else (0, 750)
        raw = self.scene.exposed(s["iso"], s["shutter"])
        frame = self.scene.frame(s["iso"], s["shutter"], s["aspect"], s["peaking"])
        if self.reviewing:
            frame = raw.crop(crop_box(*raw.size, s["aspect"]))
        scale = min(1000 / frame.width, (bottom-top) / frame.height)
        w, h = frame.width*scale, frame.height*scale
        x, y = (1000-w)/2, (top+bottom-h)/2
        self.frame_bounds = x, y, w, h
        self.image(frame, x, y, w, h)
        if self.reviewing:
            self.text(22, 26, "Image Review", 22, "w")
            return
        if pro:
            self.text(17, 24, "RAW   " + s["aspect"], 26, "w")
            self.text(918, 24, str(self.remaining), 26, "e")
            self.rect(933, 15, 42, 17, "", "#eeeeee", 2)
            self.rect(977, 20, 3, 7, "#eeeeee")
            for i in range(3):
                self.rect(937+i*12, 19, 9, 9, "#eeeeee")
        if self.focus:
            self.draw_focus(raw)
        if s["wave"]:
            self.draw_waveform(630 if self.quick else 687)
        if self.quick:
            self.rect(0, 641, 1000, 56, "#242424")
            for i, (key, label) in enumerate([
                ("aspect", "Aspect "+s["aspect"]), ("mode", "View "+s["mode"]),
                ("wave", "Waveform "+self.value("wave")), ("peaking", "Peaking "+self.value("peaking"))]):
                self.text(125+i*250, 669, label, 25)
                self.zone(i*250, 641, 250, 56, lambda k=key: self.quick_item(k))
        self.draw_exposure(pro)
        if self.popup:
            self.draw_popup()
        if self.flash:
            self.rect(2, 2, 996, 746, "", "#eeeeee", max(2, round(self.k*5)))

    def draw_exposure(self, pro):
        if pro or self.quick:
            self.rect(0, 697, 1000, 53, "#070707")
        s = self.s
        meter = .3 + math.log2(s["iso"]/400 * 250/s["shutter"])
        labels = [f"1/{s['shutter']}", "F"+s["aperture"], "ISO "+str(s["iso"]),
                  f"Meter {meter:+.1f}", "Settings" if self.quick else "Menu"]
        for i, (key, label) in enumerate(zip(("shutter", "aperture", "iso", "meter", "menu"), labels)):
            center = i*200+100
            if not pro and not self.quick:
                self.text(center+1, 726, label, 26, color="#222222")
            item = self.text(center, 724, label, 26)
            if key == "aperture" and s[key] != "—":
                end = (self.canvas.bbox(item)[2]-self.ox)/self.k
                self.text(end, 714, "M", 13, "w")
            if key == self.popup:
                self.rect(center-36, 744, 72, 2, "#ffffff")
            if key != "meter":
                self.zone(i*200, 697, 200, 53, lambda k=key: self.exposure_item(k))

    def draw_focus(self, raw):
        x, y, w, h = self.frame_bounds
        cx, cy = self.focus
        px, py = x+cx*w, y+cy*h
        for dx in (-1, 1):
            for dy in (-1, 1):
                ex, ey = px+dx*13, py+dy*10
                self.rect(min(ex, ex-dx*6), ey, 6, 1.6, "white")
                self.rect(ex, min(ey, ey-dy*5), 1.6, 5, "white")
        cw = max(1, raw.width//13)
        ch = round(cw*.75)
        left = max(0, min(raw.width-cw, round(cx*raw.width-cw/2)))
        upper = max(0, min(raw.height-ch, round(cy*raw.height-ch/2)))
        inset_y = 59 if self.s["mode"] == "Pro" else 10
        self.image(raw.crop((left, upper, left+cw, upper+ch)), 704, inset_y, 282, 211.5)
        self.rect(704, inset_y, 282, 211.5, "", "white", 2)
        if not self.quick:
            self.zone(704, inset_y, 282, 211.5, self.close_focus)

    def close_focus(self):
        self.focus = None

    def draw_waveform(self, bottom):
        x, y, w, h = 16, bottom-118, 280, 118
        self.rect(x, y, w, h, "#151515", "#666666")
        s = self.s
        self.image(self.scene.scope(s["iso"], s["shutter"], s["aspect"], s["kind"]),
                   x+31, y+8, w-37, h-16)
        for pct in (0, 50, 100):
            ty = y+8+(100-pct)*(h-16)/100
            self.text(x+28, ty, str(pct), 12, "e")
            self.rect(x+31, ty, w-37, .6, "#555555")

    def value(self, key):
        val = self.s[key]
        return ("On" if val else "Off") if isinstance(val, bool) else str(val)

    def quick_item(self, key):
        if key == "aspect":
            self.open_popup(key)
            return
        self.popup = None
        if key == "mode":
            self.s[key] = "Minimal" if self.s[key] == "Pro" else "Pro"
        else:
            self.s[key] = not self.s[key]
        self.quick = False
        self.save()

    def exposure_item(self, key):
        if key == "menu":
            self.popup = None
            if self.quick:
                self.settings, self.quick, self.expanded = True, False, None
            else:
                self.quick = True
        else:
            self.open_popup(key)

    def choices(self, key):
        return {"aspect": ASPECTS, "iso": ISO[::-1], "aperture": APERTURES,
                "shutter": SHUTTERS}[key]

    def open_popup(self, key):
        if self.popup == key:
            self.popup = None
            return
        self.popup = key
        choices = self.choices(key)
        self.offset = max(0, min(len(choices)-5, choices.index(self.s[key])-2))

    def draw_popup(self):
        key = self.popup
        choices = self.choices(key)
        left, width = {"aspect": (20, 211), "iso": (403, 194), "aperture": (203, 194),
                       "shutter": (3, 194)}[key]
        bottom = 641 if self.quick else 697
        shown = choices[self.offset:self.offset+5]
        top = bottom-49*len(shown)
        self.popup_bounds = left, top, width, bottom-top
        for i, value in enumerate(shown):
            y = top+i*49
            chosen = value == self.s[key]
            self.rect(left, y, width, 49, "#454545" if chosen else "#202020", "#424242")
            label = f"1/{value}" if key == "shutter" else str(value)
            self.text(left+16, y+24, label, 23, "w")
            if chosen:
                self.text(left+width-17, y+24, "✓", 22, "e")
            self.zone(left, y, width, 49, lambda v=value: self.pick_popup(v))
        if len(choices)>len(shown):
            step = (bottom-top)/len(choices)
            self.rect(left+width-4, top+step*self.offset, 3, step*len(shown), "#999999")

    def pick_popup(self, value):
        self.s[self.popup] = value
        self.popup = None
        self.save()

    def draw_settings(self):
        s = self.s
        for i, tab in enumerate(SETTINGS):
            x = i*1000/3
            self.text(x+1000/6, 57, tab, 37)
            if tab == s["tab"]:
                self.rect(x+80, 111, 173, 4, "white")
            self.zone(x, 0, 1000/3, 124, lambda t=tab: self.select_tab(t))
        self.rect(0, 124, 1000, 1, "#777777")
        rows = SETTINGS[s["tab"]]
        options = next((opts for _, key, opts in rows if key == self.expanded), ()) or ()
        row_h = min(114, 510/(len(rows)+len(options)))
        y = 125
        for label, key, opts in rows:
            selected = key == s["row"]
            self.rect(0, y, 1000, row_h, "#303030" if selected else "#101010")
            if selected:
                self.rect(0, y, 5, row_h, "white")
            self.text(35, y+row_h/2, label, 32, "w")
            self.text(965, y+row_h/2, self.value(key), 32, "e")
            self.rect(0, y+row_h-1, 1000, 1, "#626262")
            self.zone(0, y, 1000, row_h, lambda k=key, o=opts: self.setting(k, o))
            y += row_h
            if self.expanded == key:
                for opt in options:
                    chosen = s[key] == opt
                    self.rect(43, y, 957, row_h, "#454545" if chosen else "#222222")
                    self.text(80, y+row_h/2, opt, 28, "w")
                    if chosen:
                        self.text(965, y+row_h/2, "✓", 29, "e")
                    self.zone(43, y, 957, row_h, lambda v=opt: self.pick_setting(v))
                    y += row_h
        self.rect(0, 677, 1000, 1, "#666666")
        self.text(965, 716, "Done", 31, "e")
        self.zone(800, 678, 200, 72, self.done)

    def select_tab(self, tab):
        if tab != self.s["tab"]:
            self.s["tab"], self.s["row"] = tab, SETTINGS[tab][0][1]
        self.expanded = None
        self.save()

    def setting(self, key, options):
        self.s["row"] = key
        if options:
            self.expanded = None if self.expanded == key else key
        else:
            self.s[key] = not self.s[key]
            self.expanded = None
        self.save()

    def pick_setting(self, value):
        self.s[self.expanded] = value
        self.expanded = None
        self.save()
        self.schedule_sleep()

    def done(self):
        self.settings, self.expanded = False, None

    def click(self, event):
        self.canvas.focus_set()
        self.schedule_sleep()
        x, y = (event.x-self.ox)/self.k, (event.y-self.oy)/self.k
        if self.sleeping:
            self.wake()
        elif self.flash:
            return
        elif self.reviewing:
            self.finish_capture()
        else:
            if not (0 <= x <= 1000 and 0 <= y <= 750):
                return
            # A tap outside a popup dismisses it without operating the item underneath.
            if self.popup and not self.inside(x, y, self.popup_bounds):
                self.popup = None
                self.quick = False
            else:
                for bounds, action in reversed(self.zones):
                    if self.inside(x, y, bounds):
                        action()
                        break
                else:
                    if self.quick:
                        self.quick = False
                    elif not self.settings and self.inside(x, y, self.frame_bounds):
                        fx, fy, fw, fh = self.frame_bounds
                        self.focus = (x-fx)/fw, (y-fy)/fh
        self.draw()

    @staticmethod
    def inside(x, y, bounds):
        left, top, width, height = bounds
        return left <= x < left+width and top <= y < top+height

    def scroll(self, event):
        if self.popup and self.inside((event.x-self.ox)/self.k, (event.y-self.oy)/self.k, self.popup_bounds):
            self.schedule_sleep()
            limit = max(0, len(self.choices(self.popup))-5)
            self.offset = min(limit, max(0, self.offset + (-1 if event.delta > 0 else 1)))
            self.draw()

    def back(self, event=None):
        self.schedule_sleep()
        if self.sleeping:
            self.wake()
        elif self.reviewing:
            self.finish_capture()
        elif self.popup or self.expanded:
            self.popup = self.expanded = None
        elif self.settings:
            self.done()
        elif self.quick:
            self.quick = False
        else:
            self.focus = None
        self.draw()

    def key_capture(self, event):
        self.capture()
        return "break"

    def capture(self):
        self.schedule_sleep()
        if self.sleeping:
            self.wake()
        elif not self.flash and not self.reviewing and not self.settings and self.remaining:
            self.focus = self.popup = None
            self.quick = False
            self.remaining -= 1
            self.flash = True
            self.capture_timer = self.root.after(105, self.after_flash)
        self.draw()

    def after_flash(self):
        self.flash = False
        self.capture_timer = None
        if self.s["review"]:
            self.reviewing = True
            self.capture_timer = self.root.after(1250, self.finish_capture)
        self.draw()

    def finish_capture(self):
        if self.capture_timer:
            self.root.after_cancel(self.capture_timer)
        self.capture_timer = None
        self.reviewing = False
        self.draw()


if __name__ == "__main__":
    root = tk.Tk()
    Simulator(root)
    root.mainloop()
