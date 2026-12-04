# 裸件、已装模组与获取授权资料的路径

同名检索还会命中错配的分销页，例如有卖家将此型号归在射频模组并标作 1/2.8 英寸、约 2 MP，缺乏原厂依据，与现有实物记录不符。该页排除出参数表。聚合询料表不会额外增加独立库存证据。[错配示例](https://tw.etei.com/product/imx283eqj-c)

2026-12-04。此前公开检索未定位到原厂公开发行的完整 EQJ-C 手册。随后用户提供了从索尼人员处取得的 E17Y03、支持包 Rev.1.0 和三份配置表，项目已按原件归档。个人小批供货、报价、批号，以及适用于该批的勘误和生命周期声明仍待核。[原件索引](SENSOR_SOURCE_INDEX.md)

| 出处 | 页面实际对应 | 对 EIDOS 的证据价值 |
|---|---|---|
| 嘉立创 E01，C9900189660 | Part # 为 IMX283EQJ-C，Manufacturer 列 JLCPCB Assembly，LGA-118、Extended、Standard Only、要求 X-ray；页面说明所购料仅用于后续 PCBA，不单独寄送。 | 有准确后缀登记的贴装入口，未见可证明现货、Sony 授权或可按原工艺交单的凭据。与 CQJ-C 的 C7500870 分开记录。 |
| 深圳市进业盛世科技 E02 | 商家自列 EQJ-C、SONY、CLCC、批号字段 19+，页面行标 2026-11-30。 | 作为精确后缀采购线索。与 E01 的封装写法不同，需原厂包装标签和机械图确认。挂牌数量不计作实存。 |
| 四海芯源 E03 | 商家自列 EQJ-C、SONY、LGA，批号字段 26+，表中库位 SZ-02，更新栏只写月日。 | 第二条询料入口。同样缺带批号的包装照片、原始授权链、独立检测、个人单颗条件与到货承诺。 |
| 模组厂商店 E04 | WN-L2603K450L-CP283。有一版商品标题带 EQJ-C，主规格表写 IMX283，成品为固定焦距 USB3 UVC 模组，输出栏列 MJPEG/YUY2。 | 标记为卖家自述的后缀线索。USB 成品可研究整机输出；该页面不足以证明能获得 Bayer RAW12 或 MIPI 裸接口。 |
| OneInchEye 成板 | #7 作者说明实际用料，#43 报告购买过作者的模块。#50 作者在 2026-10-24 表示自己的供货成本上升、当时暂无新批次。 | 已有可工作开发样板的实物链；不推断目前在库、整批一致、其他渠道价格或 Sony 生命周期。 |
| Sony E05/E06 | 买家地区和业务入口、消费相机传感器目录；RESTAR FRAMOS 等入口可追原厂文件与供货范围。 | 有权获取时优先索取 EQJ-C 适用版本。未确认愿向个人供应该器件或签发所需资料。 |

若将来进入采购，分别索取裸件及含 U3 的装配报价，并保留币种、税费、日期、数量阶梯、MOQ、交期和检验/换货范围。原包装、丝印双面照片、批次/日期码和追溯单据用于身份判断；采集已知条件的暗帧/平场用于检查热像素、条纹和污染。出图、报价、验收试片各自回答不同问题。当前未联系商家或提交订单。

申请资料应点名 EQJ-C，要求明确适用硅版本、是否可供个人参考、可以公开哪些派生原理图、焊盘封装、初始化代码及量产文件。模组厂的资料可能只覆盖模组端连接器；购买成品也不自动取得 Sony 文档分发权。[全部入口及快照](SOURCE_INDEX.md)

## 资料申请入口与候选判断

项目位于英国时，可从 [Sony Semiconductor Solutions 通用咨询入口](https://info.sony-semicon.com/en/inquiry) 或 [Macnica ATD Europe](https://www.macnica.com/eu/atd-europe/en/contact-us/) 询问。Sony 的欧洲经销商名录注明适用于工业及安防图像传感器；Macnica 自己另有消费相机用 CQJ-C 产品页。两者可用于转介，EQJ-C 的供货资格和文件授权尚待答复。

**取得本批器件资料前拟定的询问文本（未发送）**

> I am an independent developer in the UK evaluating the Sony IMX283EQJ-C for a portable interchangeable-lens still camera. Can an individual obtain engineering samples and the product specification for this exact ordering code? If it shares documentation with IMX283CQJ-C, could you identify the applicable document number, revision and any differences?
>
> I need the pin assignment and package drawing with the optical datum, electrical limits and power sequencing, register and readout-mode documentation, and assembly conditions. Are these available publicly or under NDA? May I publish my own schematic, PCB layout and sensor initialization code? If you do not handle this part, could you direct me to the appropriate Sony contact?

早期采购核查发现 Macnica 的 CQJ-C 网页写模拟电源 2.8 V，Sony CQJ 简介第 1 页给出 2.9 V。现可直接核到 EQJ-C 自身的 E17Y03 第 3 页，模拟电源推荐值为 2.9 ± 0.1 V。[Macnica 页面](https://www.macnica.com/eu/atd-europe/en/products/semiconductors/sony/sony-image-sensors/sony-imx283cqj-c/) · [EQJ-C 原件索引](SENSOR_SOURCE_INDEX.md)

评估自研前端时使用 E17Y03 第 3、16、75–77 页的电气条件。采购前还需落实一项具体工艺。E17Y03 第 85 页提示 X-ray 检验可能损伤传感器特性，嘉立创归档料号页列有 X-ray 检验。需由贴装方明确检验方法、适用剂量或替代流程，并用暗场、平场做样件验收。候选供应渠道仍可并行比较。[EQJ-C 数据手册](<sources/Sony-IMX283/IMX283EQJ-C_Data_Sheet(E17Y03)_171110(2).pdf>) · [嘉立创归档料号页](sources/JLC-EQJ-C.html)
