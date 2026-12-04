# 传感器、物理原理与测量的原始来源

核查时间 2026-12-04。阅读优先级为精确料号原厂、同系列原厂、标准/作者原稿，最后才用第三方数据交叉排查。厂商资料按个人研究引用，未获开放许可的原文对外分享时使用原始链接。网页快照时间按本次采集日期，内部链接可能需联网。

## 用户提供的器件资料 · 2026-12-04

据用户说明，这五份文件由索尼人员直接提供。已按原文件名归档，逐份核对桌面原件与项目副本的 SHA-256。获取范围为本地项目研究，公开发布许可另行记录。[本地原件目录](sources/Sony-IMX283) · [Sony 渠道](SUPPLY.md)

| 编号与原文件名 | 核对位置、适用范围及待补证据 | SHA-256 |
|---|---|---|
| EQ01 · [IMX283EQJ-C_Data_Sheet(E17Y03)_171110(2).pdf](<sources/Sony-IMX283/IMX283EQJ-C_Data_Sheet(E17Y03)_171110(2).pdf>) | Sony，86 页。第 1 页印有完整料号和文号 E17Y03。文件名日期为 2017-11-10。第 3、7–18 页为电气、引脚、光心和外围电路，第 23–77 页为寄存器、读出、快门与电源时序，第 82–86 页为 CRA、标记、处置和封装。适用批次、勘误及后续版本待确认。 | `fd2ba74caae64129dd817984b84a479ce90800b4a5f0aa737f51c3612ad30f0f` |
| EQ02 · [IMX283_Support_Package_E_(1.0).pdf](<sources/Sony-IMX283/IMX283_Support_Package_E_(1.0).pdf>) | Sony，26 页。第 1 页说明两型差异，第 3–9 页有供电、布局和高速走线指导，第 18–21 页有测试图案，第 22–24 页给出像场与两型 CRA。第 26 页登记 Rev.1.0，2017-10-24。 | `6f5b36c1a31ac123e2405d1a7567d4c7226bac4bdacf081978bc67fb4da64741` |
| EQ03 · [IMX283_SettingRegisters_3840x2160_60fps230529.xlsx](sources/Sony-IMX283/IMX283_SettingRegisters_3840x2160_60fps230529.xlsx) | `ModeRegisters!F7:F16`，4K 专项配置。F13 标 60，按 F11、F12 及 EQ01 第 63 页时序公式在 SVR=0 时计算约 60.16 fps。 | `23483db71b9d716ebf16d975b3386776c9cdef238dc69875d5a4ff306e874a9a` |
| EQ04 · [IMX283_SettingRegisters_5472x3648_25fps_230529.xlsx](sources/Sony-IMX283/IMX283_SettingRegisters_5472x3648_25fps_230529.xlsx) | `ModeRegisters!F7:F16`，全像素 MODE1、RAW10、25 fps。E 列为 MODE0、RAW12、20 fps。可与 EQ01 第 44、53 页对读。 | `9a6588c6d4f4c81fedb6a499b4b5bc7fc4b8f12d6aac78a2d96b074643cbca5a` |
| EQ05 · [IMX283_SettingRegisters_231011.xlsx](sources/Sony-IMX283/IMX283_SettingRegisters_231011.xlsx) | `ModeRegisters` 的 E、F、G、S 列给出不同示例，例如 G、S 分别为 4K 的 30 和约 59.94 fps。文件名日期标记本地版本，各示例的配置分别核对。 | `6c31cc21478f85c6b0454c31b1f8f434713caeb0dd861b7a5b0b9ceb26ae9d6f` |

三表的 `StandbyCancelSequence!B1:C3`、`ModeRegisters!B1:C3` 均将 CQJ 对应到 E17X10、EQJ 对应到 E17Y03。第三张工作表 `ReadoutPixelImage` 提供像素读出图示。此次提供的独立数据手册只有 E17Y03。配置与手册的对照属于文档核验，帧率复算属于理论证据。[器件档案](SENSOR_DOSSIER.md)

## 优先查阅的既有原件

