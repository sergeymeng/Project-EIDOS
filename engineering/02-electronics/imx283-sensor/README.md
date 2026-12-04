# IMX283EQJ-C 传感器板原理图 A1

2026-12-04。打开 [A 板 KiCad 工程](sensor-a.kicad_pro) 可编辑传感器板，打开 [B 板接口工程](main-interface.kicad_pro) 可编辑系统主板的相机接口。两个工程共用本目录的 [EIDOS 符号库](EIDOS.kicad_sym) 和 [项目库表](sym-lib-table)，移动工程时保留整个目录。KiCad 10.0.8 已读取全部子图、导出网表和 PDF。

**接口设计决定**录在[双端针表及上下电契约](INTERFACE.md)。A 板使用本地 24 MHz 振荡器和 2.9 V 模拟稳压器，B 板提供可控电源和 1.8 V 控制接口。两只 Hirose FH41 通过屏蔽软排线连接，给居中光轴与三点调平留出相对运动。板框、卡口、叠层和线缆裁切长度仍是结构及布局输入。

## 图纸

| 图纸 | 可编辑文件 | 审阅内容 |
|---|---|---|
| A 板 1 / 5 | [传感器及板间接口](sensor-a.kicad_sch) | U1A 到 J1 的四对数据、一对时钟及 1.8 V 控制，直接从本页进入子图 |
| A 板 2 / 5 | [电源、时钟与控制](clock-power.kicad_sch) | TPS7A9001DSKR 反馈、软启动和 PG，本地时钟、上拉下拉和测试点 |
| A 板 3 / 5 | [模拟去耦与参考](analog.kicad_sch) | 八个模拟电源脚，VBGR、VRLT、VRLS、VLOADLM 各自的对地电容 |
| A 板 4 / 5 | [数字与 D-PHY 去耦](digital.kicad_sch) | 1.2 V 核心、PLL、发射器及 1.8 V I/O，每颗电容下方给出贴近的 U1 焊盘 |
| A 板 5 / 5 | [封装及留空焊盘](package.kicad_sch) | NC、开路测试脚、四角焊盘、控制探点和光心基准 |
| B 板 1 / 1 | [主板相机接口](main-interface.kicad_sch) | J201、AM62A74AUMHAAMBR 的实际 AMB 球位、1.8 V 电源域、CSI 校准和供电边界 |

[A 板五页 PDF](review/sensor-a.pdf) · [B 板接口 PDF](review/main-interface.pdf)。B 图中的 U201 是选定主控的相机接口节选，PS201 的编号为主板电源设计的逻辑端口。完整 484 球主板、电源变换器实现、PCB 封装和铜层由后续工作接续。

## 设计依据

- U1 按 Sony E17Y03 底视图和引脚表建库，118 个圆形焊盘中 76 个有功能名、42 个为 NC，外围另有四块 NC 角部焊盘。BIASRES 和 TEST1–6 开路，TEST7 接 1.8 V，SLASEL 接地。U1 的所有模拟、数字和接口地回到共同地平面。[EQ01 第 7–15、86 页，EQ02 第 3–8 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)
- Sony 第 15 页的去耦图落实为 C11–C40。数字 1.2 V 的发射区给 J7/J8 留共享短支路，L8 有独立 1 nF 与 1 µF。PLL 的 J4 有 100 nF 与 1 nF。C41/C42 为跨线送电的本地储能。PCB 放置时优先保证每个标号电容到指定焊盘及其回流的几何距离，按偏压、温度及容差核实有效容量。[EQ01 第 15 页，EQ02 第 3–8 页](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)
- 已核三份配套工作簿中的输入时钟、lane 速率和模式列。接口支持在同一 24 MHz 基线上联调，目标测试条件登记在针表。寄存器工作表的专项模式及表内其他列各自有独立时序。[EQ03–EQ05 位置和 SHA-256](../../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)
- 使用本机 **`kicad-highspeed`** 技能，以 `kiutils` 原理图对象建立符号、导线和网络，使用 KiCad 网络设置 API 配置 `CSI2_100R` 及其分配。两个 KiCad 网表均导出这五对网络的类。实际线宽、间距和过孔由 A/B 板及排线的叠层确定。[TI AM62Ax 高速布局表 A-8](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf)

