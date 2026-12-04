# Project EIDOS 资料来源索引

2026-12-04 增补用户从索尼人员处取得的 IMX283 文件 EQ01–EQ05。按精确料号、页码和工作表定位设计输入。[五份原件与版本索引](01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md) · [从 CMOS 出发的工程资料](01-sensors/IMX283/EQJ-C/ENGINEERING_SOURCES.md)

2026-12-04 增补见 [IMX283 专题来源](01-sensors/IMX283/SOURCE_INDEX.md)，包括 Sony 模式表、固定版本驱动、制造资料、现场问题及参考镜头。[此前四种 CMOS 分开保存](archive/2026-12-04-pre-IMX283/README.md)。以下首批资料于同日在英国采集，含 56 份独立归档的资料，包括 27 份 PDF 与 3 份实拍输入，另有 12 个固定提交的主仓库。仓库内部文档与子模块未重复计数。

每个条目记录适用范围、原始发布者、文内位置及保存状态。PDF 页码按文件页序从 1 开始。没有声明开放许可的公开文档在本库用作研究参考，公开重发须检查原条款。网页快照保存 HTML 正文，外链图片、交互价格与脚本可能需要访问原站。文档时间不明时，以本次采集日期定位快照。

正文按领域检索，[工程报告](RESEARCH_REPORT.md)、[尚缺资料](KNOWLEDGE_GAPS.md)、[风险登记](RISK_REGISTER.md) 使用同一来源编号。

## 01　传感器

- **EQ01　IMX283EQJ-C 数据手册**。E17Y03，86 页。第 8–18、44、73、75–77、82–86 页分别涉及引脚与电气、模式、切换、上电和封装光学。[本地原件](<01-sensors/IMX283/EQJ-C/sources/Sony-IMX283/IMX283EQJ-C_Data_Sheet(E17Y03)_171110(2).pdf>)
- **EQ02　CQJ 与 EQJ 共用支持包**。Rev.1.0，2017-10-24。第 1、22–24 页说明光学差异，第 26 页载修订记录。[本地原件](<01-sensors/IMX283/EQJ-C/sources/Sony-IMX283/IMX283_Support_Package_E_(1.0).pdf>)
- **EQ03　3840 × 2160 寄存器示例**。文件名标记 230529，模式和帧时序见 `ModeRegisters!F7:F16`。[本地原件](<01-sensors/IMX283/EQJ-C/sources/Sony-IMX283/IMX283_SettingRegisters_3840x2160_60fps230529.xlsx>)
- **EQ04　5472 × 3648 寄存器示例**。文件名标记 230529，见 `ModeRegisters` 的 E、F 列。[本地原件](<01-sensors/IMX283/EQJ-C/sources/Sony-IMX283/IMX283_SettingRegisters_5472x3648_25fps_230529.xlsx>)
- **EQ05　多模式寄存器工作簿**。文件名标记 231011，见 `StandbyCancelSequence`、`ModeRegisters`、`ReadoutPixelImage`。[本地原件](<01-sensors/IMX283/EQJ-C/sources/Sony-IMX283/IMX283_SettingRegisters_231011.xlsx>)

