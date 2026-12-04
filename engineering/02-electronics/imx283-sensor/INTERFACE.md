# A–B 相机接口 A1

2026-12-04。A 板使用 Sony **IMX283EQJ-C**，B 板接 TI **AM62A74AUMHAAMBR** 的 CSIRX0。下表是两个工程、软排线订制和固件引脚分配共用的针表。A 的 24 MHz 时钟留在传感器旁。五对 D-PHY 线路从发送焊盘直达接收球，四条数据 lane 保持顺序与极性。[A 板原理图](sensor-a.kicad_sch) · [B 板接口原理图](main-interface.kicad_sch)

## 插座、排线与视向

J1 和 J201 均选 Hirose **FH41-31S-0.5SH(05)**，订货编号 **CL0580-2216-0-05**，0.50 mm 间距，侧插、下接点，长 19.5 mm、闭合高 2.5 mm。两个板座之间使用**两端反面露铜、直通的 31 芯 FH41 专用屏蔽软排线**。A1 定义其电气和端头，先按 50 mm 插入端到插入端作打样长度，量过实际走线和弯曲半径后定裁切长度。两端均需要 FH41 端部定位外形、接地片和屏蔽搭接。信号端厚 0.30 ±0.05 mm、镀金，接地片厚 0.50 ±0.05 mm、镀锡。端头尺寸采用系列目录第 4 页的 31 芯行。[Hirose 产品及二维图](https://www.hirose.com/en/product/p/CL0580-2216-0-05) · [Hirose FH41 系列目录，第 2–4、7–8 页](https://www.hirose.com/en/product/document?clcode=&documentid=D31607_en&documenttype=Catalog&lang=en&productname=&series=FH41)

两端分别从**该板连接器的元件侧俯视**，把插口转到面向观察者、焊尾位于远侧。A1 在此视向从左至右标 1 到 31。两块板丝印、焊盘和排线同一条纵边均标「1」。打开锁扣，将**信号金手指朝该板 PCB**，按两侧定位台阶插足，再锁合。平铺未扭转的排线，一端看见信号面时，另一端看见背面。1 接 1、2 接 2，直至 31 接 31。电缆验收以两只已标号插座组成的夹具导通矩阵为准。

板厂核对元件侧焊盘图时可用屏蔽脚的不对称位置识别两端。沿触点排列方向，1 号信号焊尾中心到 S1 的投影距离是 1.0 mm。31 个信号脚跨距为 15.0 mm，六个屏蔽脚跨距为 12.5 mm，另一端余下 1.5 mm。导通夹具将 31 芯分别引出，以便检查同名地线和并联电源芯的每一芯。[Hirose 尺寸图及推荐焊盘，第 3–4 页](https://www.hirose.com/en/product/document?clcode=&documentid=D31607_en&documenttype=Catalog&lang=en&productname=&series=FH41)

```text
                  分别从 J1 或 J201 的本板元件侧看
                         PCB 内侧 / 焊尾
            1  2  3  · · ·                  29 30 31
            ┌─────────────────────────────────────┐
            │             FH41 锁扣               │
            └─────────────────────────────────────┘
                        ↑ 插入方向
                  信号面贴近该板 PCB
```

结构沿用居中光轴和两板叠放的工作假设。两个 2.5 mm 高的座在板面投影上**错开**，选能从侧边插拔的位置。现有 4.4 mm 相向净空小于两座高度之和。开启的锁扣约高 4.7 mm，应在合拢叠板前插线或在对面预留操作开口。排线在机架处释放拉力，让 A 板三点调平独立工作。样机核对锁扣、弯曲、滤镜框、调平螺钉和屏蔽片余量。机身外形和 M4/3 卡口继续按结构候选管理。[结构实尺布局](../../03-mechanical/README.md)

## 两端逐针定义

“A 端点”和“B 端点”给出所在网络上的审计端点。U1 为传感器，U2 为模拟稳压器，Y1 为振荡器，U201 为 TI 的 AMB 封装，PS201 表示 B 板供电边界。数字 1–31 是排线芯号。S1–S6 是每个板座对连续屏蔽接地片的六个触点。MP1、MP2 是各板的两只固定焊脚。后八行按焊脚逐个核对本板接地，电缆屏蔽层为公共导体。

| A J1 | B J201 | 网络 | A 端点 | B 端点 | 方向与用途 |
|---|---|---|---|---|---|
| 1 | 1 | GND | U1.N4 | U201.W14 | 公共地，D0 回流 |
| 2 | 2 | CSI0_D0_P | U1.N6 | U201.W13 | A → B，DMO1P → RXP0 |
| 3 | 3 | CSI0_D0_N | U1.M6 | U201.W12 | A → B，DMO1N → RXN0 |
| 4 | 4 | GND | U1.N4 | U201.W14 | 公共地，D0 / D1 之间 |
| 5 | 5 | CSI0_D1_P | U1.N8 | U201.Y14 | A → B，DMO2P → RXP1 |
| 6 | 6 | CSI0_D1_N | U1.M8 | U201.Y13 | A → B，DMO2N → RXN1 |
| 7 | 7 | GND | U1.N4 | U201.W14 | 公共地，D1 / CLK 之间 |
| 8 | 8 | CSI0_CLK_P | U1.N7 | U201.AB13 | A → B，DCKP → RXCLKP |
| 9 | 9 | CSI0_CLK_N | U1.M7 | U201.AB14 | A → B，DCKN → RXCLKN |
| 10 | 10 | GND | U1.N4 | U201.W14 | 公共地，CLK / D2 之间 |
| 11 | 11 | CSI0_D2_P | U1.N5 | U201.AA12 | A → B，DMO3P → RXP2 |
| 12 | 12 | CSI0_D2_N | U1.M5 | U201.AA13 | A → B，DMO3N → RXN2 |
| 13 | 13 | GND | U1.N4 | U201.W14 | 公共地，D2 / D3 之间 |
| 14 | 14 | CSI0_D3_P | U1.N9 | U201.AB10 | A → B，DMO4P → RXP3 |
| 15 | 15 | CSI0_D3_N | U1.M9 | U201.AB11 | A → B，DMO4N → RXN3 |
| 16 | 16 | GND | U1.N4 | U201.W14 | 公共地，D3 回流 |
| 17 | 17 | CAM_XVS | U1.E10 | U201.E15 | A → B，1.8 V 帧同步输出，GPIO1_19 输入 |
| 18 | 18 | GND | U1.K2 | U201.W14 | 公共地，控制返回 |
| 19 | 19 | CAM_SCL | U1.J9 | U201.C17 | B → A，I2C1_SCL，开漏 |
| 20 | 20 | CAM_SDA | U1.G9 | U201.E17 | B ↔ A，I2C1_SDA，开漏 |
| 21 | 21 | GND | U1.K2 | U201.W14 | 公共地，控制返回 |
| 22 | 22 | CAM_XCLR | U1.K9 | U201.A17 | B → A，GPIO1_17，低有效复位，A 侧 10 kΩ 下拉 |
| 23 | 23 | CAM_CLK_EN | Y1.1 | U201.B15 | B → A，GPIO1_18，高使能 24 MHz，A 侧 4.7 kΩ 下拉 |
| 24 | 24 | CAM_AVDD_PG | U2.5 | U201.D16 | A → B，GPIO1_15，稳压器开漏 PG，A 侧 10 kΩ 上拉 |
| 25 | 25 | CAM_AV_EN | U2.7 | U201.C16 | B → A，GPIO1_16，模拟稳压器高使能，A 侧 10 kΩ 下拉 |
| 26 | 26 | CAM_1V8 | U1.L10 | PS201.3 | B → A，受控 I/O 轨，同时供 Y1、上拉及 TEST7 |
| 27 | 27 | CAM_1V2 | U1.D1 | PS201.2 | B → A，受控数字电源，与 28 并联 |
| 28 | 28 | CAM_1V2 | U1.L8 | PS201.2 | B → A，与 27 并联，含 D-PHY 发射电源 |
| 29 | 29 | GND | U1.L9 | U201.W14 | 公共地，电源返回 |
| 30 | 30 | CAM_3V3 | U2.9 | PS201.1 | B → A，模拟 LDO 输入，与 31 并联 |
| 31 | 31 | CAM_3V3 | U2.10 | PS201.1 | B → A，与 30 并联 |
| S1 | S1 | GND | U1.N4 | U201.W14 | 屏蔽接地 |
| S2 | S2 | GND | U1.N4 | U201.W14 | 屏蔽接地 |
| S3 | S3 | GND | U1.N4 | U201.W14 | 屏蔽接地 |
| S4 | S4 | GND | U1.N4 | U201.W14 | 屏蔽接地 |
| S5 | S5 | GND | U1.N4 | U201.W14 | 屏蔽接地 |
| S6 | S6 | GND | U1.N4 | U201.W14 | 屏蔽接地 |
| MP1 | MP1 | GND | U1.N4 | U201.W14 | 左侧固定焊脚，本板地 |
| MP2 | MP2 | GND | U1.N4 | U201.W14 | 右侧固定焊脚，本板地 |

## 接收端与电源预算

- **CSI-2。** Sony 发送端为 CSI-2 v1.1 / D-PHY v1.1，四路最高 1.440 Gbit/s/lane。TI 的 CSIRX0 为 CSI-2 v1.3 / D-PHY v1.2，支持四路，最高 2.5 Gbit/s/lane。五对直流耦合，经连续地参考到 TI 原生 PHY。LP/HS 切换依赖原生端接。V10 上的 R201 为 499 Ω ±1%，接本地 VSS，用于接收器校准。T12 接 B 板 1.71–1.89 V 模拟电源，T11 与 VDD_CORE 同源，按主控选定工作点供电。两者均由主板自己的时序管理。四路传输测试记录 LP→HS、SoT、ECC、CRC 和丢帧。[Sony EQ01 第 18、50–51 页及 EQ02 第 7–9 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [TI SPRSP77F 表 5-7、第 6.4、6.12.2.2、6.12.5.3 节](https://www.ti.com/lit/ds/symlink/am62a7.pdf)
- **互连目标。** 每对以 100 Ω 差分作设计目标，板及线缆打样要求 100 Ω ±10%。每对两线共用过孔结构和参考面，换层时就近安排回流。向板厂和线缆厂索取实际叠层、传播延迟、插损和测试券。两工程将五对完整的 `_P`、`_N` 网络分配至 `CSI2_100R`。板层、线宽、间距和偏斜预算在获得叠层和线缆模型后计算。检查对象包含两座、两端扇出及弯折后的排线。[Sony 支持包第 8–9 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [Hirose FH41 阻抗条件](https://www.hirose.com/en/product/series/FH41)
- **接收端布局依据。** TI 的 AM62Ax 指南表 A-8 标为初步数据，给出单端 50 Ω 典型、差分 85–115 Ω、总长最多 254 mm、每根 CSI 线最多两个过孔，支路和测试点均为零。该表的 lane 间偏斜上限 40 ps 对应 400 ps UI。A1 将 40 ps 作为整条数据/时钟路径的保守预算，实际工作点 1.440 Gbit/s 的 UI 为 694 ps。对内偏斜按模式转换 S 参数验收，避免用单一几何等长值代替。低功耗状态同时使用单端信号，走线需兼顾单端阻抗。图中 TP4 只测 24 MHz INCK。[TI SPRAAR7J 表 A-8 及脚注](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf)
- **1.8 V 控制。** 主板将整个 VDDSHV0 配为 1.8 V，G14/H13 同源。为 A 板 1.8 V 支路使用同一源经可控开关。主板源目标 1.80 V ±2%，相机工作时 A 板目标 1.75–1.84 V，负载实测两域之差 ≤50 mV。Sony 输入高/低阈值为 0.7/0.3 × VDDD2，正常输入范围 −0.1 V 至 VDDD2 + 0.1 V。TI 1.8 V LVCMOS 在额定 3 mA 负载下给出 VOH ≥ VDD − 0.45 V、VOL ≤0.45 V。接收稳态 VIH ≥0.85 × VDD。关闭 B 端内部拉电阻，避免和 PG/XVS 上拉分压。C17/E17 选 mode 0，GPIO1_15 至 GPIO1_19 选 mode 7。B 的同域其他外设和 SPI0、UART1 复用由主板分配时复核。[Sony EQ01 第 3、16–18 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [TI 引脚属性及第 6.8 节](https://www.ti.com/lit/ds/symlink/am62a7.pdf)
- **I²C 与帧同步。** SLASEL 接地，7 位地址为 `0x1A`，含方向位的写/读字节为 `0x34/0x35`。R7、R8 各以 2.2 kΩ 上拉到 A 板 1.8 V。先用 100 kHz，切至 400 kHz 前在 TP9/TP10 测上升时间 ≤300 ns。按 0.8473 RC 估算，2.2 kΩ 对应约 161 pF 上限。XVS、XHS 各以 10 kΩ 上拉。XVS 送 B 端，XHS 留在 TP7。使用输出时设 SYNCDRV=2。[Sony EQ01 第 15、18、23、77 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)
- **电源触点。** Sony 在 MODE0、21.98 帧/s、Tj=60 °C、0 dB，VADD/VDDD1/VDDD2 分别为 3.0/1.3/1.9 V 时列出最大电流 150/260/0.1 mA。Y1 另计最多 7 mA。B 支路首样连续供电能力至少按 3.3 V / 250 mA、1.2 V / 350 mA、1.8 V / 30 mA 设计，给模拟支路的 549 Ω 保持负载、稳压器静态电流、上拉及模式余量留空间。前两路各并两芯，均流假设下每芯分别为 125/175 mA。单个接点额定 0.5 A，所有触点同时带载按原厂 70% 即 0.35 A/触点。若 1.2 V 主板出口为 1.20 V ±2%，满支路 350 mA、源最低 1.176 V、A 侧目标至少 1.15 V，则连接器、排线及共享回流总压降预算为 26 mV，相当于 74 mΩ。量两板本地地之间的偏移，含接触和铜损验算。软排线厂需给出整条载流/压降数据。[Sony EQ01 第 16 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [ECS 振荡器](https://ecsxtal.com/store/pdf/ECS-2520S.pdf) · [Hirose 电流额定及条件，第 2 页](https://www.hirose.com/en/product/document?clcode=&documentid=D31607_en&documenttype=Catalog&lang=en&productname=&series=FH41)
- **模拟稳压。** J1 的 3.3 V 入口设计范围 3.15–3.45 V。TPS7A9001DSKR 的 0.8 V 基准配 13.7 kΩ / 5.23 kΩ，标称 2.896 V。R12 为 549 Ω ±1%，即使 VADD 在下限 2.80 V 也提供 ≥5.05 mA，覆盖器件输出精度的 5 mA 起始负载。正常时约耗 15 mW。C1、C2 各为 22 µF，选型要求偏压下各至少 10 µF。C3 为 100 nF，SS_CTRL 接地。按 9 µA 上限、有效电容 ≥80 nF 和反馈倍率估算，模拟轨初始斜率约 ≤0.41 mV/µs。硅片启动全过程在 TP1 实测。分别在 TP1/TP2/TP3 验收 Sony 的 2.80–3.00 V、1.10–1.30 V、1.70–1.90 V。[TI TPS7A90，第 4–7 节](https://www.ti.com/lit/ds/symlink/tps7a90.pdf) · [Sony EQ01 第 3、15–16、75 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)

## 上下电契约

1. **B 板先就绪。** 完成 AM62Ax 对应电压工作点的 PMIC 时序并释放 POR。1.8 V VDDSHV0、CSI 接收模拟域及核心域先有效。保持 CAM_XCLR、CAM_CLK_EN 和 CAM_AV_EN 为低，SCL/SDA 先用 GPIO 开漏方式拉低，XVS、PG 配输入。专用 I²C 总线在 A 断电时关闭所有 B 端上拉。B 板整个上电保持时间和异常掉电分支由主板电源设计落实。[TI 电源时序及表 6-5](https://www.ti.com/lit/ds/symlink/am62a7.pdf)
2. **建立 A 板电源。** 送 3.3 V 前级、1.2 V 和 1.8 V。B 端两个数字支路斜率设计目标 ≤1 mV/µs，兼顾 A 板储能容的充电电流。前级稳定后拉高 CAM_AV_EN。Sony 允许三轨任意顺序，但每轨从 0 到标称的上升斜率最大 25 mV/µs。检查三个 TP 的峰值、斜率和最差稳定时间。PG 约在模拟轨达到标称九成时翻转，单独使用会提前放行。首样采用外部稳压确认加保守 50 ms 等待，从最后一路启用或有效 PG 上升的较晚者起计，异常 PG 使相机保持复位。[Sony EQ01 第 75 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [TI TPS7A90 PG 与 NR/SS](https://www.ti.com/lit/ds/symlink/tps7a90.pdf)
3. **释放复位并起振。** A 三轨稳定后释放 SCL/SDA 为高，确认均已空闲。按 Sony 图，在三轨最后越过 80% 且 SCL/SDA 均高后，留足 ≥100 ns 再拉高 XCLR。XCLR 低脉宽也须 ≥100 ns。随后使能 Y1，等至少 10 ms 额定起振上限并确认 TP4 时钟有效后开始 I²C，满足图中 XCLR 到通信 ≥20 µs 的窗口。Y1 以 1.8 V 供电，24 MHz、额定 45–55% 占空比，R4 在源端串 33 Ω，禁用后由 R6 拉低 INCK。TP4 上验收 40–60%、高低脉宽各 ≥5 ns，INCK 全程不超过 VDDD2。[Sony EQ01 第 16–18、75 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [ECS 时钟手册，第 1 页](https://ecsxtal.com/store/pdf/ECS-2520S.pdf)
4. **解除待机与取数。** 按 EQ01 第 77 页及所用寄存器表顺序初始化，保留 ≥1 ms 和 ≥19 ms 两段等待，再启用同步输出、设置模式和曝光。三表的 `StandbyCancelSequence!E39:E40` 均为 24 MHz、1,440 Mbit/s。全幅验证采用 EQ04 的 `ModeRegisters` E 列 MODE0、5472 × 3648 推荐记录区、RAW12、20 帧/s。F 列为另一种 RAW10 模式。首板先收测试图案，再验实际 RAW 与取景恢复。[Sony EQ01、EQ03–EQ05 原件索引](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)
5. **关机或恢复。** 停流、结束总线事务，拉低 XCLR 和 CAM_CLK_EN，等 TP4 回低。SCL/SDA 与 VDDD2 关闭同时拉低，或在总线已停用后提前保持低。关 CAM_AV_EN，保持 3.3 V 前级直至模拟输出已放电，再断前级。避免输入跌落时输出对 U2 反向供电。传感器断电后再关主控 I/O 和接收域。异常掉电必须在首板用示波器确认各控制脚和供电的跟踪、放电和反灌。两板限断电插拔。[Sony EQ01 第 76 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [TI TPS7A90 关断放电](https://www.ti.com/lit/ds/symlink/tps7a90.pdf)
