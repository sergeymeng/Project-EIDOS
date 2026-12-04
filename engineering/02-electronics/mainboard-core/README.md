# EIDOS 系统主板 A0 · 计算核心与相机 A1

2026-12-04。主板根页包含一颗 AM62A74AUMHAAMBR、一颗 4 GiB LPDDR4、五相 PMIC、时钟、复位、ROM 启动配置、去耦和已接入的相机 A1。原理图为 18 页 A3。芯片球位和电气连通性已经过电脑静态核对。板级仿真、PCB、样机和启动测试尚待完成。

[打开 KiCad 工程](EIDOS-Mainboard.kicad_pro) · [原理图根页](EIDOS-Mainboard.kicad_sch) · [审阅 PDF](review/EIDOS-Mainboard.pdf) · [完整根页网表](review/mainboard.xml) · [ERC](review/erc.json) · [球位和关键网表核对](review/netlist-audit.md) · [两板独立复核](../A1_PIN_CHECK.md)

## 料号与设计依据

| 位置 | 料号与工作状态 | 用途与依据 |
|---|---|---|
| U1 | TI **AM62A74AUMHAAMBR**，项目已选 | AMB 484 球，18 × 18 mm，0.8 mm 球距。U 速率等级在 0.85 V 时 A53 最高 1.4 GHz、LPDDR4 接口最高 3200 MT/s。电压表和极限随具体后缀查 SPRSP77F。 |
| U2 | Micron **MT53E1G32D2FW-046 AUT:B**，本版设计选型 | 32 Gbit / 4 GiB，x32，两个 x16 通道、双秩，FW 200 球。选自 TI PROC135A BOM 的 U26，并与 Micron 双秩封装图和完整料号核对。原厂列为 Production，内存自身的 4266 MT/s 额定值高于 U1 上限。 |
| U3 | TI **TPS65931211RWERQ1**，本版设计选型 | TI AM62A 参考设计 U27 的完整出厂编程型号，NVM_ID 0x11、NVM_REV 0x05。首板从寄存器读回并记录。 |
| U4/U7/U8、U9 | TI **TPS22965DSGT** 负载开关、**TPS7A9001DSKR** 500 mA LDO，本版设计选型 | U4 开关主板 3.3 V。U7/U8 开关相机 3.3/1.8 V。U9 从 1.8 V 产生相机 1.2 V。三条相机支路分别使能。 |
| X1、Y1/Y2 | TI **LMK6CE02500DDLFT**，ECS **ECS-.327-9-34QCS-TR**，本版设计选型 | X1 为 1.8 V、25 MHz LVCMOS。PMIC 和 SoC 各用一颗 32.768 kHz、9 pF 晶体，外围电容分别取自 TI PMIC 指南和参考板 SoC 时钟电路。 |
| U5、U6、L1–L5 | TI **SN74LVC1G17DBVR**、**PCA9306DCUR**，TDK **TFM252012ALMAR47MTAA**，本版设计选型 | 分别用于 POR 施密特整形、PMIC 开漏总线电平转换，以及 2.2 MHz 下五个 Buck 的 470 nH 电感。 |
| J201 | Hirose **FH41-31S-0.5SH(05)**，A1 接口已定 | 31 个排线触点、6 个屏蔽触点和 2 个固定焊脚。排线订制及通断、接触电阻、实配方向待验。 |