- **Sony IMX283CQJ Product Information**，Ver.1.0（2018），PDF 第 1 页额定电源、增益、输入时钟与 ADC，第 2 页 Device Structure、Image Sensor Characteristics、Basic Drive Mode。此公开简介适用 CQJ，两型比较见 EQ02。[本地](../sources/sony-IMX283CQJ.pdf) · [Sony](https://www.sony-semicon.com/files/62/pdf/p-13_IMX283CQJ_Flyer.pdf)
- **Sony Semiconductor Quality and Reliability Handbook**，第三版，PDF 第 183–186、188 页，印刷 7-3 至 7-6、7-8。封装密封、装配应力、盖玻璃污染和近红外进入光学黑区。通用说明涉及多种封装。[本地](../sources/Sony-device-handling.pdf) · [Sony](https://www.sony-semicon.com/files/62/Handbook_e_202004.pdf)
- **EMVA 1288 Release 4.0 Linear**，2021-06-16，模型/噪声 PDF 第 7–12 页；光子转移 21–25 页、温度/暗流 27–28 页、非均匀性 29–33 页、光谱 37–38 页。CC BY-ND 4.0。[本地](../../../08-simulation/EMVA1288-Linear-4.0.pdf) · [EMVA](https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf)

## 本轮新增与补核

- **P15**　Sony 原厂工业相机传感器简介，第 1 页明确列出 IMX226CLJ 的工业用途。仅用于检验型号首字母是否足以判断用途，不用其芯片参数代替 IMX283。[本地](sensor-sources/Sony-IMX226CLJ-industrial.pdf) · [Sony](https://www.sony-semicon.com/files/62/pdf/p-12_IMX226CLJ_CQJ_Flyer.pdf) · SHA-256 `031a82fe309a4a59d1aab95996b88bff3d3a80e6b8f7a0bf4814ad9a75aedf95`

- **P01**　Macnica ATD Europe，Sony IMX283CQJ-C 裸器件页，Specifications / Downloads。其 Flyer 与 Sony 直链逐字节相同，SHA-256 5722472c00624974aa2abf1197b370b37f19aeef786581aa6b8c82038c7e7854，仅计一个源。 [发布者](https://www.macnica.com/eu/atd-europe/en/products/semiconductors/sony/sony-image-sensors/sony-imx283cqj-c/) · [离线](sensor-sources/Macnica-IMX283CQJ-C.html) · SHA-256 `f9f938525739a691a1adafdfff32ebe9d6c44348e67859d7e244f0f5f00ef9e4`
- **P02**　Sony Semiconductor Solutions，Column-Parallel A/D Conversion Circuit，共通技术，按列转换及读出概念。未指认 EQJ-C 的电路实现。 [发布者](https://www.sony-semicon.com/en/technology/is/columnad.html) · [离线](sensor-sources/Sony-column-ADC.html) · SHA-256 `1ac82f6a15215228b305fa745f8ca69f14f78af8c98079d55c32eb9e7576649b`
- **P03**　Sony Semiconductor Solutions，Back-illuminated Structure，共通技术，入射路径与金属布线。不能由该页证明 EQJ-C 的剖面工艺。 [发布者](https://www.sony-semicon.com/en/technology/is/back-illuminated.html) · [离线](sensor-sources/Sony-BSI.html) · SHA-256 `d0e8cffe7eeb047a4970aa895db44e07df204099fefb48086367d49fa17e2764`
- **P04**　EMVA 1288 Release 4.0 General，2021-06-16，第 7–14 页黑箱模型、暗电流和空间非均匀性；第 4 页目录。CC BY-ND 4.0，保留原版。 [发布者](https://www.emva.org/wp-content/uploads/EMVA1288General_4.0Release.pdf) · [离线](sensor-sources/EMVA1288-General-4.0.pdf) · SHA-256 `aa71d6ae87494da6c53b012dff1fffe2b363e08588575466667355487201bd64`
- **P05**　Fossum & Hondongwa，A Review of the Pinned Photodiode for CCD and CMOS Image Sensors，IEEE JEDS 2014，DOI 10.1109/JEDS.2014.2306412；大学作者库提供原论文入口，通用器件原理。 [发布者](https://digitalcommons.dartmouth.edu/facoa/2423/) · 仅链接
- **P06**　Konnik & Welsh，arXiv:1412.4031v1，2014-12-11，§2.1–2.3 等，区分光子、电荷、电压与量化噪声，含仿真模型。用作者原稿；发布权以该版本记录为准。 [发布者](https://arxiv.org/pdf/1412.4031) · [离线](sensor-sources/Konnik-Welsh-CMOS-noise.pdf) · SHA-256 `59edd141b017db0ae7e49255c55b04d8884d2cdfe3eb75653e03bf195d199d2c`
- **P07**　Scientific Imaging，FSM-IMX283C/TXA_Devkits，Technical Data 星号与 QE 章节。网页明确所列为参考估计；只作相似器件的先验，不作 EQJ-C 的实测或规格。 [发布者](https://scientificimaging.com/shop/embedded-cmos-cameras/fsm-imx283/) · [离线](sensor-sources/ScientificImaging-IMX283-QE.html) · SHA-256 `bf72ff3055802d94185c958433e0329a6f009558d2bddf4c3b0adf81c40b8927`
- **P08**　ToupTek，E3ISPM20000KPD 显微相机，Sensor/Resolution/Sensitivity 表；成品 ISP 输出，传感器无精确后缀。 [发布者](https://www.touptekphotonics.com/Microscopy/E3ISPM/E3ISPM20000KPD) · [离线](sensor-sources/ToupTek-IMX283-measurement-context.html) · SHA-256 `36a05bf4c62e3849e281ad4f26f0ffbe44f5006e857beaa206be623e39162738`
- **P09**　ISO 15739:2023，官方范围，电子静态相机噪声测试。付费标准仅提供入口。 [发布者](https://www.iso.org/standard/82233.html) · 仅链接
- **P10**　Sony 日本，製品のご購入先，Image Sensor 渠道；需要按料号核个人获取资格与可公开范围。 [发布者](https://www.sony-semicon.com/ja/where-to-buy/is.html) · [离线](sensor-sources/Sony-buy-JP.html) · SHA-256 `94f8f13212093364adb234cd39bcd461200c6e1e661fd3e37376a72e462ee5a3`
- **P11**　Macnica 器件页同步发布的 SONY Rolling Shutter technology guide，PDF 第 2 页读出方式、第 3–4 页应用。共通技术说明，无 EQJ 硅版本时序。 [发布者](https://www.macnica.com/content/dam/macnicaglobal2/eu/atd-europe/en/products/semiconductors/sony/pdfs/technology-guide-sony-rolling-shutter.pdf.coredownload.pdf) · [离线](sensor-sources/Macnica-Rolling-Shutter-Guide.pdf) · SHA-256 `d3adf02211843d1934fb19d7e8d14d24754297da8626355c837d30903d0a06f1`
- **P12**　Linux V4L2，12-bit packed Bayer formats，Description、Byte Order。只定义具体主机内存格式；与传感器线端 CSI-2 规范分别核。 [发布者](https://docs.kernel.org/userspace-api/media/v4l/pixfmt-srggb12p.html) · 仅链接
- **P13**　MIPI Alliance，D-PHY，物理层与规范获取路径，仅公开产品说明；据此不能确定 EQJ-C 支持的版本及抖动界限。 [发布者](https://www.mipi.org/specifications/d-phy) · [离线](sensor-sources/MIPI-DPHY-overview.html) · SHA-256 `b43eeae40c411e087f1aef962805245fcab38d3af374fa6444a4c72a1dafe2ef`
- **P14**　MIPI Alliance，Camera Serial Interface 2，协议层与规范获取路径；公开简介及标准访问，实际发送端数据类型/时序另核。 [发布者](https://www.mipi.org/specifications/csi-2) · [离线](sensor-sources/MIPI-CSI2-overview.html) · SHA-256 `b05717266eee9c623f22976837b370f0e179ce7b1ad51eb23043ed118258f1b0`

[目标料号证据与待授权资料](SENSOR_DOSSIER.md) · [按参数自测的方法](CHARACTERIZATION.md) · [器件采购](SUPPLY.md)