- **S01　彩色静态与窗口模式、应用范围**。Ver.1.0，2018，PDF 1 描述、2 Device Structure / Basic Drive Mode。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<01-sensors/IMX571BQR.pdf>) · [来源](https://www.sony-semicon.com/files/62/pdf/p-13_IMX571BQR_Flyer.pdf)
- **S02　独立后缀与适用市场**。Ver.1.0，2019，PDF 1 应用、2 像素阵列与模式。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<01-sensors/IMX571BQR-J.pdf>) · [来源](https://www.sony-semicon.com/files/62/pdf/p-12_IMX571BQR-J_Flyer.pdf)
- **S03　成品侧的曝光、ADC、供电和制冷条件**。Rev.1.3，2021-07，PDF 3 型号，5 规格，9–10 功耗与制冷。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<01-sensors/ZWO-ASI2600.pdf>) · [来源](https://i.zwoastro.com/zwo-website/manuals/ZWO_ASI2600_Manual_EN.pdf)
- **S04　APS-like 替代 CMOS 寄存器、电气、模式与装配**。DS000603 v6-00，2023-09-22。PDF 6 订货，7–13 引脚，17 Fig.7，21–29 启动，65–76 寄存器，79–83 封装与装配；PDF 页比印刷页大一。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<01-sensors/CMV12000.pdf>) · [来源](https://look.ams-osram.com/m/206ab59c8585c685/original/CMV12000-12Mp-High-Speed-Machine-Vision-Global-Shutter-CMOS-Image-Sensor.pdf)
- **S05　IMX477 小尺寸手动镜头后端验证路线**。2023-01，PDF 2–4，型号、安装和成像规格。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<01-sensors/RPi-HQ-camera.pdf>) · [来源](https://pip-assets.raspberrypi.com/categories/659-raspberry-pi-high-quality-camera/documents/RP-008202-DS-1-hq-camera-product-brief.pdf)
- **S06　固定提交的 Linux 传感器驱动**。raspberrypi/linux @75fdb7c4ce1c70a8febfb4ecded4067b2786bebc，drivers/media/i2c/imx477.c，L194 通用表、862 模式、1556 启流、1734 电源。SPDX GPL-2.0，见文件首行。[本地原件](<01-sensors/imx477.c>) · [来源](https://raw.githubusercontent.com/raspberrypi/linux/75fdb7c4ce1c70a8febfb4ecded4067b2786bebc/drivers/media/i2c/imx477.c)
- **S07　第二条 Sony APS-C 元件线索**。Macnica，IMX271AQR 产品页 Description / Download PDF。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<01-sensors/IMX271AQR-Macnica.html>) · [来源](https://www.macnica.com/americas/mai/en/products/semiconductors/sony/sony-image-sensors/sony-imx271aqr/)
- **S08　Sony 署名公开简介，Macnica 分发**。Sony Ver.1.0，2018，Macnica 分发，PDF 1–2，Basic Drive Mode 区分 SLVS 与 SLVS-EC。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<01-sensors/IMX271AQR.pdf>) · [来源](https://www.macnica.com/content/dam/macnicaglobal2/americas/mai/en/products/semiconductors/sony/pdfs/imx271aqr-flyer.pdf.coredownload.pdf)
- **S09　IMX571BLR-J 单色传感器**。Sony Ver.1.0，2020，第 1 页注明单色用途。版权归 Sony，未确认开放再分发许可。[本地原件](<01-sensors/IMX571BLR-J.pdf>) · [来源](https://www.sony-semicon.com/files/62/flyer_industry/IMX571BLR-J_Flyer.pdf)

## 02　接口及接收 IP

- **I01　接收格式矩阵、速度、接口和许可**。DS50003779D，2026-03，IP v4.4；PDF 1 表1/2，5–6 XCVR，10 表3-2，11 表3-3，14 修订史。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<02-interfaces/PolarFire-SLVS-EC.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/UserGuides/polarfire_fpga_slvs_ec_user_guide.pdf)
- **I02　历史 IP 支持范围**。UG0877 历史版，PDF 7 §2，单/双 lane RAW8，仅用于代际对比。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<02-interfaces/UG0877-v1.pdf>) · [来源](https://ww1.microchip.com/downloads/aemdocuments/documents/fpga/ProductDocuments/UserGuides/microsemi_polarfire_fpga_slvs_ec_user_guide_ug0877_v1.pdf)
- **I03　评估板到 HDMI 数据链与演示配置**。DS50003694D，PDF 3 设备，5–12 数据通路，14–19 上板步骤，21 修订记录。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<02-interfaces/PolarFire-SLVS-demo.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ApplicationNotes/ApplicationNotes/PolarFire_SLVS_EC_Video_Demo_AN5188.pdf)
- **I04　公开协议介绍和 PHY 分层**。MIPI Technology Brief，PDF 2 协议层与 PHY。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<02-interfaces/MIPI-CSI2-brief.pdf>) · [来源](https://www.mipi.org/sites/default/files/MIPI_CSI-2_Specification_Brief.pdf) · [实际目标](https://2384176.fs1.hubspotusercontent-na1.net/hubfs/2384176/MIPI_CSI-2_Specification_Brief.pdf)
- **I05　公开版本与功能表**。MIPI 2026-03 版本对照表，PDF 1，PHY 引用与版本列。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<02-interfaces/MIPI-versions.pdf>) · [来源](https://www.mipi.org/hubfs/Specification-Feature-Tables/MIPI-CSI-2-Version-History-Table-March-2026.pdf)

### A04　mpf100-qcxp-kit-slvs-cxp

两种传感器的实例化参数可直接从 Tcl 复核，主板为 MPF100-QCXP。 Microchip 公开参考设计；逐文件原始声明及 Libero/IP 附加条款，未建立全仓再分发授权。

提交 2026-10-11，`d80099ad81e2738f1107f894bf9f4d27396c1b85`。[本地仓库](<02-interfaces/mpf100-qcxp-kit-slvs-cxp>) · [上游](https://github.com/microchip-fpga-solutions/mpf100-qcxp-kit-slvs-cxp)

- [IMX530/hw/src/components/SLVS_EC_RX_C1.tcl](<02-interfaces/mpf100-qcxp-kit-slvs-cxp/IMX530/hw/src/components/SLVS_EC_RX_C1.tcl>)，L5
- [IMX901/hw/src/components/SLVS_EC_RX_C0.tcl](<02-interfaces/mpf100-qcxp-kit-slvs-cxp/IMX901/hw/src/components/SLVS_EC_RX_C0.tcl>)，L5
- [IMX530/hw/src/constraints/io_constraints.pdc](<02-interfaces/mpf100-qcxp-kit-slvs-cxp/IMX530/hw/src/constraints/io_constraints.pdc>)
- [IMX530/fw/miv-rv32i-cxp-device/src/application/main.c](<02-interfaces/mpf100-qcxp-kit-slvs-cxp/IMX530/fw/miv-rv32i-cxp-device/src/application/main.c>)

## 03　FPGA、SoM 与处理器

2026-12-04 主板核心 A0 的 TI AMB 484 球资料、原始 SK CAD、DDR 布线指南、PMIC NVM 以及 Micron FW 双秩内存原件，见[AM62A 原厂资料与本地指纹](03-compute/am62a-core/SOURCE_INDEX.md)。

- **F01　收发器、lane 分组、参考时钟**。DS00004164L，收发器手册，配置及参考时钟章节，按适用器件索引。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<03-compute/PolarFire-transceivers.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/UserGuides/PolarFire_FPGA_and_PolarFire_SoC_FPGA_Transceiver_User_Guide_VB.pdf)
- **F02　FPGA 封装、FMC 类型、DDR 与参考时钟**。UG0872 Rev 2.0，PDF 15 §4.8.2 与 22 §4.13.5；印刷页 13 与 20。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<03-compute/MPF300-video-kit.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/UserGuides/microsemi_polarfire_mpf300t_fpga_video_kit_user_guide_v1.pdf)
- **F03　主板原理图，核对 FMC 到 FPGA 网络**。MPF300 rev.2，ZIP 中 POLARFIRE_VIDEO_KIT_REV-2_SCH_010523_01.pdf 图纸15/18（FMC/XCVR），3–5（DDR4）。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<03-compute/MPF300-video-schematics.zip>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/BoardDesignFiles/MPF300-Video-Kit-NS_Schematics.zip)

### A05　polarfire-som

MPFS250T-FCVG484E 的实际板级走线。PCIe RXD0–3 和 CSI 摄像头网络在不同页。 Apache-2.0，见 LICENSE，器件级 IP 另行核查。

