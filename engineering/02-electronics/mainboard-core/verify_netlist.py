"""Check a KiCad root XML export against the AMB/FW package drawings, TI CAD and A1."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import pymupdf
from kiutils.footprint import Footprint


PROJECT = Path(__file__).resolve().parent
SOURCES = PROJECT.parents[2] / "research/03-compute/am62a-core/sources"
SENSOR = PROJECT.parent / "imx283-sensor"
ROWS = "A B C D E F G H J K L M N P R T U V W Y AA AB".split()
GND, PRE, IO, DIG, CORE, DDR, ANA = (
    "GND", "VSYS_3V3_PRE", "VIO_3V3", "VIO_1V8", "VCORE_0V85", "VDDR_1V1", "VDDA_1V8"
)


def equal(actual, expected, context):
    if actual != expected:
        raise ValueError(f"{context}: expected {expected!r}, found {actual!r}")


class Netlist:
    def __init__(self, path):
        self.xml = ET.parse(path)
        self.parts = {c.get("ref"): c for c in self.xml.findall("components/comp")}
        self.network = {}
        self.nodes = {}
        self.symbols = {
            (lib.get("lib"), lib.get("part")): {p.get("num"): p.get("name") for p in lib.findall("pins/pin")}
            for lib in self.xml.findall("libparts/libpart")
        }
        for net in self.xml.findall("nets/net"):
            name = net.get("name")
            nodes = {(n.get("ref"), n.get("pin")) for n in net.findall("node")}
            equal(len(nodes), len(net.findall("node")), f"duplicate node on {name}")
            for node in nodes:
                if node in self.network:
                    raise ValueError(f"{node} appears on two nets")
                self.network[node] = name
            self.nodes[name] = nodes

    def value(self, ref):
        return self.parts[ref].findtext("value")

    def library(self, ref):
        key = self.parts[ref].find("libsource")
        return self.symbols[(key.get("lib"), key.get("part"))]

    def net(self, ref, pin):
        return self.network[(ref, str(pin))]

    def name(self, ref, pin):
        return self.net(ref, pin).rsplit("/", 1)[-1]

    def pin_nets(self, ref, expected):
        for pin, name in expected.items():
            equal(self.name(ref, pin), name, f"{ref}.{pin}")

    def bridge(self, net_a, net_b, value, prefix="R"):
        # net_a and net_b are full KiCad net names, including hierarchical scope.
        matches = []
        for ref, pin in self.nodes[net_a]:
            if re.fullmatch(prefix + r"\d+", ref) and self.value(ref) == value and pin in {"1", "2"}:
                other = "2" if pin == "1" else "1"
                if self.net(ref, other) == net_b:
                    matches.append(ref)
        if not matches:
            raise ValueError(f"missing {prefix} ({value}) between {net_a} and {net_b}")
        return sorted(matches)

    def isolated(self, ref, pin):
        net = self.net(ref, pin)
        equal(self.nodes[net], {(ref, pin)}, f"isolated {ref}.{pin}")
        equal(net.startswith("unconnected-"), True, f"NC marker for {ref}.{pin}")


def package_chart(filename, page, x0, y0, dx, dy, columns, x_tol, y_tol, title):
    # Both cited figures are top views with horizontal columns and vertical ball letters.
    with pymupdf.open(SOURCES / filename) as pdf:
        pg = pdf[page - 1]
        if title not in pg.get_text():
            raise ValueError(f"wrong document revision or page: {filename} p{page}")
        cells = defaultdict(list)
        for w in pg.get_text("words"):
            x, y = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
            col, row = round((x - x0) / dx), round((y - y0) / dy)
            if 0 <= col < columns and 0 <= row < len(ROWS):
                if abs(x - x0 - col * dx) <= x_tol and abs(y - y0 - row * dy) <= y_tol:
                    cells[ROWS[row] + str(col + 1)].append(w)
    return {pad: "".join(w[4] for w in sorted(ws, key=lambda w: (round(w[1], 1), w[0]))).upper()
            for pad, ws in cells.items()}


def check_packages(n):
    expected = {
        "U1": ("AM62A74AUMHAAMBR", 484, 16), "U2": ("MT53E1G32D2FW-046 AUT:B", 200, 6),
        "U3": ("TPS65931211RWERQ1", 57, 2), "J201": ("FH41-31S-0.5SH(05)", 39, 1),
    }
    equal([r for r in n.parts if n.value(r).upper().startswith("AM62A")], ["U1"], "one physical SoC")
    equal({"U201", "PS201"}.intersection(n.parts), set(), "A1 reference components excluded")
    equal(len(n.xml.findall("design/sheet")), 18, "root hierarchy")
    for ref, (value, count, units) in expected.items():
        equal(n.value(ref), value, ref)
        instance = n.parts[ref]
        equal(len(instance.findall("units/unit")), units, ref + " units")
        pads = [p.get("num") for p in instance.findall("units/unit/pins/pin")]
        equal(len(pads), count, ref + " physical pins across all units")
        pins = set(n.library(ref))
        equal(set(pads), pins, ref + " symbol-instance coverage")
        equal({p for r, p in n.network if r == ref}, pins, ref + " XML endpoint coverage")
        fp = instance.findtext("footprint").split(":")[1]
        land = Footprint.from_file(str(PROJECT / "EIDOS_Land.pretty" / (fp + ".kicad_mod")))
        equal({p.number for p in land.pads if p.number}, pins, ref + " footprint pad numbers")
    soc = package_chart("am62a7.pdf", 10, 90.05, 244.3, 21.26, 21.26, 22, 10.1, 8, "Pin Diagrams")
    mem = package_chart("micron-z42m.pdf", 22, 123.63, 140.4, 33.94, 19.97, 12, 16, 7, "Dual-Channel, Dual-Rank")
    for ref, chart in (("U1", soc), ("U2", mem)):
        drawn = {p: name.upper() for p, name in n.library(ref).items()}
        equal(set(drawn), set(chart), ref + " package drawing ball numbers")
        for p in chart:
            equal(drawn[p], chart[p], ref + "." + p + " package drawing name")
    with ZipFile(SOURCES / "amb-ibis.zip") as z:
        ibis = z.read("sprm785c.ibs").decode("latin-1").split("[Pin]", 1)[1].split("[", 1)[0]
    old = {t[0]: t[1].upper() for line in ibis.splitlines() if len(t := line.split()) >= 3
           and re.fullmatch(r"[A-Z]{1,2}\d+", t[0])}
    equal(set(old), set(soc), "IBIS package")
    aliases = {"C6": "IFORCE", "D6": "VSENSE", "E7": "ATEST0", "F6": "DDR0_ATB1",
               "F10": "TEMP_DIODE_P", "G7": "DDR0_ATB0", "U11": "CSI0_ATB_1_H",
               "V11": "CSI0_ATB_0_H", "H12": "VMON_ER_VSYS"}
    for pad, cur in soc.items():
        equal(old[pad], aliases.get(pad, cur), "IBIS signal " + pad)
        if cur.startswith("RSVD"):
            n.isolated("U1", pad)
    return soc, mem


def check_ddr(n):
    with ZipFile(SOURCES / "sk-amb-revb.zip") as z:
        alg = z.read("sprr491b/PROC135A/3_BoardFile/Altium_ASCII/PROC135A_BRD.alg").decode("latin-1")
    active = False
    reference = defaultdict(set)
    for line in alg.splitlines():
        if line.startswith("A!"):
            active = line.startswith("A!NET_NAME_SORT!NODE_SORT!NET_NAME!REFDES!PIN_NUMBER!PIN_NAME!")
        if active and line.startswith("S!"):
            _, _, _, net, ref, pin, *_ = line.split("!")
            if ref in ("U18", "U26") and net.startswith("LPDDR4_"):
                reference[net[7:]].add(("U1" if ref == "U18" else "U2", pin))
    equal(len(reference), 64, "reference LPDDR4 signal and calibration networks")
    renames = {"RESET_N": "RST_N", "CAL0": "CAL", "ODT_CA_A": "ODT_A", "ODT_CA_B": "ODT_B"}
    for suffix, expected in reference.items():
        name = "DDR_" + renames.get(suffix, suffix)
        ref, pin = min(expected)
        net = n.net(ref, pin)
        equal(n.name(ref, pin), name, f"TI {suffix} at {ref}.{pin}")
        equal({node for node in n.nodes[net] if node[0] in {"U1", "U2"}}, expected, "TI CAD " + name)
        if re.fullmatch(r"(DQ.*|DMI.*|C[ASK].*)", suffix) and suffix != "CAL0":
            equal(n.nodes[net], expected, "no extra branch on " + name)
    for name, rail, value in (("DDR_CAL", GND, "240R 1%"), ("DDR_ZQ0", DDR, "240R 1%"),
                              ("DDR_ZQ1", DDR, "240R 1%"), ("DDR_ODT_A", DDR, "2.2k"),
                              ("DDR_ODT_B", DDR, "2.2k"), ("DDR_RST_N", GND, "10k")):
        n.bridge(name, rail, value)
    return reference


def check_power(n, soc, mem):
    domain = {"VSS": GND, "VDD_CORE": CORE, "VDDR_CORE": CORE, "VDD_CANUART": CORE,
              "VDDS_DDR": DDR, "VDDS_DDR_C": DDR, "VDDS_OSC0": "ANA_OSC_1V8",
              "VDDA_MCU": "ANA_PLL_1V8", "VDDA_1P8_CSIRX0": "ANA_CSI_1V8",
              "VDDA_CORE_CSIRX0": "CORE_CSI", "VDDA_CORE_USB": "CORE_USB", "VDDA_1P8_USB": ANA,
              "VDDA_3P3_USB": IO, "VDDA_DDR_PLL0": "CORE_DDR_PLL", "VDDSHV_CANUART": IO,
              "VDDSHV_MCU": IO, "VMON_VSYS": GND, "VMON_3P3_SOC": IO, "VMON_1P8_SOC": DIG, "VPP": GND}
    domain.update({f"VDDSHV{i}": rail for i, rail in enumerate([DIG, DIG, IO, IO, DIG, IO, DIG])})
    domain.update({f"VDDA_PLL{i}": "ANA_PLL_1V8" for i in range(5)})
    domain.update({f"VDDA_TEMP{i}": ANA for i in range(3)})
    domain_count = 0
    for pin, name in soc.items():
        if name.startswith(("VDD", "VSS", "VMON", "VPP")):
            n.pin_nets("U1", {pin: domain[name]})
            domain_count += 1
        if name.startswith("CAP_VDDS"):
            net = n.net("U1", pin)
            refs = n.bridge(net, GND, "1uF", "C")
            equal(n.nodes[net], {("U1", pin), (refs[0], "1")}, "private decoupling " + name)
    for pin, name in mem.items():
        if name in {"NC", "DNU"}:
            n.isolated("U2", pin)
        if name in {"VSS", "VDD1", "VDD2", "VDDQ"}:
            n.pin_nets("U2", {pin: {"VSS": GND, "VDD1": "MEM_VDD1_1V8", "VDD2": DDR, "VDDQ": DDR}[name]})
    n.pin_nets("U3", {**dict.fromkeys([4, 48, 26, 17, 45, 54, 35, 8, 12], PRE),
                      **dict.fromkeys([5, 6, 21, 42, 51, 52, 57], GND),
                      22: CORE, 49: IO, 50: DDR, 37: DIG, 7: ANA, 10: DIG,
                      9: "LDO3_0V85_IDLE", 20: "CORE_RUN", 24: "STRAP_CORE_HIGH",
                      41: "WDOG_OFF", 46: "NSLEEP_HIGH", 47: "IO3V3_EN"})
    n.pin_nets("U4", {1: PRE, 2: PRE, 4: PRE, 3: "IO3V3_EN", 7: IO, 8: IO, 5: GND, 9: GND})
    for phase, (pins, rail) in enumerate([([27, 28], CORE), ([15, 16], CORE), ([43, 44], CORE),
                                          ([55, 56], DDR), ([34], DIG)], 1):
        coil = f"L{phase}"
        net = n.net(coil, 1)
        equal(n.nodes[net], {("U3", str(p)) for p in pins} | {(coil, "1")}, f"phase {phase} switch node")
        n.pin_nets(coil, {2: rail})
        equal(n.value(coil), "0.47uH", coil)
    for rail, strap in [(PRE, "CORE_RUN"), (PRE, "NSLEEP_HIGH"), (IO, "STRAP_CORE_HIGH"), (IO, "WDOG_OFF")]:
        n.bridge(rail, strap, "10k")
    for src, dest, value in [(CORE, "CORE_CSI", "26R"), (CORE, "CORE_USB", "26R"),
                             (CORE, "CORE_DDR_PLL", "26R"), (ANA, "ANA_PLL_1V8", "120R"),
                             (ANA, "ANA_CSI_1V8", "120R"), (ANA, "ANA_OSC_1V8", "120R"),
                             (DIG, "MEM_VDD1_1V8", "120R")]:
        n.bridge(src, dest, value + " @100MHz", "FB")
    equal(len(n.nodes["LDO3_0V85_IDLE"]), 2, "LDO3 local output only")
    n.bridge("LDO3_0V85_IDLE", GND, "2.2uF", "C")
    return domain_count


def check_control(n, soc):
    n.pin_nets("X1", {1: "ANA_OSC_1V8", 4: "ANA_OSC_1V8", 2: GND, 3: "XO_25M"})
    n.pin_nets("U1", {"A12": "REFCLK_25M", "A11": GND, "A7": "MCU_POR_N", "A8": "WK_XI",
                       "A9": "WK_XO", "C12": "MCU_RESET_N", "E19": "WARM_RESET_N", "C15": "SYS_FAIL_N"})
    n.pin_nets("U3", {25: "PM_POR_N", 14: "PM_INT_N", 38: "PM_XI", 39: "PM_XO", 40: "PM_OSC_CAP",
                      31: "PM_SCL_3V3", 30: "PM_SDA_3V3", 32: "MCU_PM_SCL", 33: "MCU_PM_SDA"})
    n.pin_nets("U5", {2: "PM_POR_N", 4: "MCU_POR_N", 5: "ANA_OSC_1V8", 3: GND})
    for a, b, value in [("XO_25M", "REFCLK_25M", "22R"), ("ANA_OSC_1V8", "PM_POR_N", "4.7k"),
                        ("MCU_POR_N", GND, "4.7k"), ("WK_CRYSTAL_O", "WK_XO", "0R"),
                        (DIG, "WARM_RESET_N", "10k"), (IO, "MCU_RESET_N", "10k"), (DIG, "SYS_FAIL_N", "10k")]:
        n.bridge(a, b, value)
    for a, b, value in [("PM_XI", "PM_XO", "6pF"), ("WK_XI", "WK_CRYSTAL_O", "18pF")]:
        n.bridge(a, b, "32.768kHz", "Y")
        for arm in (a, b):
            n.bridge(arm, GND, value, "C")
    n.pin_nets("U1", {"D17": "PM_SCL_1V8", "E16": "PM_SDA_1V8", "E12": "MCU_PM_SCL",
                      "D9": "MCU_PM_SDA", "F17": "PM_INT_N"})
    n.pin_nets("U6", {1: GND, 2: DIG, 3: "PM_SCL_1V8", 4: "PM_SDA_1V8",
                      5: "PM_SDA_3V3", 6: "PM_SCL_3V3", 7: "XLAT_BIAS", 8: "XLAT_BIAS"})
    n.bridge(IO, "XLAT_BIAS", "200k")
    boot = {}
    for pad, signal in soc.items():
        m = re.fullmatch(r"GPMC0_AD(\d+)", signal)
        if m and int(m[1]) < 16:
            bit = int(m[1])
            name = n.net("U1", pad)
            equal(n.name("U1", pad), f"BOOT{bit:02}", "ROM sampled pad " + pad)
            resistor = [r for r, _ in n.nodes[name] if r.startswith("R") and n.value(r) == "10k"]
            equal(len(resistor), 1, f"strap {bit}")
            ends = {n.net(resistor[0], p) for p in (1, 2)} - {name}
            if ends not in ({GND}, {IO}):
                raise ValueError(f"{pad} has invalid strap rail {ends}")
            boot[bit] = (ends == {IO}, name)
    equal(set(boot), set(range(16)), "ROM strap set")
    word = sum(1 << bit for bit, (high, _) in boot.items() if high)
    equal(word, 0x0643, "default boot word")
    recovery = word
    for jumper, bit, rail in [("JP1", 4, IO), ("JP2", 9, GND)]:
        equal(n.value(jumper), "OPEN", jumper + " default")
        n.pin_nets(jumper, {1: rail})
        n.bridge(n.net(jumper, 2), boot[bit][1], "470R")
        recovery = (recovery | (1 << bit)) if rail == IO else (recovery & ~(1 << bit))
    equal(recovery, 0x0453, "forced boot word")
    return word, recovery


def check_pinmux(n):
    # SPRSP77F Table 5-1. Each merged ball cell spans the pad's alternative functions.
    assignments = {
        24: {"C17": ("CAM_SCL", "I2C1_SCL", 0), "E17": ("CAM_SDA", "I2C1_SDA", 0),
             "C18": ("CAM_D12_EN", "GPIO1_25", 7), "B17": ("CAM_PRE_EN", "GPIO1_24", 7)},
        37: {"A17": ("CAM_XCLR", "GPIO1_17", 7), "D16": ("CAM_AVDD_PG", "GPIO1_15", 7),
             "C16": ("CAM_AV_EN", "GPIO1_16", 7), "B15": ("CAM_CLK_EN", "GPIO1_18", 7),
             "E15": ("CAM_XVS", "GPIO1_19", 7)},
        38: {"F14": ("CAM_IO_EN", "GPIO1_22", 7), "C15": ("SYS_FAIL_N", "GPIO1_23", 7)},
    }
    with pymupdf.open(SOURCES / "am62a7.pdf") as pdf:
        for page, pads in assignments.items():
            pg = pdf[page - 1]
            words = pg.get_text("words")
            # Horizontal table rules which cross the ANF column also divide the AMB ball cells.
            edges = {e[1].y for drawing in pg.get_drawings() for e in drawing["items"] if e[0] == "l"
                     and abs(e[1].y - e[2].y) < 0.05 and min(e[1].x, e[2].x) < 100 < max(e[1].x, e[2].x)}
            for pad, (net, function, mode) in pads.items():
                n.pin_nets("U1", {pad: net})
                (ball,) = [w for w in words if w[4] == pad and 53 < w[0] < 88]
                y = (ball[1] + ball[3]) / 2
                top, bottom = max(t for t in edges if t < y), min(t for t in edges if t > y)
                row = [w for w in words if top < (w[1] + w[3]) / 2 < bottom]
                powers = {w[4] for w in row if 580 < w[0] < 620 and w[4].startswith("VDD")}
                equal(powers, {"VDDSHV0"}, f"{pad} I/O domain")
                (func,) = [w for w in row if w[4] == function and 200 < w[0] < 222]
                codes = [w[4] for w in row if 325 < w[0] < 338 and abs(w[1] - func[1]) < 1]
                equal(codes, [str(mode)], f"{pad} {function} mux")


def check_camera(n):
    sensor = Netlist(SENSOR / "review/sensor-a.xml")
    refboard = Netlist(SENSOR / "review/main-interface.xml")
    lines = (SENSOR / "INTERFACE.md").read_text(encoding="utf-8").splitlines()
    rows = [line.strip("|").split("|") for line in lines if re.match(r"^\| (?:\d+|S\d|MP\d) \|", line)]
    expected_pins = {str(i) for i in range(1, 32)} | {"S1", "S2", "S3", "S4", "S5", "S6", "MP1", "MP2"}
    equal({r[0].strip() for r in rows}, expected_pins, "A1 contract pads")
    equal(len(rows), 39, "A1 contract rows")
    for row in rows:
        a, b, net, sensor_ep, main_ep = [cell.strip() for cell in row[:5]]
        equal(a, b, "straight-through connector")
        for board, ref in [(n, "J201"), (sensor, "J1"), (refboard, "J201")]:
            equal(board.name(ref, a), net, f"{ref}.{a} vs A1")
        ar, ap = sensor_ep.split(".")
        br, bp = main_ep.split(".")
        equal(sensor.net(ar, ap), sensor.net("J1", a), "sensor endpoint " + sensor_ep)
        equal(refboard.net(br, bp), refboard.net("J201", a), "reference endpoint " + main_ep)
        if br == "U201":
            equal(n.net("U1", bp), n.net("J201", a), "real SoC endpoint " + bp)
            if net != GND:
                equal(n.nodes[n.net("J201", a)], {("J201", a), ("U1", bp)}, "point-to-point " + net)
        else:
            reg, pads = {"CAM_1V8": ("U8", [7, 8]), "CAM_3V3": ("U7", [7, 8]), "CAM_1V2": ("U9", [1, 2])}[net]
            for p in pads:
                equal(n.net(reg, p), n.net("J201", a), f"controlled supply {reg}.{p}")
    for reg, src, out, en in [("U7", IO, "CAM_3V3", "CAM_PRE_EN"), ("U8", DIG, "CAM_1V8", "CAM_IO_EN")]:
        n.pin_nets(reg, {1: src, 2: src, 3: en, 4: IO, 7: out, 8: out, 5: GND, 9: GND})
        n.bridge(n.net(reg, 6), GND, "10nF", "C")
    n.pin_nets("U9", {1: "CAM_1V2", 2: "CAM_1V2", 9: DIG, 10: DIG, 6: GND, 7: "CAM_D12_EN", 8: "CAM_NR_SS"})
    for a, b, value in [("CAM_1V2", "CAM_FB", "10k 0.1%"), ("CAM_FB", GND, "20k 0.1%"), ("CAM_1V2", GND, "220R 1%")]:
        n.bridge(a, b, value)
    for pin, name in [("B17", "CAM_PRE_EN"), ("C18", "CAM_D12_EN"), ("F14", "CAM_IO_EN")]:
        n.pin_nets("U1", {pin: name})
        n.bridge(name, GND, "47k")
    for pad in ("V10", "W10", "U7"):
        n.bridge(n.net("U1", pad), GND, "499R 1%")
    return len(rows)


def run(xml_path, erc_path):
    n = Netlist(xml_path)
    soc, mem = check_packages(n)
    ref = check_ddr(n)
    count = check_power(n, soc, mem)
    word, recovery = check_control(n, soc)
    check_pinmux(n)
    camera_count = check_camera(n)
    erc = json.loads(erc_path.read_text(encoding="utf-8"))
    equal(set(erc["included_severities"]), {"error", "warning", "exclusion"}, "ERC severities")
    equal(len(erc["sheets"]), 18, "ERC hierarchy")
    equal(sum(len(s["violations"]) for s in erc["sheets"]), 0, "ERC violations")
    live = sum(not k.startswith("unconnected-") for k in n.nodes)
    lines = [
        "# 主板根页网表核对", "",
        f"{n.xml.findtext('design/tool')} 从 EIDOS-Mainboard.kicad_sch 导出。"
        f"18 页，{len(n.parts)} 个物理器件，{len(n.nodes)} 个网表项，其中 {live} 个为连接网，其余为单脚 NC 记录。",
        "", "完整网表 SHA-256 为 " + hashlib.sha256(xml_path.read_bytes()).hexdigest() + "。", "",
        "| 核对对象 | 通过的条件 |", "|---|---|",
        "| 层次与封装 | 唯一 U1 为 AM62A74AUMHAAMBR。U1、U2、U3、J201 分别有 16、6、2、1 个符号单元和 484、200、57、39 个物理端点。符号、实例、网表和本地封装的焊盘编号集合一致。 |",
        "| SoC 球位 | TI SPRSP77F 图 5-1 的 484 个坐标与引脚名称逐一匹配。又核对 SPRM785C IBIS。八个旧测试别名按当前手册留空，H12 按当前 VMON_VSYS 定义处理。 |",
        "| LPDDR4 球位 | Micron Z42M Rev. F 图 5 双通道、双秩 FW 的 200 个坐标和网络名逐一匹配。12 个 DNU 和 5 个 NC 各自孤立。 |",
        f"| DDR 连接 | 对 TI PROC135A 原始 CAD 的 {len(ref)} 个 LPDDR4 网络逐一比对两芯片物理球位集合。检查高速网上无额外支路，以及 CAL、ZQ、ODT、RESET 的电阻与去向。 |",
        f"| 电源 | {count} 个 SoC 电源、监测及地球位逐一检查。九个 CAP_VDDS 各自只接一颗 1 µF 对地。U1 的 111 个 VSS、U2 的 58 个 VSS 全归公共地。 |",
        "| 转换及滤波 | U3 五组 SW 分别进 L1–L5。前三相在电感后合并并回授。BUCK4/5、U4、LDO4、七条磁珠支路和仅接本地电容的 LDO3 按网核对。 |",
        f"| 时钟、复位与启动 | 25 MHz 源串阻到 A12、A11 接地、两套 32.768 kHz 谐振器的负载和 A7 POR 缓冲均匹配。从 16 个实际 10 kΩ 电阻读得 0x{word:04X}，闭合两处恢复跨接后为 0x{recovery:04X}。 |",
        f"| 相机 A1 | 对照正式针表、A 板网表及接口参考网表逐针核对 {camera_count} 个焊脚。主板检查直达 U1 的 17 条线、独立使能和 U7/U8/U9 实际输出。25 脚直达 U1.C16，对端 U2.7。 |",
        "| 引脚复用 | 逐球核对 TI 引脚属性表中七条相机控制、三个电源使能及 SYS_FAIL_N 的功能编号与 VDDSHV0 电压域。C17/E17 使用 I²C1 mode 0，其余九个 GPIO 使用 mode 7，实际 bank 电源为 1.8 V。 |",
        f"| ERC | KiCad {erc['kicad_version']} 根页检查，18 页错误、警告、排除合计 0。工具默认忽略的规则原样记录于 erc.json。 |",
        "", "## 数据字节组", "", "表内两个球位序列均按 DQ 位序递增。DQS 另列 P/N。", "",
        "| 数据位 / 通道 | U1 球位 | U2 球位 | DMI，U1 → U2 | DQS P/N，U1 → U2 |", "|---|---|---|---|---|",
    ]
    def pair(s):
        p = dict(ref[s])
        return p["U1"], p["U2"]
    for byte in range(4):
        dqs = [pair(f"DQS{byte}_{s}") for s in ("P", "N")]
        dq = [pair(f"DQ{i}") for i in range(byte * 8, byte * 8 + 8)]
        dm = pair(f"DMI{byte}")
        lines.append(f"| {byte*8}–{byte*8+7} / {'AB'[byte//2]} | {' '.join(p[0] for p in dq)} | "
                     f"{' '.join(p[1] for p in dq)} | {dm[0]} → {dm[1]} | "
                     f"{dqs[0][0]}/{dqs[1][0]} → {dqs[0][1]}/{dqs[1][1]} |")
    lines.extend(["", "## 命令、控制与校准", "", "| 网络 | U1 | U2 |", "|---|---|---|"])
    for s in [f"CA{i}" for i in range(6)] + ["CK_P", "CK_N", "CKE0", "CKE1", "CS0_A", "CS1_A", "CS0_B", "CS1_B", "RESET_N", "CAL0", "ZQ0", "ZQ1", "ODT_CA_A", "ODT_CA_B"]:
        pins = ref[s]
        lines.append("| " + " | ".join([s] + [", ".join(sorted(p for r, p in pins if r == chip)) or "—" for chip in ("U1", "U2")]) + " |")
    counts = Counter(mem.values())
    lines.extend(["", f"U2 的 VDD1 共 {counts['VDD1']} 球，接滤波后的 1.8 V。VDD2 共 {counts['VDD2']} 球、VDDQ 共 {counts['VDDQ']} 球，同接 1.1 V。",
                  "", "网表检查覆盖端点及指定无源器件。器件模型、板级阻抗、训练、时序波形、掉电和负载性能须分别验证。"])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--netlist", type=Path, default=PROJECT / "review/mainboard.xml")
    parser.add_argument("--erc", type=Path, default=PROJECT / "review/erc.json")
    parser.add_argument("--report", type=Path, help="write the Markdown report after all checks pass")
    args = parser.parse_args()
    report = run(args.netlist, args.erc)
    if args.report:
        args.report.write_text(report, encoding="utf-8")
    else:
        print(report)
