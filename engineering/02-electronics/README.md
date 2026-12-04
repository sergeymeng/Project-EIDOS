# 电气与 PCB

[器件工程输入](../../research/01-sensors/IMX283/EQJ-C/ENGINEERING_SOURCES.md)按电压、噪声、时序、读出负载及制造条件组织。传感器前端和整机电气由 EIDOS 独立设计，参考板仅用于交叉核查。

负责从电池和外部供电，到感光器、处理器、显示与存储之间的电气链路。

## 传感器板 A1 · 2026-12-04

Sony IMX283EQJ-C 的[可编辑 KiCad 工程、六页审阅图及检查记录](imx283-sensor/README.md)已交付。A 板就地生成 2.9 V 和 24 MHz，B 板提供受控前级、1.2 V 与 1.8 V。两端使用 Hirose FH41-31S-0.5SH(05) 和 31 芯屏蔽软排线。电气、固件、结构和制线均使用同一份[接口 A1 针表与上下电契约](imx283-sensor/INTERFACE.md)。两端 ERC 和逐针网表核对通过，实板采集、压降、时序和机械配合待测。

## V1 主控 · 2026-12-04

主控已选 TI `AM62A74AUMHAAMBR`，直接装在自研主板上。封装为 18 × 18 mm、0.8 mm 球距、484 球 FCBGA（AMB）。采购编号为立创 `C22452575`，打样前按完整料号复查可贴库存。[TI 器件页](https://www.ti.com/product/AM62A7/part-details/AM62A74AUMHAAMBR) · [嘉立创 SMT](https://www.jlc-smt.com/lcsc/detail/C22452575.html)

首轮方案用 Sony IMX283EQJ-C 的四路 CSI-2 接收 RAW12。分箱取景走硬件 ISP，其行宽上限为 4096 像素。全像素单拍拟通过 DMA 把 RAW 写入外部 LPDDR4，核对传输边界、行步长及 5472 × 3648 有效区后写 DNG。首板需验证放大对焦、文件像素值、恢复取景延迟及持续取景温升。[TI 数据手册](https://www.ti.com/lit/ds/symlink/am62a7.pdf) · [传感器手册与模式表](../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)

[V1 双板设计提案](V1_TWO_BOARD_PLAN.md)以 36 × 32 mm 传感器板、60 × 45 mm 系统主板开始布局，55 × 40 mm 为系统主板的缩板目标。板框和层数待真实摆件与整机剖面验证。首版主板采用下述 LPDDR4、核心供电和启动配置作为设计选型。启动介质与照片存储的实装、电源前级、显示模组和电池规格待定。

背屏优先考虑高画质，主板为显示带宽留余量。AM62A7 的显示输出为 24 位并行 RGB（DPI），像素时钟最高 165 MHz。引脚分配时评估完整 RGB888 加时钟和控制线，以 1080p60 作带宽核算工况，面板分辨率、刷新率另定。若面板只接收 MIPI DSI，需纳入 RGB 转 DSI 桥、供电及布局面积。[TI 显示子系统规格](https://www.ti.com/product/AM62A7)

V1 增加内置 GNSS。首选方案为主板贴接收模块，经 UART 接主控，预留可控电源；天线优先评估机顶非金属区域，避开握持遮挡和显示排线。定位开关、拍摄瞬间采用最近有效定位并检查数据时效均为软件建议。中科微 ATGM336H-5N-31（GPS＋北斗）作为尺寸和功耗参考，模块和天线料号待选。[原厂规格](https://www.icofchina.com/daohang/danpin/2525.html)

## 系统主板核心 A0 · 2026-12-04

[主板 KiCad 工程与交接](mainboard-core/README.md)包含一颗 AM62A74AUMHAAMBR、Micron MT53E1G32D2FW-046 AUT:B（4 GiB LPDDR4）、TI TPS65931211RWERQ1、时钟、复位、启动电阻及去耦。相机 A1 的 J201 已接入主板真实 SoC 和三路可控电源。根页 ERC 为零项。SoC、内存分别核对了 484、200 个球位，DDR 对照 TI 原始 CAD 检查了 64 个网络。实测仍包括 DDR 训练、整机掉电和两板 CSI-2 收图。[18 页审阅图](mainboard-core/review/EIDOS-Mainboard.pdf) · [关键网表核对](mainboard-core/review/netlist-audit.md) · [两板独立复核](A1_PIN_CHECK.md)

## 工作包

为后续开发评审的首板预留：传感器排线记录通道映射、供电、控制电平、时钟来源及方向；选可探测的位置观察复位、帧同步和各路供电。主板比较调试串口焊盘与可恢复启动的入口，按同时取景、留帧及写卡的负载核算 LPDDR4、写卡带宽和持续温升。操控扩展可先评估内部 I²C、GPIO 焊盘，电平、供电预算与可达性随布局确认。

| 工作包 | 要解决的问题 |
|---|---|
| 传感器前端 | 梳理电源树、去耦、参考时钟、复位、控制总线及连接器，给每个关键量预留测量方式。 |
| 高速采集 | 核对四通道 CSI-2 接收端、连接器映射、链路带宽，以及叠层与阻抗的板厂条件。 |
| 主控与存储 | 围绕已选主控核算 RAW 缓冲、内存带宽、写卡及热负荷，选择 LPDDR4、启动介质与照片存储。 |
| 整机电源与布局 | 估算待机、取景、写盘的功耗；与结构一起比较单板、分板、排线与散热路径。 |

## 首个交付

产出电源树和信号框图，给每条未确认的轨道、电压或引脚标出处。首板测试点由验证分区共同审阅。

[整机决定](../../README.md) · [相关分区与接口](../README.md) · [研究资料索引](../../research/SOURCE_INDEX.md)
