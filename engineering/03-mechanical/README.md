# 结构、外壳与热

负责相机装上镜头后的尺寸、手感、光轴稳定性及维修路径。

## 首轮实尺布局

[双板叠放布局与光轴剖面，A4 实尺图](EIDOS_stacked_layout_1to1.pdf) · [图面预览](EIDOS_stacked_layout_preview.png) · [制图源文件](draw_stacked_layout.py)

2026-12-04 方案 A 按两板叠放、握柄侧电池和双 USB-C 建立外形草模。外廓估算为 104 × 70 × 34 mm，从前壳平面至背屏为 31 mm，卡口突出 3 mm。第 1 页给机背投影，第 2 页给光轴水平剖面与接口侧视，第 3 页给光轴侧剖面与握柄电池仓。模型尚待实际模组、结构细节和装配干涉验证。

尺寸依据包括 [Sony E17Y03 第 7、86 页](../../research/01-sensors/IMX283/EQJ-C/SENSOR_SOURCE_INDEX.md)、[GCT USB4105 原厂图](https://gct.co/files/drawings/usb4105.pdf)、[Adafruit 2011 电池外形](https://www.adafruit.com/product/2011)和 [Kowa LM12HC 外形图](https://www.kowa-lenses.com/media/88/b6/b3/1712657469/LM12HC%20Datasheet.pdf)。C 口与镜头作为机械参照，电池借用外形，3:2 背屏模组及安装余量均为暂定。卡口标称法兰距指空气中几何值，实际装调需计入光学玻璃。

## 居中光轴与扩大主板的对照

[方案 B 实尺图及正面对照](EIDOS_centered_layout_1to1.pdf) · [对照预览](EIDOS_centered_layout_preview.png)。用同一制图源文件加 `--centered` 可重绘。

方案 B 将卡口与感光面放在 92 × 70 mm 机身的中心，保留 A 板及双 USB-C，把 B 板从 60 × 45 增至 86 × 50 mm。电池移到 B 板与屏幕之间，含卡口厚度估算为 40 mm。B 板背面在电池仓投影内约 36.5 × 50 mm，需限制器件高度并预留绝缘。仓外到板背、屏背的名义间隙分别为 0.9、0.5 mm，尚待依据真实器件、仓壁、公差及温升验证。两版均为布局比较。

## M43 卡口对照

[居中 M43 版实尺图](EIDOS_m43_layout_1to1.pdf) · [同尺度预览](EIDOS_m43_layout_preview.png)。运行制图源文件时传入 `--m43`。此候选沿用方案 B 后部堆叠，把卡口法兰向前移 1.724 mm，得到背屏至法兰面 41.724 mm、上下座圈名义余量各 6 mm。被动座按 [XIMEA 外形规格](https://www.ximea.com/accessories/lensadapters/mft-lens-mount-adapter)选取 Ø58 包络；[Samyang 12 mm F2.0 NCS CS](https://samyangus.com/products/12mm-f2-0-high-speed-wide-angle)按 M43 版尺寸计入装镜估算。锁销、后组与滤镜间隙、前框强度仍待实件验证。

## 工作包

传感器板与系统主板的[电气接口 A1](../02-electronics/imx283-sensor/INTERFACE.md)确定使用两只 2.5 mm 高的 31 位侧插座和屏蔽软排线。叠放草模按两座投影错开复核 4.4 mm 相向净空及锁扣开启空间，排线在机架处卸力，给光轴三点调平保留行程。A1 沿用居中光轴工作假设，M43 继续作为卡口候选。

| 工作包 | 要解决的问题 |
|---|---|
| 光机与承力 | 从卡口端面画到感光面，列出滤镜、固定点、装配基准、调平余量和镜头载荷路径。 |
| 外形与实体操控 | 以参考镜头制作带配重的 1:1 模型，验证衣袋取放、握持、拇指与食指的位置。 |
| 内部布置与热 | 在同一剖面放入传感器板、电池、主控和屏幕，标出连接器、线束弯折空间与热路径。 |
| 制造与维修 | 比较打印外壳和可下单的金属件，确认螺丝可达、拆装顺序、表面处理及公差链。 |

## 首个交付

输出带比例的整机剖面，以及含镜头厚度和重量的估算表。把机内空间和固定基准交给电气。

[整机决定](../../README.md) · [相关分区与接口](../README.md) · [研究资料索引](../../research/SOURCE_INDEX.md)
