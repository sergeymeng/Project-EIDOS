# Project EIDOS

EIDOS 是一台正在设计的开源便携街拍相机。它用可更换的手动镜头，传感器板、主板和机身都自己设计。希望以后有人能拿着这里的图纸订板，装好后带出门拍照。

第一版按一英寸 Sony IMX283EQJ-C 画传感器板，主控选了 TI AM62A74AUMHAAMBR。两块板之间的 31 芯排线已经逐针对过，实际取景和 RAW 拍摄还要等样机验证。镜头卡口也还在选。

## 试试取景界面

在 Windows 上装好带 Tk 的 Python、Pillow 和 NumPy，双击[启动 EIDOS 相机模拟器](启动EIDOS相机模拟器.cmd)。点一下街景可以放大对焦，按空格可以试快门。

## 项目文件

- [电路与原理图](engineering/02-electronics/README.md)
- [机身与镜头布局](engineering/03-mechanical/README.md)
- [工程目录与接口](engineering/README.md)
- [参考资料与来源](research/SOURCE_INDEX.md)

<details>
<summary>整机选型记录（2026-12-04）</summary>

| 状态 | 整机约定 |
|---|---|
| 已确定 | 从封装好的彩色 CMOS 器件开始，自主定义传感器前端、电源时钟、数据采集、成像处理、机身和验证方案，自行设计 PCB。支持更换手动镜头。供货可重复、外观精致和整机易装配是 V1 的产品目标。 |
| 长期开发目标 | 相机交付后仍能在同一机身上实验新的取景辅助、成像算法和操控附件。首版优先保留原始图像与拍摄参数的访问、可恢复的软件更新，以及有文档的板间接口。具体扩展功能逐项验证。 |
| V1 当前基线 | 暂定一英寸 Sony IMX283，卡口开放比较。CQJ-C 为候选订货料号；OneInchEye 图纸标有 EQJ，两者的引脚、封装和装配条件仍需逐项核实。 |
| 镜头兼容范围 | 首轮以可机械对焦、可手调光圈的具体镜头比较 C/CS、M43 及其他无反卡口；紧凑螺纹镜座按像场和可换镜性评估。[参考镜头与视角](research/01-sensors/IMX283/OPTICS.md)。是否加入触点及电子镜头控制仍待决定。10–12 mm 是首组街拍参考焦段，具体镜头待选。 |
| 首个拍摄闭环 | 先在电脑验证取景、放大对焦、单张 RAW/DNG、写盘和恢复取景。JPEG 直出同步研究；硬件端需另测上电、真实 RAW、对焦和响应。 |
| V1 主控已确定 | 自研系统主板采用 TI `AM62A74AUMHAAMBR`。PCB 讨论以 Sony IMX283EQJ-C 为工作器件。两者组合的取景、单张 RAW12 和功耗待实物验证。[主控与采集方案](engineering/02-electronics/README.md) |
| 传感器板接口 A1 | 已绘制 [IMX283EQJ-C 传感器板原理图](engineering/02-electronics/imx283-sensor/README.md)，已确定与主板相连的 [31 芯屏蔽排线及两端针表](engineering/02-electronics/imx283-sensor/INTERFACE.md)。两端 ERC 和网表核对通过。居中光轴与双板叠放供结构验证，机身和卡口继续比较。 |
| V1 卫星定位已确定 | 机身内置 GNSS，支持 GPS，用于给照片记录拍摄地点。模块与天线待选。[主板接口](engineering/02-electronics/README.md) |
| V1 背屏 | 可视区对角线定为 3.0 英寸，优先考虑高画质面板，主板为显示带宽留余量。模组、长宽比、固定方式和背面操控布局待选。[操控与显示](engineering/06-controls/README.md) |
| 待定 | 机身复刻成本目标、参考镜头与含镜头尺寸/重量、取景方式与响应、续航、系统软件、PCB 分板、电池及散热。早期 APS-C 与原生 16 位方案归入备选研究。 |

</details>
