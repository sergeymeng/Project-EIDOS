"""Check both camera schematics against the A1 pin table and Sony E17Y03."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent
PROJECTS = ("sensor-a", "main-interface")
CONTACTS = {str(n) for n in range(1, 32)} | {f"S{n}" for n in range(1, 7)} | {"MP1", "MP2"}
LANES = {f"CSI0_{lane}_{pol}" for lane in ("D0", "D1", "CLK", "D2", "D3") for pol in "PN"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Netlist:
    def __init__(self, path):
        tree = ET.parse(path)
        self.pin_net = {}
        self.nodes = {}
        self.classes = {}
        self.parts = {e.get("ref"): e.findtext("value") for e in tree.findall("./components/comp")}
        self.symbols = {
            part.get("part"): {p.get("num"): p.get("name") for p in part.findall("pins/pin")}
            for part in tree.findall("./libparts/libpart")
        }
        for net in tree.findall("./nets/net"):
            name = net.get("name").lstrip("/")
            self.classes[name] = set(net.get("class", "").split(","))
            self.nodes[name] = set()
            for node in net.findall("node"):
                endpoint = f"{node.get('ref')}.{node.get('pin')}"
                require(endpoint not in self.pin_net, f"Duplicate endpoint {endpoint}")
                self.nodes[name].add(endpoint)
                self.pin_net[endpoint] = name

    def expect(self, endpoint, net):
        actual = self.pin_net.get(endpoint)
        require(actual == net, f"{endpoint}: expected {net}, found {actual}")

    def part(self, ref, value, top, bottom):
        require(self.parts.get(ref) == value, f"{ref}: expected value {value}")
        self.expect(f"{ref}.1", top)
        self.expect(f"{ref}.2", bottom)


def check_interface(a, b, verbose):
    columns = []
    for line in (HERE / "INTERFACE.md").read_text(encoding="utf8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) == 6 and cells[0] in CONTACTS:
            columns.append(cells)
    for col, netlist, ref in [(0, a, "J1"), (1, b, "J201")]:
        documented = [row[col] for row in columns]
        exported = {p.split(".")[1] for p in netlist.pin_net if p.startswith(ref + ".")}
        require(len(documented) == len(set(documented)), f"{ref}: repeated contact")
        require(set(documented) == exported == CONTACTS, f"{ref}: missing or extra contacts")
    seen_lanes = set()
    for pin_a, pin_b, net, end_a, end_b, _ in columns:
        j_a, j_b = f"J1.{pin_a}", f"J201.{pin_b}"
        require(pin_a == pin_b, f"A1 requires straight-through contacts: {j_a}, {j_b}")
        for netlist, connector, endpoint in [(a, j_a, end_a), (b, j_b, end_b)]:
            netlist.expect(connector, net)
            netlist.expect(endpoint, net)
            if net in LANES:
                require(netlist.nodes[net] == {connector, endpoint}, f"Extra D-PHY connection: {net}")
                require("CSI2_100R" in netlist.classes[net], f"Missing differential class: {net}")
        if net in LANES:
            require(net not in seen_lanes, f"Duplicate lane signal: {net}")
            seen_lanes.add(net)
        if verbose:
            print(f"{j_a:8s} {j_b:10s} {net:15s} {end_a:8s} {end_b}")
    require(seen_lanes == LANES, "Incomplete D-PHY lane or polarity")


def check_sensor(a):
    # Positions are read in the bottom view on E17Y03 p. 7. The four large corner lands
    # have separate local names. The centre void has no round lands at F/G/H 5-7.
    round_pads = {
        f"{column}{row}" for column in "ABCDEFGHJKLMN" for row in range(1, 12)
        if not (column in "ABMN" and row in (1, 2, 10, 11))
        and not (column in "FGH" and row in (5, 6, 7))
    }
    corners = {"MP1", "MP2", "MP3", "MP4"}
    names = a.symbols["IMX283EQJ-C"]
    require(set(names) == round_pads | corners and len(round_pads) == 118, "Sony package positions")
    exported = {p.split(".")[1] for p in a.pin_net if p.startswith("U1.")}
    require(exported == set(names), "Missing sensor pad in netlist")
    for net, balls in {
        "AVDD_2V9": "A3 A4 A6 A8 A9 C1 C11 D9",
        "CAM_1V2": "D1 D11 G1 G11 J1 J11 K1 K11 H4 J4 J7 J8 L8",
        "CAM_1V8": "L10 H9",
        "GND": "B3 B4 B5 B7 B8 B9 C2 C10 D2 D10 G2 G10 H2 H3 H10 J2 J10 K2 K4 K7 K8 K10 L7 L9 N4 G8",
        "SENSOR_XHS": "F10", "SENSOR_INCK": "L2",
    }.items():
        for ball in balls.split():
            a.expect(f"U1.{ball}", net)
    test = {"C6", "C7", "C8", "E8", "F8", "F9", "H8"}
    nc = {p for p, name in names.items() if name == "NC"}
    require(len(nc) == 42 and all(names[p] == "NC_CORNER" for p in corners), "NC group count")
    for pad in nc | corners | test:
        endpoint = f"U1.{pad}"
        net = a.pin_net[endpoint]
        require(net.startswith("unconnected-") and a.nodes[net] == {endpoint}, f"Isolate {endpoint}")

    # Individual applications of E17Y03 p. 15, in schematic-reference order.
    for start, values, rail in [
        (11, "100n 100n 1u 1u 4.7u 4.7u 1u 1u", "AVDD_2V9"),
        (23, "1u 1u 1u 1u 1u 1u 1u 100n 100n 1u 100n 100n 1n 1n 100n 1n 1u", "CAM_1V2"),
        (40, "100n", "CAM_1V8"),
    ]:
        for num, value in enumerate(values.split(), start):
            a.part(f"C{num}", value, rail, "GND")
    for ref, ball, name, value in [(19, "C5", "VBGR", "100n"), (20, "C3", "VRLT", "4.7u"),
                                   (21, "C4", "VRLS", "1u"), (22, "B6", "VLOADLM", "4.7u")]:
        net = f"Analog and bias/{name}"
        a.part(f"C{ref}", value, net, "GND")
        require(a.nodes[net] == {f"U1.{ball}", f"C{ref}.1"}, f"Reference isolation: {name}")


def check_front_end(a, b):
    for ref, val, rail in [("C1", "22u", "CAM_3V3"), ("C2", "22u", "AVDD_2V9"),
                           ("C3", "100n", "Power and clock/NR_SS"), ("C4", "100n", "CAM_1V8"),
                           ("C41", "22u", "CAM_1V2"), ("C42", "22u", "CAM_1V8")]:
        a.part(ref, val, rail, "GND")
    for net, pads in {"CAM_3V3": "9 10", "AVDD_2V9": "1 2", "GND": "4 6 11",
                      "Power and clock/LDO_FB": "3", "Power and clock/NR_SS": "8",
                      "CAM_AV_EN": "7", "CAM_AVDD_PG": "5"}.items():
        for pad in pads.split():
            a.expect(f"U2.{pad}", net)
    for pad, net in enumerate(["CAM_CLK_EN", "GND", "Power and clock/XO_OUT", "CAM_1V8"], 1):
        a.expect(f"Y1.{pad}", net)
    for ref, value, top, bottom in [
        ("R1", "13.7k 0.1%", "AVDD_2V9", "Power and clock/LDO_FB"),
        ("R2", "5.23k 0.1%", "Power and clock/LDO_FB", "GND"),
        ("R3", "10k", "CAM_1V8", "CAM_AVDD_PG"),
        ("R4", "33R", "Power and clock/XO_OUT", "SENSOR_INCK"),
        ("R5", "4.7k", "CAM_CLK_EN", "GND"), ("R6", "47k", "SENSOR_INCK", "GND"),
        ("R7", "2.2k", "CAM_1V8", "CAM_SCL"), ("R8", "2.2k", "CAM_1V8", "CAM_SDA"),
        ("R9", "10k", "CAM_1V8", "CAM_XVS"), ("R10", "10k", "CAM_1V8", "SENSOR_XHS"),
        ("R11", "10k", "CAM_XCLR", "GND"), ("R12", "549R 1%", "AVDD_2V9", "GND"),
        ("R13", "10k", "CAM_AV_EN", "GND"),
    ]:
        a.part(ref, value, top, bottom)
    b.part("R201", "499R 1%", "RCAL", "GND")
    for pad, net in {"T11": "B_VDD_CORE", "T12": "B_CSI_1V8", "G14": "B_IO0_1V8",
                     "H13": "B_IO0_1V8", "V10": "RCAL", "W14": "GND"}.items():
        b.expect(f"U201.{pad}", net)
    for i, net in enumerate(["AVDD_2V9", "CAM_1V2", "CAM_1V8", "SENSOR_INCK", "CAM_XCLR",
                            "CAM_XVS", "SENSOR_XHS", "GND", "CAM_SCL", "CAM_SDA"], 1):
        a.expect(f"TP{i}.1", net)


def inspect_exports(folder, verbose):
    for project in PROJECTS:
        report = json.loads((folder / f"{project}-erc.json").read_text(encoding="utf8"))
        require(all(not sheet["violations"] for sheet in report["sheets"]), f"{project}: ERC violations")
        require(len(report["sheets"]) == (5 if project == "sensor-a" else 1), f"{project}: sheet count")
    a, b = (Netlist(folder / f"{project}.xml") for project in PROJECTS)
    check_interface(a, b, verbose)
    check_sensor(a)
    check_front_end(a, b)
    print("PASS: 31 cable contacts, 6 shield contacts and 2 fittings per connector; 5 D-PHY pairs.")
    print("PASS: 118 circular + 4 corner lands; sensor bypass, clock, supply, control and RX calibration.")
    print("PASS: both KiCad ERC reports are clear (5 + 1 sheets).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saved", action="store_true", help="inspect the delivered XML and ERC snapshots")
    parser.add_argument("--verbose", action="store_true", help="print both endpoints for every contact")
    parser.add_argument("--kicad-cli", help="explicit path to kicad-cli")
    args = parser.parse_args()
    if args.saved:
        inspect_exports(HERE / "review", args.verbose)
        return
    cli = args.kicad_cli or os.getenv("KICAD_CLI") or shutil.which("kicad-cli")
    if not cli and Path("D:/KiCad/bin/kicad-cli.exe").is_file():
        cli = "D:/KiCad/bin/kicad-cli.exe"
    if not cli:
        parser.error("Set --kicad-cli to the KiCad executable, or check snapshots with --saved.")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for project in PROJECTS:
            sheet = HERE / f"{project}.kicad_sch"
            subprocess.run([cli, "sch", "erc", "--severity-all", "--exit-code-violations", "--format",
                            "json", "-o", folder / f"{project}-erc.json", sheet], check=True)
            subprocess.run([cli, "sch", "export", "netlist", "--format", "kicadxml",
                            "-o", folder / f"{project}.xml", sheet], check=True)
        inspect_exports(folder, args.verbose)


if __name__ == "__main__":
    main()
