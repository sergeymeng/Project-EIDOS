# OneInchEye 四版硬件档案

归档以公开 Git 提交生成各版完整源码 ZIP，包含该版 LICENSE、原理图、PCB、Gerber、贴装表及当版提供的 3D 文件。各 ZIP 仅含一个版本，历史和 diff 可查 [完整 Git 仓库](../../../04-projects/OneInchEye)。这些压缩包用于研究。

| 版本 | 提交日期 / Gerber 输出日期 | 固定提交 / 上游 | 可离线打开的包与 SHA-256 |
|---|---|---|---|
| v1.3 | 2023-04-18 / 2023-03-19 | [`33cd5119633f6d8af4f5917d2a961e267d4b8d12`](https://github.com/will127534/OneInchEye/tree/33cd5119633f6d8af4f5917d2a961e267d4b8d12) | [版本 ZIP](board-revisions/OneInchEye-v1.3.zip) · `271e95711c64b3eaf524f31cac20717cb22e7eeb03ce7173da7bb56d7f74c6d7` |
| v1.4 | 2024-02-17 / 2023-11-19 | [`ab3c0171d8cb14d0bc615261daeaa05a92c10da4`](https://github.com/will127534/OneInchEye/tree/ab3c0171d8cb14d0bc615261daeaa05a92c10da4) | [版本 ZIP](board-revisions/OneInchEye-v1.4.zip) · `db4d4976a4a3b706373a528fdafed8d7d1235a1eea0da63c4908a3760dddd324` |
| v2.0 | 2024-10-05 / 2024-09-15 | [`ff07bfc59e5843f2b5c62bceb4ebe676bcbd1589`](https://github.com/will127534/OneInchEye/tree/ff07bfc59e5843f2b5c62bceb4ebe676bcbd1589) | [版本 ZIP](board-revisions/OneInchEye-v2.0.zip) · `4bc730126048fd4dabccf09ae638dd91312b594e43bf63c9cdaa4e6fdf4b053c` |
| v2.1-WIP | 2026-01-01 / 2025-07-27 | [`95fd695905b14ef6db79789743de0b3649cbbc88`](https://github.com/will127534/OneInchEye/tree/95fd695905b14ef6db79789743de0b3649cbbc88) | [版本 ZIP](board-revisions/OneInchEye-v2.1-WIP.zip) · `c66aabd714dd2b20effef757ffd0541aa2b6dd0ae84601031adb4e63e6a0761d` |

## 版本之间值得区分的部分

1. v1.3 使用 CSV 格式的贴装 BOM，后续三版使用 XLSX，四版 CPL 都是 XLSX。实际读取表格单元格后，四版的这两张生产表都没有 U3，但每版 PCB 均有 U3，值为 IMX283EQJC。四版 118 个编号圆形焊盘的局部几何和功能名一致。原理图、PCB 和 Gerber 属同一工程的不同输出，仅证明文件内部一致。不同修订的板坐标和部分自动网络名有变化。
2. v2.0 的历史提交 bb263f4 调整为 39 mm 方板并增加 IMU，已有被动 E 卡口和快拆 STL。v2.1 工作版本加入器件/整板 STEP 并更新图纸和生产输出。四版版本名与 Gerber 生成日期、Git 提交日期不同，回查时必须保留三者。既有 PDF 标题栏版本也可能滞后。
3. 最新版 B_Paste.gbr 对 U3 有锡膏图形，B_Cu.gbr 有 U3 的引脚编号和焊盘坐标；CPL/BOM 却均未委托贴装传感器。这和作者将普通元件交厂、另行装传感器的历史做法吻合。图中 118 个 0.9 mm 圆焊盘之外还有四块 NC 角部图形；按 CAD 图形数计数会得到 122。
4. 精确后缀裸件的回流界限、器件/焊盘方向、检测条件、玻璃清洁、返修与良率仍需针对选定工艺另行查证。作者个人的低温焊接经验仅作历史参考，不能作为代工方批准的生产配方。

[逐焊盘表](U3_PAD_AUDIT.md) · [采购和代工](SUPPLY.md) · [资料索引](SOURCE_INDEX.md)
