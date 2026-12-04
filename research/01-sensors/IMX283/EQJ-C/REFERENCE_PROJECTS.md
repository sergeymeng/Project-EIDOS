# 附录 · 外部参考工程的固定版本

2026-12-04。资料归属按仓库和文件分别记录。已有家族资源沿用原版本，新增两个克隆为作者 wiki 和 Pinefeat 镜头控制器。

| 资源 | 固定提交 | 具体位置及用途 |
|---|---|---|
| OneInchEye | 95fd695905b14ef6db79789743de0b3649cbbc88 | 原理图 L3138 起为 U3 库符号、L20397 起为实例，PCB L23779 起为 U3。根许可 MIT。[本地原理图](../../../04-projects/OneInchEye/OneInchEye.kicad_sch) · [分版本归档及上游](BOARD_REVISIONS.md) |
| OneInchEye 驱动 | c7dab0ac5716de5b8c7184b524b03e9357c06a13 | 作者的历史 V4L2 实现，模式数组、初始化和控制；驱动为 GPL-2.0。[本地](../../../04-projects/imx283-v4l2-driver/imx283.c) · [上游](https://github.com/will127534/imx283-v4l2-driver/blob/c7dab0ac5716de5b8c7184b524b03e9357c06a13/imx283.c) |
| Raspberry Pi libcamera | 670581c2f85fed5b4596bc19275748a7b8316579 | sensor properties L224–232；同树 pisp/vc4 两份调校及 cam_helper。按各文件许可使用。[本地](../../../07-imaging/libcamera/src/libcamera/sensor/camera_sensor_properties.cpp) · [上游](https://github.com/raspberrypi/libcamera/blob/670581c2f85fed5b4596bc19275748a7b8316579/src/libcamera/sensor/camera_sensor_properties.cpp) |
| Pinefeat CEF168 | 8380abb4bb6b586df87790960aaac2a7daca3a57 | GPL-2.0。设备树 0x0d，sensors.txt 第 3 行、readme.md 第 112 行涉及 IMX283，另有 cef168.c、calibrate.cpp、doc/serial.md。[本地](../../../04-projects/Pinefeat-CEF168/cef168.dtsi) · [上游](https://github.com/pinefeat/cef168/tree/8380abb4bb6b586df87790960aaac2a7daca3a57) |
| OneInchEye 作者 wiki | 3efeb5d35c7709cf57b6f1ae57cb1a8cf8c160dc | 2026-05-16。Quick Start §§1–9、按板修订区分的 FPC 接线、VSYNC 与 IMU 对时。独立仓库未见单列许可，公开再分发需确认。[本地](../../../04-projects/OneInchEye-wiki) · [作者 wiki](https://github.com/will127534/OneInchEye/wiki) |

Linux 主线/树莓派固定版本、Kurokesu、DNG 编码器及其源码许可见[家族索引 B02–B05/B16/B35–B37、G3/G4/G6](../SOURCE_INDEX.md)。早期运行案例、独立装机者与照片见[实机、驱动与光机证据](CAPTURE_AND_OPTICS.md)。采购与工艺所用作者答复见[来源与采购](SUPPLY.md)及[电气输入](DESIGN_INPUTS.md)。