## 电脑检查记录

| 检查 | A1 结果与证据 |
|---|---|
| KiCad ERC | 10.0.8，`sch erc --severity-all --exit-code-violations --format json`。A 板 5 页，B 端 1 页，两个报告均为 0 错误、0 警告、0 排除项。原始报告列有 KiCad 默认关闭的检查。[A 板 ERC](review/sensor-a-erc.json) · [B 端 ERC](review/main-interface-erc.json) |
| 两端针表 | 31/31 个芯号均以 A 座 → 线芯 → B 座定义，在两份独立导出的网表核对到器件端点。另核对每座六个屏蔽接点与两个固定焊脚。四对数据和一对时钟均恰有两个板内端点，极性、编号及网络类一致。[A 板 XML 网表](review/sensor-a.xml) · [B 板 XML 网表](review/main-interface.xml) |
| 原厂引脚与外围 | 从本地 E17Y03 第 8–9 页提取的 76 组焊盘号/名称与 KiCad 符号导出逐项一致。TI SPRSP77F 中的 10 个 D-PHY 信号、7 个控制信号及 1 个校准球位也与 B 端符号逐项一致。复核 118 个圆形及四角焊盘，七个开路测试脚、各轨、30 个原厂外围去耦/参考电容、电源设定、时钟、控制上拉和接收器 499 Ω 校准连接均通过。[核对脚本](verify.py) |
| 移目录与重新保存 | 将工程和符号库复制到另一个含空格的目录，使用 KiCad 原生保存六张原理图及项目库，再从该副本重新跑 ERC 与逐针核对，均通过。交付采用此次保存的 KiCad 10 原生格式。 |
| 图面 | 从两个工程分别导出矢量 PDF，逐页渲染审阅了位号、网名、P/N、焊盘编号、测试点、标题栏及页次。局部原理图仍可单独编辑。[五页 A 板图](review/sensor-a.pdf) · [一页 B 端图](review/main-interface.pdf) |

在本目录运行 `python verify.py --verbose` 会从当前原理图重新执行 ERC、生成临时网表，再逐行核对针表。装有其他版本或位置的 KiCad 时可指定 `--kicad-cli`。离线查看留存证据可用 `python verify.py --saved`。

## 首板待测

| 对象 | 测点、方法与记录 |
|---|---|
| 排线和装配 | 断电用两只插座的夹具测 31 × 31 导通与相邻绝缘，包括屏蔽对芯线。给出端头照片、1 号边、锁扣方向、线长和弯曲半径。装入居中叠放样机，检查两座错位、开盖空间和调平全过程。 |
| 三轨和复位 | 示波器在 TP1/2/3/5 同看 2.9/1.2/1.8 V 与 XCLR，分别记录冷启动、关机、主机复位和输入掉电。另捕获 PG、AV_EN、I²C 与 IO 轨，按接口时序验斜率、余量、放电、反灌和实际稳压时间。满载测两座间压降与温升。 |
| 时钟和控制 | 低电容探头在 TP4 看 24 MHz 占空比和幅值，确认禁用后回低。TP6/7 检查 XVS/XHS，TP9/10 检查 0x1A 应答、上升沿和 100/400 kHz 事务。 |
| 成像与链路 | 从测试图案开始，记录 4 × 1.440 Gbit/s 时接收端 SoT/ECC/CRC、帧序和丢帧计数。MODE0 连续收取全宽 RAW12，检查传输行与记录区、曝光变化、暗场条纹及拍后恢复。依据板厂测试券、排线 TDR/插损与接收计数确认链路余量。 |
| 光机与热 | 在 TP8 邻近处用外部接触探头记录传感器板局部温度，联合冷/热暗帧测条纹。按 E17Y03 光心基准验证卡口、四角合焦及感光面倾斜。 |

当前验证等级为**原理图与网表静态检查通过**。整机功耗、负载瞬态、布线阻抗、四路实拍及机身配合尚待样机证据。
