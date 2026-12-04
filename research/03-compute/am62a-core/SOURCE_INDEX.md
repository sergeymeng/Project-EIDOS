# AM62A 主板核心设计原件

主板 A0 于 2026-12-04 使用以下本地版本。缓存位于本目录的 sources/。新检出可按文件名下载并核对哈希，解包及临时提取物保存在项目外。PDF 页码按顺序从 1 开始。

| 本地文件 | 发布者、版本 | 核对位置 |
|---|---|---|
| [am62a7.pdf](sources/am62a7.pdf) | [TI AM62Ax，SPRSP77F，2026-11](https://www.ti.com/lit/ds/symlink/am62a7.pdf) | 图 5-1（PDF 10），§5.2、§5.4 表 5-71，§6.5、§6.8、§6.10，AMB0484A 机械图及 4228703/A 焊盘图。U 速率级别和各器件工作点按订货型号区分。 |
| [amb-ibis.zip](sources/amb-ibis.zip) | [TI AM62Ax AMB IBIS，SPRM785C](https://www.ti.com/lit/zip/sprm785) | sprm785c.ibs 的 [Pin] 段有 484 个球位。旧版测试引脚别名另与 SPRSP77F 核对。 |
| [sprado2.pdf](sources/sprado2.pdf) | [TI AM62Ax/AM62Px/AM62Dx 板级设计指南，SPRADO2C，2025-09](https://www.ti.com/lit/ug/sprado2c/sprado2c.pdf) | 电源、电压监测、复位、时钟和晶体设计审查。具体电气值结合器件数据手册。 |
| [sprad66.pdf](sources/sprad66.pdf) | [TI AM62Ax DDR 板级设计与布线指南，SPRAD66B，2024-12](https://www.ti.com/lit/an/sprad66b/sprad66b.pdf) | 图 2-2 及 LPDDR4 表。32 位双通道、双秩接线，CA/CK/CKE 分支、片选复制、字节分组和标定。 |
| [sk-amb-revb.zip](sources/sk-amb-revb.zip) | [TI SK-AM62A-LP 设计文件，SPRR491B](https://www.ti.com/lit/zip/sprr491) | PROC135A 修订图纸第 12、14–16、26、31、41–42 页，BOM 中 U18/U26/U27 以及原始 Allegro ASCII 网表和焊盘。U18 为 AM62A74AUMSIAMBRQ1，与主板 U1 共用 AMB，但产品安全和环境后缀不同。U26、U27 与主板工作料号相同。 |
| [spruj66.pdf](sources/spruj66.pdf) | [TI SK-AM62A-LP 使用指南，SPRUJ66D，2026-09](https://www.ti.com/lit/ug/spruj66d/spruj66d.pdf) | §2.2.6.15 表 2-17 至 2-22，参考时钟、主/备用启动和设备模式的引脚编码。 |
| [micron-z42m.pdf](sources/micron-z42m.pdf) | [Micron 200b x32 Automotive LPDDR4X/LPDDR4，Z42M，Rev. F，2023-03](https://www.mouser.cn/datasheet/2/671/Micron_05092023_200b_z42m_automotive_lpddr4x_lpddr-3175533.pdf) | 文件号 CCM005-554574167-10812。PDF 1 型号，22 图 5 双通道双秩球位，37–40 上下电、复位与初始化。该份 Micron 原厂文档由 Mouser 镜像提供。 |
| [slvucm3.pdf](sources/slvucm3.pdf) | [TI AM62A 专用 PMIC 配置，SLVUCM3A，2026-06](https://www.ti.com/lit/ug/slvucm3a/slvucm3a.pdf) | 表 2-1 指定 NVM，表 3-1 与脚注指定 0.85 V 共轨，§3.1.2 说明 3.3 V 输入，表 5-1 指定五组 Buck 的电感，图 6-3、6-5 给出有序关/开时隙。 |
| [tps6593-q1.pdf](sources/tps6593-q1.pdf) | [TI TPS6593-Q1，SLVSE83B，2023-09](https://www.ti.com/lit/ds/symlink/tps6593-q1.pdf) | RWE 引脚和封装、§7.8 各 Buck 模式的有效电容与电感、32 kHz 晶体负载表 9-3。上电默认值另查 SLVUCM3A 的具体 NVM。 |
| [tps22965.pdf](sources/tps22965.pdf) | [TI TPS22965，SLVSBJ0F，2016-08](https://www.ti.com/lit/ds/symlink/tps22965.pdf) | DSG 脚位、VBIAS/VIN 推荐范围、§9.3.1 表 1 上升时间的测试条件和快速放电阻抗。 |
| [tps7a90.pdf](sources/tps7a90.pdf) | [TI TPS7A90，SBVS324B，2026-09](https://www.ti.com/lit/ds/symlink/tps7a90.pdf) | DSK 脚位、FB 0.8 V 及负载精度范围、有效输入/输出电容、NR/SS 电流与负载放电。 |
| [lmk6c.pdf](sources/lmk6c.pdf) | [TI LMK6x，SNAS826G，2025-03](https://www.ti.com/lit/ds/symlink/lmk6c.pdf) | LMK6C 推挽 CMOS，25 MHz 料号，DLF0004A 焊盘，tSTART_UP 条件与 1.8 V 输出。 |
| [sn74lvc1g17.pdf](sources/sn74lvc1g17.pdf) | [TI SN74LVC1G17，SCES351Y，2025-10](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf) | DBV 的引脚、1.8 V 施密特输入与 Ioff，供 POR 使用。 |
| [pca9306.pdf](sources/pca9306.pdf) | [TI PCA9306，SCPS113O，2023-09](https://www.ti.com/lit/ds/symlink/pca9306.pdf) | DCU 脚位，VREF2/EN 偏置、上下拉电源及典型开漏电平转换电路。 |
| [fh41-catalog.pdf](sources/fh41-catalog.pdf) | [Hirose FH41 系列目录，2019-04](https://media.digikey.com/pdf/Data%20Sheets/Hirose%20PDFs/FH41.pdf) | 原厂目录由分销商镜像提供。第 3–4 页给出 FH41-31S-0.5SH(05) 焊盘、屏蔽触点位置和端头尺寸。 |

精确型号还可查原厂目录。Micron 列出 32 Gbit、x32、200 球和 Production 状态。TDK 的 470 nH 电感与参考板 BOM 相同，设计应按负载和温度校核直流电阻、饱和及温升。32.768 kHz 两颗晶体的完整后缀来自同一 BOM。[Micron 内存](https://www.micron.com/products/memory/lpddr-components/lpddr4/part-catalog/part-detail/mt53e1g32d2fw-046-aut-b) · [TI 主控料号](https://www.ti.com/product/AM62A7/part-details/AM62A74AUMHAAMBR) · [TDK 电感](https://product.tdk.com/en/search/inductor/inductor/smd/info?part_no=TFM252012ALMAR47MTAA) · [ECS 晶体系列](https://ecsxtal.com/products/crystals/surface-mount-crystals/ECX-34Q/) · [Hirose 插座](https://www.hirose.com/en/product/p/CL0580-2216-0-05)

## 本地文件指纹

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| am62a7.pdf | 5655783 | 1f752cb7c13e832f18ad57799d47a61a454d5731a845a5b32057641e761f07f6 |
| amb-ibis.zip | 3371062 | 41348999398a04601b9d15c27b261c9402f7ce228bfd83d86f87aca092f70fcf |
| sprado2.pdf | 1005242 | 4bdc420be2442c355a692486ae58928c491e8bf3077dcd46c35b5ef687a7e494 |
| sprad66.pdf | 1512726 | 277d37e9a70619819d926d9201809e6771a90573fc0328e19374c373e4fdc251 |
| sk-amb-revb.zip | 90545600 | 42e502d98d22ecbe41be168ac9f7b38a9fb82d464f9b94441f5b2794ebff742d |
| spruj66.pdf | 13397632 | 674070a71cb44c664f98fc44684433e338e2347e7f34ee29e0d9693ab8b1dca1 |
| micron-z42m.pdf | 9133317 | 8353f617882c36eaa2fac51f4128372b516eb5e288a22fe7dc9eac77f6d6b391 |
| slvucm3.pdf | 725707 | 0f64025a8379179e26dc4b3a244a8baa895adf66eddde49588abe68addd9dfcf |
| tps6593-q1.pdf | 8463263 | 897005b5ce077736a8dd687433dd85adedfa4bffca3f282f033ecc501ec59d1b |
| tps22965.pdf | 1799236 | 3300eef743d7871f96c752227ae8f958006a902123ce2df351cf0772ec95a7e1 |
| tps7a90.pdf | 3176806 | 80fb3962747ce1fd3ea2ec089e669abe6ad62212053ed8b383d8aad9c3fa712f |
| lmk6c.pdf | 4198152 | d4fe28327f03e64fcc21694a811d76b554569fa196868936b993781d400242ba |
| sn74lvc1g17.pdf | 3016083 | b1c2be84689e790f5063164b7ecae3dacf1e66584ec54912b05d3e791158c08f |
| pca9306.pdf | 1546898 | 1cd97c734729f2bfca26ccaa93521c04c373568e4ebe6d892267dba2571e21e6 |
| fh41-catalog.pdf | 811638 | 3d680b7cc3991f507ec9e1fea13a0f4e33ca5b4a71cde729019d6064aa299aef |