TI 参考板使用同一 AMB 封装、不同订货后缀的 SoC。本板逐球采用本型号的 TI 数据表，内存和 PMIC 则与参考板 BOM 的完整料号相同。采购批次、贴装库存、封装工艺和实物性能待确认。原件版本、页码、下载地址和 SHA-256 已登记。[原厂资料索引](../../../research/03-compute/am62a-core/SOURCE_INDEX.md) · [Micron 器件目录](https://www.micron.com/products/memory/lpddr-components/lpddr4/part-catalog/part-detail/mt53e1g32d2fw-046-aut-b) · [TI AM62A 电源设计](https://www.ti.com/lit/ug/slvucm3a/slvucm3a.pdf)

## 电源树与输入边界

| 源 | 标称值 | 实际负载与关键连接 |
|---|---:|---|
| VSYS_3V3_PRE | 3.30 V ±2% | 上游稳压输入，TP1 对 TP2 测。按单节电池／USB-C1 → 充电和电源路径 → 3.3 V 稳压设计。电芯原始端和 USB 5 V 均须经上游变换。 |
| U4，PMIC GPIO4 控制 | 3.3 V | VIO_3V3 供 VDDSHV2/3/5、MCU/CANUART I/O、USB 模拟 3.3 V 及相机前级。U3.49 FB_B3 在开关后监测。 |
| BUCK5，L5 | 1.8 V | VIO_1V8 供 VDDSHV0/1/4/6。经独立磁珠供 U2.VDD1，同时供 U8 的 VIN 和 U9 输入。U3.37 作反馈。 |
| BUCK4，L4 | 1.1 V | VDDR_1V1 供 U1 的 VDDS_DDR、VDDS_DDR_C，以及 U2 的全部 VDD2、VDDQ。U3.50 作反馈。 |
| BUCK1+2+3，L1–L3 | 0.85 V | VDD_CORE、VDDR_CORE、VDD_CANUART 共源。CSI/USB 内核、DDR PLL 各经独立磁珠。三根 SW 在各自电感后汇合，U3.22 回授、U3.21 接地。 |
| LDO4 | 1.8 V | VDDA_1V8 供温感及 USB 1.8 V。CSI、MCU/PLL、OSC 各有滤波支路。U5 的电源及 POR 输入上拉与 U1.A7 共用 OSC 滤波轨。 |
| LDO1/2/3 | 关／关／0.85 V | SD 卡所在 bank 5 固定 3.3 V。VPP 接地，本版无 eFuse 烧录。LDO3 独立接本地电容。 |
| U7/U9/U8，经 J201 | 3.3／1.2／1.8 V | 初样连续电流目标分别为 250／350／30 mA。U7、U8 的 VBIAS 都接 VIO_3V3。U9 反馈 10 kΩ / 20 kΩ、0.1%，220 Ω 保持负载在最低输出电压时仍超过 5 mA。两端 22 µF 在实际偏压下各须保留至少 10 µF。 |

电压监测端 F12（VMON_1P8_SOC）、F9（VMON_3P3_SOC）接相应电源。H12 的可选 VSYS 模拟监测输入接地。九个 CAP_VDDS 端各接独立 1 µF，选型要求额定 ≥6.3 V、有效 0.8–1.5 µF。PMIC 的输入环路、各相输出和 SoC/DRAM 的就地去耦在图中分别列出。SLVSE83B §7.8 的本 NVM 模式要求每相本地有效输出电容至少 10 µF、含负载端的总有效电容每相 100–1000 µF。下单前按所选 MLCC 的偏压、容差和温度曲线求和，打样测负载阶跃、最小电压与环路响应。板级电流预算按 TI 指南在各输出最大预期负载以上留 15% 余量。[TI PMIC 数据手册](https://www.ti.com/lit/ds/symlink/tps6593-q1.pdf) · [TI 电源设计表 2-1、3-1、5-1](https://www.ti.com/lit/ug/slvucm3a/slvucm3a.pdf)

**上游需提供两个控制信号。** 输入有效前由电源控制器拉低 CORE_RUN，3.3 V 稳定后释放。板上 10 kΩ 上拉，悬空时来电即启动。预期断电时，上游先开漏拉低 SYS_FAIL_N，告知 U1.C15（GPIO1_23，1.8 V），留出停流、传感器放电及存储收尾的时间，再拉低 CORE_RUN，并维持 3.3 V 至 PMIC 完成有序关电。电池型号、充电上限、前级稳压／PG、掉电检测阈值和储能由整机电源部分确定。首板只能在受控台源条件下验证这一输入假设。

## 启停时序与时钟

| 事件 | PMIC NVM 标称时隙，自触发算起 | 实板核验 |
|---|---|---|
| 启动 | 0 ms 开 U4。10 ms 开 BUCK5、LDO4 及 3.3 V 监测。10.6 ms 开 BUCK4，10.9 ms 开三相 0.85 V，11.5 ms 开独立 LDO3。22.5 ms 释放 nRSTOUT。 | 同时测输入、TP3–TP7、U1.A7 一侧 POR 及 XI。A7 的 1.8 V 域有效、外部 25 MHz 稳定后，POR 仍须保持低至少 1.2 µs。X1 的 5 ms 起振上限带原厂约 200 µs 电源斜坡测试条件。 |
| 有序关机 | OFF 后 0.2 ms 拉低 nRSTOUT，0.4 ms 关 LDO3，0.6 ms 关 BUCK4，10.6 ms 关 BUCK5 与 LDO4，11.6 ms 关 BUCK1/2/3，12.2 ms 为 LDO1 时隙，23.2 ms 关 U4。 | 给上游保持时间另加相机、存储、容差和放电余量。测 SoC 低压前复位、各轨交叉及输入跌落。重新上电前每条 SoC 电源应降到 300 mV 以下。 |
| DRAM 初始化与关电 | VDD1 从 1.8 V 数字源滤波，先于 1.1 V 启动。VDD2 与 VDDQ 同源。RESET_N 在内存侧以 10 kΩ 下拉。 | 初始电源斜坡 ≤20 ms。各轨有效后 RESET_N 至少保持低 200 µs，释放后 CKE 至少再低 2 ms，首次 CKE 高前 CK 至少稳定 5 个周期。受控关电检查 VDD1 > VDD2、VDD2 > VDDQ − 200 mV，且从电源开始离开正常范围到各轨 300 mV 的时长 ≤2 s。 |

以上时间是器件配置和验收下限。SYS_FAIL_N 的提前量、3.3 V 保持时间、失去电池／USB 时的顺序和反灌须用最差负载波形闭合。部分 I/O 常供电、挂起到 RAM、现场熔丝编程和看门狗策略由后续电源状态设计决定。本版 GPIO6 高选 0.85 V，GPIO10 低选 LPDDR4 1.1 V，GPIO8 高用于调试期关闭看门狗，nSLEEP2 维持高。[TI 时序图 6-3、6-5](https://www.ti.com/lit/ug/slvucm3a/slvucm3a.pdf) · [TI 表 6-5、6-8](https://www.ti.com/lit/ds/symlink/am62a7.pdf) · [Micron 表 14–18](../../../research/03-compute/am62a-core/SOURCE_INDEX.md)

25 MHz 从 X1 经源端 22 Ω 到 A12，A11 依据 TI 外部 LVCMOS 接法接地。U3.25 开漏 nRSTOUT 经 U5 送 A7，U5 输出端 4.7 kΩ 下拉。SoC 唤醒晶体 Y2 两端各 18 pF，含 0 Ω 调试位。PMIC 的 Y1 两端各 6 pF，OSC32KCAP 接 100 nF。首板按两种振荡器各自的杂散与负阻复核起振和频偏。独立的暖复位、MCU 复位分别拉到其 1.8 V 和 3.3 V 域，UART0 测点按 1.8 V 逻辑使用。[TI 时钟与复位规范](https://www.ti.com/lit/ds/symlink/am62a7.pdf) · [X1 规格](https://www.ti.com/lit/ds/symlink/lmk6c.pdf)

## DDR 与 ROM 启动

- DQ0–15 分配给通道 A，DQ16–31 分配给通道 B。每个字节各有独立 DMI 和 DQS±。第四字节的 W1/Y1 对应 DQS3±。SPRSP77F 表 5-71 对这一对重复标为 DQS2，结果按同手册图 5-1、引脚属性、AMB IBIS 和 TI 实际 CAD 一致的定义处理。[逐字节球位表](review/netlist-audit.md)
- 六根 CA、CK±、两根 CKE 分叉至 A/B。CK+ 从 M1 到 J8/P8，CK− 从 L1 到 J9/P9。J6、N4 各选 A 的秩 0/1，M6、M5 分别以 RAS_n、CAS_n 的 LPDDR4 功能独立选择 B 的秩 0/1。U1.H6 经 240 Ω ±1% 接地，U2.A5/A8 各经 240 Ω ±1% 接 1.1 V，两通道 ODT_CA 各经 2.2 kΩ 接 1.1 V。布线阶段按参考指南匹配两条 CK/命令分支、按字节约束 DQ/DQS。首板从低速启动并按双秩 x32 输出 DDR 配置，测全部 4 GiB、训练裕量和持续负载，下限至目标速率分档记录。[TI DDR 指南](https://www.ti.com/lit/an/sprad66b/sprad66b.pdf)
- 16 根 GPMC0_AD[15:0] 各用一颗 10 kΩ 硬件采样。JP1/JP2 默认开路时为 0x0643，选择 25 MHz、MMC1 SD 文件系统主启动，备用 USB0 设备 DFU。两处均闭合后冷启动为 0x0453，主启动切为 USB0 DFU、固定 0.85 V、无 D+/D− 对调。实装 SD 卡槽、C1 USB 和启动镜像后分别验收。固定 3.3 V 的 MMC1 采用 SD 默认或高速模式，软件须禁用 UHS 1.8 V 切换。[TI ROM 启动表](https://www.ti.com/lit/ug/spruj66d/spruj66d.pdf)

## 相机 A1 与资源交接

J201 的 31 芯、六个屏蔽接点和两个固定焊脚已全部接入实际主板。五对 D-PHY 直达同一 U1 的 CSI0。第 25 脚为 CAM_AV_EN，实际链路为主板 U1.C16 → J201.25 → A 板 J1.25 → A 板 U2.7。主板 U1.W14 与所有 J201 地、屏蔽和固定焊脚共地。预算电流、排线和传感器端点以正式 A1 为准。[接口 A1 针表与时序](../imx283-sensor/INTERFACE.md) · [实际两板根页独立检查](../A1_PIN_CHECK.md)

- C17/E17 给相机 I²C1（mux 0）。A17/B15/E15/D16/C16 分配为 GPIO1_17/18/19/15/16（mux 7）。这七个信号所在 VDDSHV0 为 1.8 V。它们占用相应 SPI0/UART 等复用资源。主板不装相机 I²C 上拉，使用 A 板的 2.2 kΩ。PMIC I²C0 单独用 D17/E16 经 U6 转 3.3 V，PMIC MCU 总线另走 E12/D9。
- 主板 B17/C18/F14（GPIO1_24/25/22，mux 7）分别开相机 3.3 V 前级、1.2 V 数字、1.8 V I/O，每路 47 kΩ 默认关断。J201.26 取 U8 输出，27/28 取 U9 输出，30/31 取 U7 输出。1.2 V 软启动按有效 CNR/SS ≥80 nF 及 9 µA 上限估算初始斜率 ≤0.17 mV/µs。两数字电源斜率在 A 端验证 ≤1 mV/µs，1.2 V 支路 350 mA 时全回路压降预算 26 mV。U7/U8 实际 VBIAS 为 3.3 V，须测带实际排线和 A 板后的斜率。
- 固件先建立主板 I/O 与 CSI 域，保持 XCLR、CLK_EN、AV_EN 低并拉低 SCL/SDA，再开相机三路供电和 A 板模拟 LDO。按 A1 从最后一路使能或 PG 有效的较晚时刻等至少 50 ms，再按 XCLR、24 MHz 和 I²C 的顺序启动。关机先停流、复位、关时钟、压低总线、撤 AV_EN，等 A 板模拟输出放电后才撤 3.3 V 前级。A 先断电，后关主板。软件、实物排线和 CSI-2 满速收图待验。[A1 完整时序](../imx283-sensor/INTERFACE.md)
- C1 的 USB0 设备／受电／DFU、C2 的 USB1 主机／附件供电，以及 microSD、显示与 GNSS 的其余电路留给主板后续部分。两路 USB PHY 供电和各自 499 Ω ±1% 校准电阻已接。分表上带叉的可复用球位代表本版开路，新电路应在实际 U1 对应单元移除该球的开路标记并接线。[双板与整机接口决定](../V1_TWO_BOARD_PLAN.md)

## 复核方法

在本目录运行以下 PowerShell 命令。KiCad 自带的标准库加本地符号和封装表即可打开项目。本次 Python 核对使用 PyMuPDF 2.1 读取原厂球位图和引脚属性表、kiutils 1.4.8 读取本地封装，另需资料索引中的 am62a7.pdf、amb-ibis.zip、micron-z42m.pdf、sk-amb-revb.zip 与相邻 A 板审核资料。

~~~powershell
$cli = 'D:\KiCad\bin\kicad-cli.exe'
& $cli sch export netlist --format kicadxml -o review/mainboard.xml EIDOS-Mainboard.kicad_sch
& $cli sch erc --severity-all --format json --exit-code-violations -o review/erc.json EIDOS-Mainboard.kicad_sch
& $cli sch export pdf -o review/EIDOS-Mainboard.pdf EIDOS-Mainboard.kicad_sch
python -X utf8 verify_netlist.py --report review/netlist-audit.md
~~~

本次 KiCad 10.0.8 根页 ERC 为 0 错误、0 警告、0 排除。工程采用 KiCad 默认规则，四项默认忽略规则列在 JSON。网表核对另外验证 484/200 球位、64 个 DDR 网络、PMIC 相位与滤波、启动电阻和全部 A1 端点。自制焊盘取自原厂推荐图及 TI 参考 CAD，封装尺寸、方向、阻焊钢网、公差和装配良率在实际 PCB、板厂及实物样品阶段核验。

迁移检查把工程、18 张图、本地库和库表复制到另一含空格的目录，在副本中用 KiCad 10 原生重存每张图及符号库。由副本根页导出后，310 个器件及所有网络端点与交付件相同，ERC 和关键网表核对均通过。另核对了 20 组符号／封装搭配的实际焊盘编号。在临时 XML 中故意反接第四字节 DQS 后，核对脚本报出该字节的错误。