提交 2025-07-28，`1c787f6b8bb91cfc65c87a11866b2d13cb3f11a0`。[本地仓库](<03-compute/polarfire-som>) · [上游](https://github.com/antmicro/polarfire-som)

- [pcie.kicad_sch](<03-compute/polarfire-som/pcie.kicad_sch>)
- [bottom-connector.kicad_sch](<03-compute/polarfire-som/bottom-connector.kicad_sch>)
- [crosslink.kicad_sch](<03-compute/polarfire-som/crosslink.kicad_sch>)
- [doc/polarfire-som-schematic.pdf](<03-compute/polarfire-som/doc/polarfire-som-schematic.pdf>)
- [polarfire-som.kicad_pcb](<03-compute/polarfire-som/polarfire-som.kicad_pcb>)

### A06　polarfire-soc-linux-examples

Linux 用户空间 DMA/中断与 V4L2 示例；需匹配板级地址、中断及设备树。 根 MIT 式许可；dma/LICENSE 等子目录单独核验。

提交 2026-01-28，`b2dc371a35b0af98c3dbb54de467f950ddda6f85`。[本地仓库](<03-compute/polarfire-soc-linux-examples>) · [上游](https://github.com/polarfire-soc/polarfire-soc-linux-examples)

- [dma/uio-dma-interrupt.c](<03-compute/polarfire-soc-linux-examples/dma/uio-dma-interrupt.c>)
- [pdma/pdma-ex.c](<03-compute/polarfire-soc-linux-examples/pdma/pdma-ex.c>)
- [multimedia/v4l2](<03-compute/polarfire-soc-linux-examples/multimedia/v4l2>)

## 04　开源相机

- **E01　作者发布的装配 BOM，可离线查看**。作者交互 BOM，IO board R0.10；元件位号、封装与布置。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<04-projects/Sitina-IOB-R0P10-BOM.html>) · [来源](https://zephray.me/bom/sitina1_iob_r0p10.html)
- **E02　传感器板 BOM，与同修订版原理图配套**。作者交互 BOM，sensor board R0.9；与 IOB R0.10 不同修订编号。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<04-projects/Sitina-SEB-R0P9-BOM.html>) · [来源](https://zephray.me/bom/sitina1_seb_r0p9.html)

### A01　Sitina1

CCD 相机的板级、结构与 PC 仿真。3aacb44 修改 LCD 三缓冲，b70303c 标注 r0p13 WIP。 硬件 CERN-OHL-P、软件/固件 MIT，按 README 的 License 和文件例外；厂商 3D 资产另行许可。

提交 2024-12-17，`b70303cd7ddad5c3c461821bca8c771d797d8b36`。[本地仓库](<04-projects/Sitina1>) · [上游](https://gitlab.com/zephray/sitina1)

- [gateware/sim/camsim.cpp](<04-projects/Sitina1/gateware/sim/camsim.cpp>)，L68
- [gateware/sim/main.cpp](<04-projects/Sitina1/gateware/sim/main.cpp>)，L234
- [gateware/sim/dispsim.cpp](<04-projects/Sitina1/gateware/sim/dispsim.cpp>)，L60
- [gateware/syn/syn.srcs/constrs_1/new/constraints.xdc](<04-projects/Sitina1/gateware/syn/syn.srcs/constrs_1/new/constraints.xdc>)
- [hardware/ioboard/pcb.kicad_pcb](<04-projects/Sitina1/hardware/ioboard/pcb.kicad_pcb>)
- [hardware/sensorboard-backport/afe.kicad_sch](<04-projects/Sitina1/hardware/sensorboard-backport/afe.kicad_sch>)
- [hardware/enclosure/sensorshade.SLDPRT](<04-projects/Sitina1/hardware/enclosure/sensorshade.SLDPRT>)
- [analog_sim/KAI_V_drive_reference.qsch](<04-projects/Sitina1/analog_sim/KAI_V_drive_reference.qsch>)
- [OLD_VERSIONS.md](<04-projects/Sitina1/OLD_VERSIONS.md>)

已按父提交获取的一级子模块：

~~~~text
75bae425627dd49a440b133b7785804b617f46af gateware/rtl/mulib (75bae42)
 38915fb5330cb8270b454afc0140a94489dc56db gateware/rtl/verilog-axi (38915fb)
 76b30d3a21f58b2adc2ecaacd85bccecf2ebacdc hardware/pcb_common (76b30d3)
~~~~

### A02　beta-hardware

传感器板、主板和 CAD；2bf7c46 加入新版 PCB，ac51590 更新传感器资料。 硬件 CERN OHL v1.2；零件库和 Datasheets 按各原权利人。

提交 2020-12-09，`23cd2d866ddf031240855f8a968a62bf456b4104`。[本地仓库](<04-projects/beta-hardware>) · [上游](https://github.com/apertus-open-source-cinema/beta-hardware)

- [PCBs/axiom_beta_sensor_cmv12000_tht_v0.16_r1.6c](<04-projects/beta-hardware/PCBs/axiom_beta_sensor_cmv12000_tht_v0.16_r1.6c>)
- [PCBs/axiom_beta_main_board_v0.36_r1.2](<04-projects/beta-hardware/PCBs/axiom_beta_main_board_v0.36_r1.2>)
- [Microzed-Heatsink/Heatsink_31x31x10.stp](<04-projects/beta-hardware/Microzed-Heatsink/Heatsink_31x31x10.stp>)
- [Enclosure/Skeleton_E-mount](<04-projects/beta-hardware/Enclosure/Skeleton_E-mount>)

### A03　axiom-firmware

CMV 寄存器初始化、SPI 与 AXI 写 DDR 的软件和硬件入口。 仓库含 GPL 多版本、CC 等，按每文件 SPDX 和 LICENSES；axiom_cmv_init.sh 为 GPL-2.0-only。

提交 2025-12-23，`cf1761523f96b1850a060b6aef6d17607bc8d213`。[本地仓库](<04-projects/axiom-firmware>) · [上游](https://github.com/apertus-open-source-cinema/axiom-firmware)

- [software/scripts/axiom_cmv_init.sh](<04-projects/axiom-firmware/software/scripts/axiom_cmv_init.sh>)，L7
- [peripherals/soc_main/cmv_spi.vhd](<04-projects/axiom-firmware/peripherals/soc_main/cmv_spi.vhd>)
- [peripherals/soc_main/axihp_writer.vhd](<04-projects/axiom-firmware/peripherals/soc_main/axihp_writer.vhd>)，L23
- [boot/axiom-beta/devicetree.dts](<04-projects/axiom-firmware/boot/axiom-beta/devicetree.dts>)

已按父提交获取的一级子模块：

~~~~text
a8da3457f2df45e06259a6423354390e7bda271d software/misc-tools-utilities (remotes/origin/licenses-111-ga8da345)
 9a4c1287980fcf765d592d666f7a10a0df560abc software/nctrl (remotes/origin/master-1-g9a4c128)
 a95baf23c769a4189eba8894d79b67df825c9449 software/webui (a95baf2)
~~~~

## 05　电路板与信号完整性

- **P01　布板、供电、时钟与高速链路约束**。DS60001681H，PDF 3–24 板级设计、25–27 检查表、28–33 布局。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<05-board/PolarFire-SoC-board-guidelines.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/UserGuides/PolarFire_SoC_FPGA_Board_Design_Guidelines_User_Guide_VB.pdf)
- **P02　参考平台供电及噪声验证**。ADI 第一方工程文章，网页入口；本地未归档。原发布者公开研究资料，保留版权；未确认开放再分发许可。仅存入口（本地请求未成功） · [来源](https://www.analog.com/en/resources/technical-articles/integration-collab-at-heart-of-hi-perf-image-sensor-ref-design.html)
- **P03　IMX530 实例传感器子卡网络与供电**。图签 LI-IMX530-SLVS-FMC Rev.1.0，2024-03-20；PDF 1 FMC，2 CMOS，3 电源/安装。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<05-board/IMX530-FMC-schematic.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/BoardDesignFiles/LI-IMX530-SLVS-FMCV1.01_SCH_20210420.pdf)
- **P04　另一代 FMC 原理图，核对版本与连接器**。PAC-IMX901-SLVS-FMC Rev.1.1，2025-09-26；PDF 2–5 框图、连接与供电。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<05-board/SLVS30-FMC-schematic.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/BoardDesignFiles/VIDEO-DC-SLVS30_Schematics.pdf)
- **P05　开关电源布板的 EMC 机理与案例**。TI SNVA834，2018-06，PDF 1 与不同 PCB 布局的 EMI 测量图。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<05-board/TI-SNVA834.pdf>) · [来源](https://www.ti.com/lit/an/snva834/snva834.pdf)
- **P07　厂商参考设计、供电拓扑与板测数据，按实际传感器区分**。TI TIDUAO8，2016-02，PDF 1 电源框图、后文测试与布局，选型需对照实际负载。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<05-board/TI-TIDA-00718.pdf>) · [来源](https://www.ti.com/lit/ug/tiduao8/tiduao8.pdf)

## 06　光机结构与热

- **M01　模组、卡口和光学基准工程图**。RPI-CAMHQ_R1，PDF 1 板轮廓与孔位、2 Power、3 Control。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<06-mechanics/RPi-HQ-layout.pdf>) · [来源](https://pip-assets.raspberrypi.com/categories/659-raspberry-pi-high-quality-camera/documents/RP-008203-DS-1-hq-camera-schematics.pdf)
- **M02　机架、CNC 与卡口装调记录**。AXIOM Beta/Enclosures，E-mount FFD verification、Cooling and Airflow、Filter Holders。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<06-mechanics/AXIOM-enclosure.html>) · [来源](https://wiki.apertus.org/index.php?title=AXIOM_Beta%2FEnclosures)
- **M03　拆解团队的商业相机结构实物记录，图片在线查阅**。Lensrentals，2014-01，传感器、铜片及三处垫片的拆解段落；图片依赖在线原页。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<06-mechanics/A7R-teardown.html>) · [来源](https://www.lensrentals.com/blog/2014/01/the-a7r-teardown-a-look-inside-sonys-awesome-full-frame-mirrorless-camera/)
- **M04　不同卡口的机械基准、法兰距与接口区分**。Edmund Optics，Lens Mounts，厂商应用笔记；网页入口。原发布者公开研究资料，保留版权；未确认开放再分发许可。仅存入口（本地请求未成功） · [来源](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/lens-mounts)
- **T01　动态功耗、活动率、温度估计和输入假设**。DS50003342D，PDF 5–29 功耗估算表工作流，30–32 批处理。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<06-mechanics/PolarFire-power-estimator.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/UserGuides/microsemi_polarfire_and_polarfire_soc_fpga_power_estimator_user_guide_ug0897_v5.pdf)

## 07　RAW、ISP 与 JPEG

- **D01　CFA、有效区域、黑白电平、色彩元数据**。v1.7.1.0，2023-09，PDF 27–29 黑白电平、32–36 色彩与白平衡；按 ActiveArea、DefaultCropOrigin 标签检索。Adobe 规范，专利授权见 L03。[本地原件](<07-imaging/Adobe-DNG-1.7.1.0.pdf>) · [来源](https://helpx.adobe.com/content/dam/help/en/photoshop/pdf/DNG_Spec_1_7_1_0.pdf)
- **D02　曝光、白平衡、LSC、降噪与标定**。Release 2，2026-10-20，7301bc91433c，PDF 20 起算法、53 起调参。CC BY-ND 4.0。[本地原件](<07-imaging/RPi-camera-tuning.pdf>) · [来源](https://datasheets.raspberrypi.com/camera/raspberry-pi-camera-guide.pdf) · [实际目标](https://pip-assets.raspberrypi.com/categories/1259-audio-camera-and-display/documents/RP-009070-TC-3-Camera%20Algorithm%20and%20Tuning%20Guide.pdf)
- **D03　Bayer 线性去马赛克原论文**。Malvar / He / Cutler，ICASSP 2004，PDF 1–4，滤波器与实验比较。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<07-imaging/Malvar-He-Cutler-2004.pdf>) · [来源](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/Demosaicing_ICASSP04.pdf)

### A07　rpicam-apps

拍摄事件循环、10/12/16 位解包、DNG 写入和 JPEG。 BSD-2-Clause，见 license.txt；编解码依赖逐项核验。

提交 2026-11-26，`fb3d23ffed8b4470485a8ebb4ed7d7e72196043e`。[本地仓库](<07-imaging/rpicam-apps>) · [上游](https://github.com/raspberrypi/rpicam-apps)

- [apps/rpicam_still.cpp](<07-imaging/rpicam-apps/apps/rpicam_still.cpp>)，L181
- [image/dng.cpp](<07-imaging/rpicam-apps/image/dng.cpp>)，L46
- [image/dng.cpp](<07-imaging/rpicam-apps/image/dng.cpp>)，L117
- [image/jpeg.cpp](<07-imaging/rpicam-apps/image/jpeg.cpp>)

### A08　libcamera

虚拟视频源与实传感器标定文件；虚拟管线列出的输出是 NV12/YUV420/ABGR8888/XBGR8888。 核心 LGPL-2.1-or-later；IPA、工具和调参文件按 SPDX、COPYING.rst。

提交 2026-11-12，`670581c2f85fed5b4596bc19275748a7b8316579`。[本地仓库](<07-imaging/libcamera>) · [上游](https://github.com/raspberrypi/libcamera)

- [src/libcamera/pipeline/virtual/virtual.cpp](<07-imaging/libcamera/src/libcamera/pipeline/virtual/virtual.cpp>)，L50
- [src/libcamera/pipeline/virtual/image_frame_generator.cpp](<07-imaging/libcamera/src/libcamera/pipeline/virtual/image_frame_generator.cpp>)，L129
- [src/ipa/rpi/vc4/data/imx477.json](<07-imaging/libcamera/src/ipa/rpi/vc4/data/imx477.json>)
- [src/apps/common/dng_writer.cpp](<07-imaging/libcamera/src/apps/common/dng_writer.cpp>)

### A09　LibRaw

可用作独立读回；测试时需记录构建选项，区分原生路径与可选 DNG SDK。 见 LICENSE.LGPL 和 LICENSE.CDDL 的双许可条款，排除另有声明的第三方内容。

提交 2026-12-03，`1ff8b4c4d8c3f752971b8304cc17ed0b532a276e`。[本地仓库](<07-imaging/LibRaw>) · [上游](https://github.com/LibRaw/LibRaw)

- [src/decoders/dng.cpp](<07-imaging/LibRaw/src/decoders/dng.cpp>)
- [src/decoders/fp_dng.cpp](<07-imaging/LibRaw/src/decoders/fp_dng.cpp>)
- [src/integration/dngsdk_glue.cpp](<07-imaging/LibRaw/src/integration/dngsdk_glue.cpp>)

## 08　电脑仿真与实测数据

- **V01　相机噪声与光电测试、模型适用范围**。4.0 Linear，2021-06-16，PDF 10 模型、21–23 Photon Transfer、29 冷却。CC BY-ND 4.0。[本地原件](<08-simulation/EMVA1288-Linear-4.0.pdf>) · [来源](https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf)
- **V02　CC0 实拍，raspistill 采集、PyDNG 转换**。raw.pixls.us #4171，2020-11-21；RP_imx477，PyDNG 转换；首 IFD，4056×3040，12 位，黑256/白4095。CC0 1.0。[本地原件](<08-simulation/IMX477-PyDNG-4171.dng>) · [来源](https://raw.pixls.us/getfile.php/4171/nice/RaspberryPi%20-%20RP_imx477%20-%2012bit%20(4%3A3).dng)
- **V03　CC0，JPEG 与 RAW 拼装的输入样例**。raw.pixls.us #4174，2020-11-21；raspistill，JPEG/RAW 拼装，更名为 .raw；同一机型，图像对应性未逐像素验证。CC0 1.0。[本地原件](<08-simulation/IMX477-raspistill-4174.raw>) · [来源](https://raw.pixls.us/getfile.php/4174/nice/RaspberryPi%20-%20RP_imx477%20-%204%3A3.raw)
- **V04　CC0，原生相机 DNG，对照转换器写出的 DNG**。raw.pixls.us #827，2017-01-12；Pentax K-7，原始 CFA 图 4736×3136，12 位，白4095；首 IFD 为 RGB 缩略图。CC0 1.0。[本地原件](<08-simulation/Pentax-K7-827.dng>) · [来源](https://raw.pixls.us/getfile.php/827/nice/Pentax%20-%20K-7%20-%2012bit%20(3%3A2).DNG)
- **V05　独立实验室单色 ASI2600MM 实机测试，不外推彩色版参数**。Michael Lesser，University of Arizona ITL，84321，2022-10-29；PDF 1 测量条件，5–11 增益、PRNU、PTC、线性、QE、暗信号。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<08-simulation/Arizona-ASI2600MM-report.pdf>) · [来源](https://uasal.github.io/assets/reports/ZWO_ASI2600MM_combined_report.pdf)

### A10　emva1288

参数化虚拟相机与测试；951944a 更新标准版本，39ce263 变更许可。 LGPL，见 LICENSE（v3 正文）与包元数据。

提交 2025-06-20，`2ed0b403e299b1a56c4a0a392f99d1ac2f2c1b8e`。[本地仓库](<08-simulation/emva1288>) · [上游](https://github.com/EMVA1288/emva1288)

- [src/emva1288/camera/camera.py](<08-simulation/emva1288/src/emva1288/camera/camera.py>)，L5
- [tests/test_camera.py](<08-simulation/emva1288/tests/test_camera.py>)

### A11　cocotbext-axi

流源、接收端与 AXI RAM 用于回压/缓存；只覆盖数字接口。 MIT，见 LICENSE。

提交 2026-08-24，`264319c17f0869e4d0efb15ad0e6d74e3bef453c`。[本地仓库](<08-simulation/cocotbext-axi>) · [上游](https://github.com/alexforencich/cocotbext-axi)

- [cocotbext/axi/axis.py](<08-simulation/cocotbext-axi/cocotbext/axi/axis.py>)
- [cocotbext/axi/axi_ram.py](<08-simulation/cocotbext-axi/cocotbext/axi/axi_ram.py>)
- [tests/axis/test_axis.py](<08-simulation/cocotbext-axi/tests/axis/test_axis.py>)
- [tests/axi/test_axi.py](<08-simulation/cocotbext-axi/tests/axi/test_axi.py>)

### A12　HotSpot

芯片与封装级热模型、功率轨迹及材料输入格式；机身需另建边界模型。 UVA 自定义宽松许可，保留 LICENSE 规定的版权及条款。

提交 2022-08-09，`f18831e48cef5d62580585cca0d7fab6c71bc3cc`。[本地仓库](<08-simulation/HotSpot>) · [上游](https://github.com/uvahotspot/HotSpot)

- [hotspot.c](<08-simulation/HotSpot/hotspot.c>)
- [examples/example1/example.config](<08-simulation/HotSpot/examples/example1/example.config>)
- [examples/example1/package.config](<08-simulation/HotSpot/examples/example1/package.config>)
- [examples/example1/gcc.ptrace](<08-simulation/HotSpot/examples/example1/gcc.ptrace>)

## 09　采购与制造

- **Q01　元件订购路径、包装料号与支持入口**。FRAMOS 料号页，Description 与订购入口，传感器页与渠道页文字有差异，以 Sony 对应后缀为先。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/FRAMOS-IMX571BQR-J.html>) · [来源](https://framos.com/products/sensors/area-sensors/imx571bqr-j-23299/)
- **Q02　旧 EVB 链接跳转后的目标快照**。旧套件地址当前重定向到 IMX06A 模组；存档仅记录跳转，不能作为现货或 EVB 交付承诺。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/FRAMOS-legacy-EVB-redirect.html>) · [来源](https://framos.com/products/sensors/sensor-evaluation-boards/sony-imx571bqr-evb-kit-c-mount-23296/) · [实际目标](https://framos.com/products/modules/fsmgo-modules/fsmgo-imx06a-8k-camera-module/)
- **Q03　2026-12-01 影像传感器业务交割公告**。原 ams 产品链接现指向 2026-12-01 业务交割公告，接续型号见 Q06。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/ams-CIS-sale-notice.html>) · [来源](https://ams-osram.com/products/sensor-solutions/cmos-image-sensors/ams-cmv12000) · [实际目标](https://ams-osram.com/news/press-releases/cis-closing)
- **Q04　板厂公布的可制造能力**。JLCPCB，刚性 PCB 制造能力表，BGA 扇出/间距及工艺条件。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/JLC-capabilities.html>) · [来源](https://jlcpcb.com/capabilities/Capabilities?type=1)
- **Q05　渠道原页，交叉核验后缀与询价路径**。RESTAR FRAMOS 的 Sony Starvis IMX571BQR-J 页面与地区询价入口；目前仅在线索引。原发布者公开研究资料，保留版权；未确认开放再分发许可。仅存入口（本地请求未成功） · [来源](https://www.restarframos.com/product/image-sensors-vision-components/image-sensors/sony-starvis-imx571bqr-j/)
- **Q06　现行产品、订货型号与支持渠道**。indie，CMV12000 产品页 Ordering Information；彩色 Q65114A0046。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/indie-CMV12000.html>) · [来源](https://www.indie.inc/product/cmv12000/)
- **Q07　来料保管、损耗与责任**。JLCPCB，Consignment Part Terms & Conditions 的供料、损耗及责任条款。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/JLC-consignment.html>) · [来源](https://jlcpcb.com/help/article/consignment-part-terms-conditions)
- **Q08　LGA 隐藏焊点检查**。JLCPCB，X-Ray Inspection Report Interpretation Guide，底端焊盘检测。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/JLC-Xray.html>) · [来源](https://jlcpcb.com/help/article/x-ray-inspection-report-interpretation-guide)
- **Q09　卡口座加工能力与图纸条件**。JLCCNC，CNC Machining Capabilities，标准公差与表面处理。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/JLCCNC-capabilities.html>) · [来源](https://jlccnc.com/capabilities/cnc-machining-service)
- **Q10　贴装计价构成与额外费用**。JLCPCB，PCB Assembly Cost，setup、贴装、检验、处理费等项目。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/JLC-assembly-pricing.html>) · [来源](https://jlcpcb.com/help/article/pcb-assembly-price)
- **Q11　英国个人零售参考，区分含税与运费**。The Pi Hut，UK High Quality Camera 商品价格，product:price:amount 与主商品价；运费另计。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<09-sourcing/PiHut-HQ-camera.html>) · [来源](https://thepihut.com/products/raspberry-pi-high-quality-camera-module)
- **Q12　淘宝个人采购线索**。2026-12-04，项目发起人在淘宝看到 IMX571 的 BQR、BLR、AQR 标注。本次公开检索未定位到可复核的具体商品页。待用商品分享链接或 SKU 截图确认所选规格、完整丝印、单颗价格及交付形态；AQR 的彩色滤阵与订货型号尚待证据。此项仅记录用户观察。

## 10　标准、专利与授权

- **L01　规范与成员访问条件**。MIPI CSI-2，Specification 与成员获取。MIPI 公开概要；完整规范限成员。[本地原件](<10-licensing/MIPI-CSI2-access.html>) · [来源](https://www.mipi.org/specifications/csi-2)
- **L02　组件采购与规范实施权**。MIPI FAQ，规格的使用与采购成品组件的区别。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<10-licensing/MIPI-FAQ.html>) · [来源](https://www.mipi.org/resources/frequently-asked-questions)
- **L03　DNG 规范专利授权与 SDK 获取入口**。Adobe，DNG Specification patent license；许可主体、范围、条件与例外；另区分 SDK。Adobe DNG 专利许可声明。[本地原件](<10-licensing/Adobe-DNG-license.html>) · [来源](https://helpx.adobe.com/in/camera-raw/desktop/dng-and-file-formats/digital-negative.html) · [实际目标](https://helpx.adobe.com/camera-raw/desktop/dng-and-file-formats/digital-negative.html)
- **L04　散热结构专利公开文本，权利要求及同族入口**。US8207489B2 公开专利，Claims，重点 claim 1 及同族；数据库状态须向目标司法辖区核验。专利公开文本；实施权另核。[本地原件](<10-licensing/US8207489B2.html>) · [来源](https://patents.google.com/patent/US8207489B2/en)
- **L05　SLVS-EC 标准发布机构与申请路径**。JIIA，Standard Documents，SLVS-EC 的 G3 专用入口。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<10-licensing/JIIA-standards.html>) · [来源](https://jiia.org/en/standard_dl/standard-documents/)
- **L06　G3 文件访问条件**。JIIA，G3 Documents Password Request Form，成员、转交限制及资格终止。G3 申请条款；只保存公开说明。[本地原件](<10-licensing/JIIA-request.html>) · [来源](https://jiia.org/en/g3_form/)
- **L07　索尼协议授权入口与规范来源**。Sony，高速接口 SLVS-EC 技术说明和 JIIA 路径。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<10-licensing/Sony-SLVS-EC.html>) · [来源](https://www.sony-semicon.com/en/technology/is/slvsec.html)
- **L08　Libero 使用与分发条款的特定版本**。Libero License Rev.09-013125，PDF 1 定义、2 §2–3、3 §7；具体组件的附加条款须复核。Microchip 条款原文。[本地原件](<10-licensing/Libero-EULA-v9.pdf>) · [来源](https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/swdocs/libero/microchip_non_exclusive_sw_license_libero_soc_design_suite_v9_1_31_25.pdf)
- **L09　欧洲专利官方登记簿与国家登记链接入口**。EPO Register，官方法律状态复核入口。原发布者公开研究资料，保留版权；未确认开放再分发许可。仅存入口（本地请求未成功） · [来源](https://register.epo.org/)
- **L10　卡口基本规范公开条件与适用申请者**。Sony，Conditions and Limitations，脚注1/2/3，镜头/适配器、法人和机身侧限制。Sony 公开授权范围说明。[本地原件](<10-licensing/Sony-E-mount-disclosure.html>) · [来源](https://support.d-imaging.sony.co.jp/www/e_mount/en/detail.html)
- **L11　正式申请、保密协议和范围**。Sony，Application Procedure，NDA 与资格评估步骤。原发布者公开研究资料，保留版权；未确认开放再分发许可。[本地原件](<10-licensing/Sony-E-mount-process.html>) · [来源](https://support.d-imaging.sony.co.jp/www/e_mount/en/process.html)

## 完整性与更新方法

以下 SHA-256 取自本地原件。V02–V04 同时与 raw.pixls.us 逐项发布的 SHA-256 一致。[样本登记与逐文件许可](https://raw.pixls.us/json/getrepository.php?set=all)

| ID | 字节 | SHA-256 |
|---|---:|---|
| D01 | 1176100 | `abdecfd8e104e8b86cc054d3a40b677bb2ebe87131bfde080a1df3ee16eb2f8d` |
| D02 | 33154714 | `43c504dfabbaa9d6699604e3dbebc16b530519270af8b3143ba7f3bac5e03f58` |
| D03 | 922359 | `3ff72638c049336f2fd0471810498e38de7c3ab88b3299f099033eb6ea7de24a` |
| EQ01 | 1249396 | `fd2ba74caae64129dd817984b84a479ce90800b4a5f0aa737f51c3612ad30f0f` |
| EQ02 | 1490563 | `6f5b36c1a31ac123e2405d1a7567d4c7226bac4bdacf081978bc67fb4da64741` |
| EQ03 | 326621 | `23483db71b9d716ebf16d975b3386776c9cdef238dc69875d5a4ff306e874a9a` |
| EQ04 | 326564 | `9a6588c6d4f4c81fedb6a499b4b5bc7fc4b8f12d6aac78a2d96b074643cbca5a` |
| EQ05 | 293723 | `6c31cc21478f85c6b0454c31b1f8f434713caeb0dd861b7a5b0b9ceb26ae9d6f` |
| E01 | 548111 | `24fdd06e9610b2a6d7e31cbcc54aa690f3cc1603c28e158e22f8829ed30b3d52` |
| E02 | 990431 | `4d8fda85e56746a9275f9f7060ea51be3ac51d395abbf4cf4866316cb6c534bb` |
| F01 | 5562490 | `596a3179e924a0b7283f4ad39d92bfe40ff0e1c2aef48730401661a79f71f311` |
| F02 | 1809381 | `0cc3c14d614702ad15bee871d2fc295c4e6dee79328c8e5f2f0e9f2ab2f81c89` |
| F03 | 2292015 | `a786009387ebf21231dc0af4ddd0903d444ce471d2260bc3a8754ce8b41cb95d` |
| I01 | 1034109 | `ef5d948be19cb34d1051414dc80da2235dc9133e9d20565d49ae968a18371ba9` |
| I02 | 509142 | `ce66c55cd9ad258aaf6f8d2b3c5c974a5fde8609e6f787671d447f02f7efc5ab` |
| I03 | 2100876 | `653f6633138077949c9635fdbe2acf4e00a76179cb7aa76fd6fc173f76dab428` |
| I04 | 914784 | `ab2ca7e50c959f2ec9735ac6392d3acd024956a59d240f3c6d55a860d661a4f0` |
| I05 | 43921 | `b6b336c4fdbda864792c2767178da0236245f0b45dc64976bf1992c98782cc82` |
| L01 | 384277 | `b05717266eee9c623f22976837b370f0e179ce7b1ad51eb23043ed118258f1b0` |
| L02 | 396731 | `5ac8958fabecbc4a657056892d54556eb2f5849ad885e7e3379de265117ce005` |
| L03 | 188279 | `58e8b4fc706b38251c4e6212d354bcaab895b2e5c6bae5b78ab7e894c31438e4` |
| L04 | 247702 | `ef70a7781220d683c515776c13839f1b80e67834ecf1736de0a45fa5c0955a1c` |
| L05 | 31880 | `254c55937cb98cdd8041a549f6c3719affdd54bcecf26e83aca8fe9ed80082b9` |
| L06 | 36998 | `ce4c2c39d41c68fea5c3cac54351263fa150a484b3fc4d5178c5d05d564e8d00` |
| L07 | 113084 | `c737e718a3465af12f83b1b5cdaf600e5fe1a7436b1d392d4702d9ff7f742943` |
| L08 | 339470 | `1b28d996911b828ffa66ec901bf4c084d74ee837faf4a87525d41e9df0d10daa` |
| L10 | 6473 | `6c1541ecab074ef7f36f3614b196e4c43b57a1f7f76754c91e6aaa4a27568634` |
| L11 | 8300 | `ce8e9aa99e99435dc9c56fc613980684dacfd147cbc42bc192dd3495e734fdd7` |
| M01 | 316408 | `05f7967bfe2981181005023557422a6864a127a34df4894e0f1d11caafaea128` |
| M02 | 41965 | `909590deb6836baa30f1c12a0c6b057244f14ee387fd00a0ef607401e70b39ad` |
| M03 | 86660 | `2e93231abfdc4ab25f6cc8185f7048151ed6e184a473461f37a6daa271fdf96f` |
| P01 | 913814 | `c4c6885786f23231f6c20a99e6ee35ce55a4b5b8b1d97668766f04a618d7f312` |
| P03 | 196793 | `b6fb5fcb4278c395fbba618f6013a89ea8ad4080df0e6c97a33cd2775ba2e200` |
| P04 | 290525 | `4b955bc7f5a51665de5df0be2816f98aa632dd3f77177444f8dd7ac890d78f8f` |
| P05 | 916529 | `00204f31e48b8fa23f30e59c86140eb5540877287cf6803ec0a4e8f5d5749cef` |
| P07 | 1232475 | `7f54f335a40c4fb6b44ba182b26b00031c13f856f03410cdb700113c60b9aaed` |
| Q01 | 673597 | `fa037cbcd1f0ee803bfea5489a63e68cf2a3941ec6211ba6f22a49bcd2e87eb7` |
| Q02 | 759338 | `cf08dd7bfeb3d0b13bb66f317c1e035325ae839860bc170a280c4d77efb63bc6` |
| Q03 | 279285 | `01dd232691f35325197b4379ea905a5f36b22682c96ba75187972f7739e2b6a0` |
| Q04 | 136985 | `6ac8898d8b09a5e355886cb19b2d63db50c16f1d39a31d1864b48f469bdafbc5` |
| Q06 | 231703 | `937bdae39b3929e26bc9121d15164e76f537832db4a2a87326c6dcb92dba6872` |
| Q07 | 127520 | `201f4632a47301292bd8aca4bb93e93dde170190eedfdc83a3acfd0ddb3036e2` |
| Q08 | 118991 | `2145fbffef9777a0310ac83681bd44383f40f2816c0868940ef9f40a11e06e70` |
| Q09 | 120677 | `3d4d37a9ed7c25a93529ec1f7a3ee5f7a43756795549c6c16cc9d69f989dc22e` |
| Q10 | 127736 | `e48e4cc00476f4eb899c6f5566d04edccdfff0b9d2a226dc3bcaac7ca0ed8e06` |
| Q11 | 470289 | `74178f509f2b1b152f14623eb40e50ce05d732e031ef1bfceeed1edf884ba903` |
| S01 | 119152 | `797c80de7a8e246f4bd2e5da223e1e6dd17fadfe48926ce26b9bf506c12abdbc` |
| S02 | 77638 | `6542aedb25ff4157325db4d50880dc640eb370bc996cbcc3f3ac12a05e6487e0` |
| S03 | 1188182 | `c6f020536c54f8e5d859c978e0adb95cc919d1ef306018df3312393bc70fe49e` |
| S04 | 2706329 | `9dffbb5db689424bcd3f817f5293beaf1cd9907ae2ac63dd62602df4690aaaec` |
| S05 | 827678 | `21365c8121a511ef02cfe699f862737b4d2925a9fab57b17ce0579ea68173383` |
| S06 | 61499 | `1e767f1c056791d4dd1040fba26dc757803e2a6a16d86f0dc3e3480c6c39fcaa` |
| S07 | 116172 | `f7f16f49341d7c0b53c47dcda7aef66c39aff4535b96abcd19fc1727c6abfc9b` |
| S08 | 116554 | `1ed150ce5c52f7be4c6daefef45b0e6111f4fe29ea4cf4291c37e8ef337c5d0f` |
| S09 | 278934 | `6f3e0fc16b9aceeb1b07105468357852f310e0a0c63c08ff5cf48f3240b6d437` |
| T01 | 747012 | `2eb5a4dfb0d4c6be46cfe2257060f1330c11e527b66177f4c8ae993edb3172ae` |
| V01 | 3170905 | `7d9839c3d09421696d2ed2ac35135fe2be3d7c0fd7c2ad51d737f6264683297a` |
| V02 | 18504228 | `840c21e7bed51328225d53a6917c1c4da0b82c45355e21ef7ea605676b3fcc7c` |
| V03 | 24693408 | `31c018591db61399820df4fc374956d3efe5a7ec849183c5cabc457af1b2bc21` |
| V04 | 20812821 | `f441c36678dfca4f38e25a580f4f8485d78d8067a054153bc36be71e56c92386` |
| V05 | 730095 | `8ba519da44fd39663e7eba61592647dc447b1e7b3c4dd7461b6f1134ee4bfcc6` |

更新同名 PDF 或网页时先比对哈希，给改变的正文记录新版及替代关系。仓库先查看上游新提交、板卡修订、子模块及许可变化，再更新引用；兼容性证据要能回到原提交。价格、MOQ 与授权资格均按日期和地区复核。
