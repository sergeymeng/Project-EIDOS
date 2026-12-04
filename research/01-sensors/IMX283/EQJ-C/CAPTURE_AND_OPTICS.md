# 实机、驱动、图像与光机资源

## 两条可追到实物的路径

- **板卡作者。** E09 记录作者从早期原始采集导出 DNG、在 dcraw 解码，继而写 V4L2 驱动并接到 libcamera 的过程。现场调试涉及裁切、光学黑区、色卡 CCM 和取景对焦量。文章是早期开发记录。文中若用一个“大小端”描述整个器件，不宜直接搬用：应区分 I²C 的寄存器地址、特定多字节寄存器的值、CSI RAW12 打包及内存字节序；当前驱动按寄存器使用 CCI_REG16_LE 等定义。作者的身份链另见 #7，此外有 CM4 采集系统 E20 与采访 E24。原照片和网页不计作可定量分析的 Bayer 样本。[开发原文](https://www.willwhang.dev/OneInchEye/) · [固定 Linux 驱动](../sources/linux-imx283.c)
- **另一位整机开发者。** Malcolm Wilson 的组装指南明确列出从 OneInchEye 获得的 IMX283、Pi 5 与 Mamiya C220 腰平取景器，并公开样片及机壳入口。在 OneInchEye #43，他也向原作者报告完成装机。其另一篇开发记录提出 Pentax PK/M42 与 0.5× 减焦方案。案例证明个人开发者可用采购来的模组开发独立的交互和机身，没有给出该台封装丝印、量化 MTF 或色噪标定。其 STL 页同时写个人使用、禁止再分发和 CC BY-NC-SA 4.0，本库仅登记入口。[作者组装指南](https://camerahacksbymalcolmjay.substack.com/p/build-guide-mini-hasselblad-style) · [作者光学设想](https://camerahacksbymalcolmjay.substack.com/p/building-a-camera-from-scratch)

## 取景、放大与曝光控制

当前 libcamera 固定版本的 sensor properties 第 224–232 行，对 IMX283 给出曝光延迟 2 帧、增益 1 帧、vblank/hblank 各 2 帧。2025 年增益修复明确将旧值 2 改为 1。树莓派 cam helper 另外在模式切换后隐藏一帧，计数对应哪个事件要分别建模。电脑测试可在 N 帧同时改变曝光和增益，按这组默认延迟生成帧和元数据，再注入丢一帧/旧模式尾帧；单张 DNG 的照片数据、曝光参数和原始帧号应保持一致。不同控制器/实际料号的生效帧仍待上板测量。[固定属性表](../../../07-imaging/libcamera/src/libcamera/sensor/camera_sensor_properties.cpp) · [增益修复提交](https://github.com/raspberrypi/libcamera/commit/aca8b701ac5645aaf13e2334c4c9e7610d4128a2)

OneInchEye #12 留有实机 XHS/XVS、控制总线和旧驱动模式切换的诊断：旧版从 2784 × 1828 取景转 5568 × 3664 RAW12 可能超时，保持同模式可用于对照，作者还发现接入逻辑分析仪及旧版电平转换可能影响测量。初期“缺写 HMAX”的猜测后来被作者重新审视。主线 B35/B36 的正式修复应与这条早期诊断分开阅读。它们共同给 EIDOS 提供可在电脑中重放的切换方向、错误尺寸、异常帧和超时情形。[旧版实测与后续更正](https://github.com/will127534/OneInchEye/issues/12#issuecomment-2027933966) · [现有验证规格](../CAPTURE.md)

## 画质标定与样本

固定版本的 pisp 与 vc4 两套调校均有黑电平、颜色矩阵和噪声模型。两份配置的 rpi.noise.reference_slope 分别是 3.005、2.147，reference_constant 都为 0。这些是不同后端的调校系数，不能当作传感器读噪电子数。E10 见调校提交的上游同行评审，其中维护者说准备在自己的 OneInchEye 上测试；该条消息没有报告测试结果。EQJ-C 单独的电子满阱、光子转换增益、温度依赖、QE/微透镜响应、滤镜堆叠及样本拍摄条件均未补齐。[PiSP 调校](../../../07-imaging/libcamera/src/ipa/rpi/pisp/data/imx283.json) · [VC4 调校](../../../07-imaging/libcamera/src/ipa/rpi/vc4/data/imx283.json) · [已合并的调校提交](https://github.com/raspberrypi/libcamera/commit/eb9bb35d80f2a973606b844f71be025e41e2a1f7)

复查原作者文章、上游调校记录、OneInchEye 和独立装机者样片、论坛 DNG 入口，尚未获得同时具备 EQJ-C 批次身份、可长期保存/重用许可、RAW 元数据、温度和曝光条件的暗场/平场组。合成图及其他传感器的 DNG 可用作软件回归输入；EQJ 光电测量仍需后续取得同批次样本。黑电平、噪声、CFA 相位和有效区必须与采集路径一同保存。[论坛样例线索](https://forums.raspberrypi.com/viewtopic.php?p=2228848)

## 不同卡口和主机的实际资源

- OneInchEye 的 3D 目录含被动 E 口 STL、快拆 STL、U3 和整板 STEP。PCB 中 U3 模型引用项目根的 IMX283.step，而仓库文件在 3D/ 下。直接查结构时可用已有的整板 STEP，其 PRODUCT 项包含 IMX283；如重导出需在工作副本里核对模型路径和变换。该模型是作者 CAD，感光面高度和装配公差还需正式资料。作者另在 #7 回复其使用的 IR 滤片平面尺寸为 20 × 16.8 mm，未给折射率、厚度、有效通光口径及装片间距。[原始 CAD](../../../04-projects/OneInchEye/3D) · [滤片问题与答复](https://github.com/will127534/OneInchEye/issues/7#issuecomment-1913345786)
- Pinefeat 对 OneInchEye 出过基于 C/CS 座的 EF/EF-S 转接控制器，有尺寸图、线缆装配 PDF 及 GPL 驱动。E07 第 3 页给 CS 版 66 × 31.5 mm、C 版 66 × 26.5 mm。其驱动在单独 I²C 地址 0x0d 工作，摄像头设备另行配置。可研究机械后伸、法兰定位、转接厚度、供电和镜头承力。带电镜头控制是该产品的功能，EIDOS 的全手动拍摄场景可使用更简单的镜头。[装配手册](sources/Pinefeat-CEF168-assembly.pdf) · [固件与驱动入口](../../../04-projects/Pinefeat-CEF168/readme.md)
- 作者 wiki 对 V2.0 与早期板的 FPC 锁片操作分别配图，另有 V2.0 起的 IMU/帧同步例子。要复现实验请记板版本、排线接触面、主机端口、内核与上层提交。Kurokesu 的 Jetson 模组与 FRAMOS、Leopard 等家族方案可作为不同主机、时钟与连接器的对照，缺少 EQJ 确切后缀的样板只算家族级证据。[作者固定 wiki 本地副本](../../../04-projects/OneInchEye-wiki/How-to-connect-the-FPC-connector.md) · [家族模组、主控和镜头对照](../SOURCE_INDEX.md)
