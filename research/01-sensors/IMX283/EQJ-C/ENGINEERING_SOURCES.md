# 从 CMOS 出发的工程资料

EIDOS 从采购的封装 CMOS 出发，自行设计其外部系统。按下列顺序建立依据。各行同时给出可回答的问题和资料适用的型号。

| 设计输入 | 优先阅读 | 目前的适用边界 |
|---|---|---|
| 目标裸器件的身份及文档 | [E17Y03、支持包 Rev.1.0 和三份配套寄存器表](SENSOR_SOURCE_INDEX.md) · [精确料号档案](SENSOR_DOSSIER.md) | E17Y03 首页和第 86 页分别确认 EQJ-C 与 118 引脚陶瓷 LGA 封装图。选择替代料需核相应版本和镜头目标 CRA。 |
| 像元、阵列、光学黑区、读出、ADC | [E17Y03 第 2、43–54、63–64 页](<sources/Sony-IMX283/IMX283EQJ-C_Data_Sheet(E17Y03)_171110(2).pdf>) · [公开 CQJ 简介](../sources/sony-IMX283CQJ.pdf) | 可按 EQJ-C 的模式、位深和真实传输边界制定电脑测试。三份表各自指定了模式列与时序。 |
| 硅片光电转换、读出噪声来源 | [Sony 技术说明、作者论文与范围](SENSOR_SOURCE_INDEX.md) · [从入射光到 DN 的量纲与测量](CHARACTERIZATION.md) | 通用物理约束和测量方法；没有给 EQJ-C 填入其他器件的绝对参数。 |
| 封装、盖玻璃、污染与安装 | [E17Y03 第 7、84–86 页](<sources/Sony-IMX283/IMX283EQJ-C_Data_Sheet(E17Y03)_171110(2).pdf>) · [Sony 通用处置手册第 7 章](../sources/Sony-device-handling.pdf) | EQJ-C 已有光心、感光面高度、公差与回流依据。板上焊盘、钢网、X-ray 剂量和厂内验收仍待确认。 |
| 光电与温度验证 | [EMVA 1288 Linear](../../../08-simulation/EMVA1288-Linear-4.0.pdf) · [EMVA 1288 General](sensor-sources/EMVA1288-General-4.0.pdf) · [EIDOS 测量方案](CHARACTERIZATION.md) | 先测线性 RAW 的光子转移、暗场、空间非均匀性和光谱；输出经非线性处理时检查 General 的适用条件。 |
| 由器件条件推导系统 | [逐项需求与开放选型](SENSOR_DOSSIER.md) · [自主电气设计与候选建模资源](DESIGN_INPUTS.md) | 从模式推数据量，从供电、时序和噪声约束选拓扑，从感光面与像场选择机械结构。 |

[器件与测量原始资料及哈希](SENSOR_SOURCE_INDEX.md) · [渠道、模型和外围元件索引](SOURCE_INDEX.md) · [附录：外部工程及其固定版本](REFERENCE_PROJECTS.md)
