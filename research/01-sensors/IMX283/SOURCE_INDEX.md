# IMX283 原始来源与固定版本

2026-12-04（英国）。B / G 编号用于本专题。厂商资料版权归发布者，未确认开放许可的公开资料限本库个人研究，公开分享使用原始链接。网页快照不含全部交互资源。内核补丁依对应源码许可审查。未标文档日期的网页以本次采集时间定位。

## 文档、网页、内核与修复

- **B01**　Sony Ver.1.0 (2018)，PDF 1 Features、2 Device Structure / Basic Drive Mode。 [原始入口](https://www.sony-semicon.com/files/62/pdf/p-13_IMX283CQJ_Flyer.pdf) · [本地](<sources/sony-IMX283CQJ.pdf>) · SHA-256 `5722472c00624974aa2abf1197b370b37f19aeef786581aa6b8c82038c7e7854`
- **B02**　Linux 007722b8211f7b34fdf21b1e6a9c32497633ea29，L39–40 默认值、269 起 XCLK、397–541 链路与模式、994–1207 唤醒与电源、1418–1451 端点。GPL-2.0。 [原始入口](https://raw.githubusercontent.com/torvalds/linux/007722b8211f7b34fdf21b1e6a9c32497633ea29/drivers/media/i2c/imx283.c) · [本地](<sources/linux-imx283.c>) · SHA-256 `9fb7ae0fc0701ee89240a6bcb529be8944013b33012967dbea2a7708206f2d8e`
- **B03**　同 B02，sony,imx283.yaml 的 properties 与 example。GPL-2.0-only OR BSD-2-Clause。 [原始入口](https://raw.githubusercontent.com/torvalds/linux/007722b8211f7b34fdf21b1e6a9c32497633ea29/Documentation/devicetree/bindings/media/i2c/sony,imx283.yaml) · [本地](<sources/linux-imx283-binding.yaml>) · SHA-256 `b27d9d595bde28c0385fc3b74b16c97ce6df2e33f9dace2cfa948d944d50b55e`
- **B04**　Raspberry Pi 内核 75fdb7c4ce1c70a8febfb4ecded4067b2786bebc，imx283.c L1121、1166–1167 启停。GPL-2.0。 [原始入口](https://raw.githubusercontent.com/raspberrypi/linux/75fdb7c4ce1c70a8febfb4ecded4067b2786bebc/drivers/media/i2c/imx283.c) · [本地](<sources/rpi-imx283.c>) · SHA-256 `1140530f7cd263babf7988b5704107b22c63ed002e3015d870ffef26f665f2fe`
- **B05**　同 B04，imx283-overlay.dts 的 clk_frag、reg_frag、csi_frag。GPL-2.0-only。 [原始入口](https://raw.githubusercontent.com/raspberrypi/linux/75fdb7c4ce1c70a8febfb4ecded4067b2786bebc/arch/arm/boot/dts/overlays/imx283-overlay.dts) · [本地](<sources/rpi-imx283-overlay.dts>) · SHA-256 `843633ab13117a8f724087f3412e1c068c31905e910a2979cb737f84af1bd3c5`
- **B07**　Leopard Imaging LI-IMX283-MIPI-133H v1.1，2022-05-26，PDF 2 模组与镜头规格、3 接口及机械尺寸。 [原始入口](https://leopardimaging.com/wp-content/uploads/pdf/LI-IMX283-MIPI-133H_Datasheet.pdf) · [本地](<sources/Leopard-LI-IMX283.pdf>) · SHA-256 `b1d718603b72629546551bea8b16ee3de68c7b0ed1ac0e58e678a11a16da6f0d`
- **B08**　FRAMOS，Sony IMX283CQJ-C 订货号与渠道入口。 [原始入口](https://framos.com/products/sensors/area-sensors/imx283cqj-c-21902/) · [本地](<sources/FRAMOS-bare-CQJ-C.html>) · SHA-256 `99d571b52cb3290ab3cba01d7eebf1ef3e785e46f9f15fc7b9159fc822d9ba30`
- **B09**　RESTAR FRAMOS，IMX283CQJ-C 器件销售入口。 [原始入口](https://www.restarframos.com/amer-en/product/image-sensors-and-vision-components/image-sensors/sony-imx283cqj-c/) · 仅链接
- **B10**　Waveshare，IMX283 20.3MP Camera (35928)，Overview / Specifications / Resources，成品模组及镜座。 [原始入口](https://docs.waveshare.com/IMX283-20.3MP-Camera) · [本地](<sources/Waveshare-module.html>) · SHA-256 `6c18926b8e7ebfd368863f8b66e505c03aec625d37627996e9f0bf8e90bbbf41`
- **B11**　Kowa LM12HC，产品 11039，Sensor size、Pixel size、Weight、Mount。 [原始入口](https://www.kowa-lenses.com/LM12HC-1-12.5mm-5MP-C-Mount-Lens/11039) · [本地](<sources/Kowa-LM12HC.html>) · SHA-256 `c548c8880343feb73a884ecc2c349be87b4a0b7f692b92bdd9ef3e0746996e23`
- **B12**　Edmund Optics，Lens Mounts，C-Mount、CS-Mount、S-Mount。 [原始入口](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/lens-mounts) · 仅链接
- **B13**　Micro Four Thirds，FAQ 的系统和镜头兼容项。 [原始入口](https://www.four-thirds.org/en/faq/) · [本地](<sources/MFT-FAQ.html>) · SHA-256 `b1a9f13de8f5528826d4e82c3cbed226ddd9f2e0e1814df695b6ade42cb03527`
- **B14**　OneInchEye 作者，Solar eclipse 2024，装机及现场拍摄配置，第三方实物。 [原始入口](https://www.willwhang.dev/Solar-eclipse-2024/) · [本地](<sources/OneInchEye-author-field-test.html>) · SHA-256 `197456289b27bc77e14e7f083203ed26fa9ca5e64aba16dfb799dc136664b87a`
- **B15**　OneInchEye 作者 wiki，Quick Start Guide，旧系统配置实例，按文件哈希定位。 [原始入口](https://raw.githubusercontent.com/wiki/will127534/OneInchEye/OneInchEye-Quick-Start-Guide.md) · [本地](<sources/OneInchEye-Quick-Start.md>) · SHA-256 `4bf572ffac2ba1b60effd2255817a4f4f375f26824b3f40ef51b7105f1746a0d`
- **B16**　同 B04，imx283.dtsi，cam_node / cam_endpoint，供电、地址、四 lane 及频率。文件未单列 SPDX，随树审查。 [原始入口](https://raw.githubusercontent.com/raspberrypi/linux/75fdb7c4ce1c70a8febfb4ecded4067b2786bebc/arch/arm/boot/dts/overlays/imx283.dtsi) · [本地](<sources/rpi-imx283.dtsi>) · SHA-256 `83608a038b6ea1fbd800e9f4966ff400f6e28303c6c7590fb1018f7e18ed84fb`
- **B17**　JLCPCB C7500870，Manufacturing / Assembly，服务约束、检测及目录封装。 [原始入口](https://jlcpcb.com/partdetail/Sony-IMX283CQJC/C7500870) · [本地](<sources/JLC-C7500870.html>) · SHA-256 `294ae62bdc5f0feff9a86bf721475c506cbd804aa89ef6744bffc7d517d0acaa`
- **B18**　铭匠 APS-C 10mm F2 产品参数、卡口、重量；重量依版本。 [原始入口](https://en.ttartisan.com/?aps-c-lenses/79.html=) · [本地](<sources/TTArtisan-10mm.html>) · SHA-256 `898085e95bbc5abb408f3cc1c6632a75ca367194e2c02c39bc40c535a82084d5`
- **B23**　Kurokesu 283C-CSI-CS 商品配置及含税价；不支持估算裸器件价格。 [原始入口](https://www.kurokesu.com/shop/camera_modules/283C-CSI-x) · [本地](<sources/Kurokesu-283-CSI.html>) · SHA-256 `003a730110f079ca6a51c2acc97a07833d1eafd2c36be9f2535a38973d7b0708`
- **B24**　Kowa Vision LM12FC24M 的像场、像元、焦距与重量。 [原始入口](https://www.kowavision.com/products/lm12fc24m) · [本地](<sources/Kowa-LM12FC24M.html>) · SHA-256 `e5d29ae4184189130be784e2e83143e5a4134660d9c6ba0d36ebbd4e6ac8e94e`
- **B25**　Kurokesu 模组厂工程记录，20M IMX283 CSI-2 camera module。 [原始入口](https://www.kurokesu.com/blog/20m-imx283-1-csi-2-camera-module) · [本地](<sources/Kurokesu-field.html>) · SHA-256 `ab2ea7c6bb69712c43ffb41ef8c0f192ca308cbcfe0433a46de771a1f23d72fd`
- **B26**　FRAMOS，FSM-IMX283 产品表及附件，模组配置。 [原始入口](https://framos.com/products/modules/framos-sensor-modules/fsm-imx283-sensor-module-26343/) · [本地](<sources/FSM-IMX283-module.html>) · SHA-256 `07b0cdcafc6010e3adf374ca0ff69f6cb2959f341dd661313de16d941bce5b9d`
- **B27**　Sony Semiconductor Quality and Reliability Handbook 第三版，PDF 183–184，印刷页 7-3 起 §7.1.1.1，通用封装指导。 [原始入口](https://www.sony-semicon.com/files/62/Handbook_e_202004.pdf) · [本地](<sources/Sony-device-handling.pdf>) · SHA-256 `e7da576c8a4e8b7005e187f8a13e3649caff717461a6c04eeb74bc6eb805685f`
- **B28**　FRAMOS FSM 模组目录 IMX283 行，料号、卷帘、lane 与帧率；组合 B26 使用。 [原始入口](https://docs.framos.com/en/latest/FSMEcosystem/ProductDocumentation/FSM/index.html) · [本地](<sources/FRAMOS-FSM-index.html>) · SHA-256 `5ca3f0b8a6dd2acf97c2af187200683514b753f89bc6d71d06e7f4fae5c1b152`
- **B29**　Commonlands M12 系列，螺纹、镜头可覆盖像场的差别。 [原始入口](https://commonlands.com/collections/m12-lenses) · [本地](<sources/Commonlands-M12.html>) · SHA-256 `f0233f97948a4d34a42d5e47c97ff93e154c6b763db8ef402b404186fc3322b5`
- **B30**　FRAMOS FSM-IMX283 v1.1b，PDF 1–2 模组，5 权利声明限制存储及复制；只记入口，授权版循 B26 获取。 [原始入口](https://scientificimaging.com/wp-content/uploads/2021/01/FSM-IMX283_V2A_Datasheet_v1.1b_Full.pdf) · 仅链接
- **B31**　老蛙 CF 10mm f/4 Cookie，产品页 Overview / Specifications；尺寸见 B32。 [原始入口](https://www.venuslens.net/product/laowa-10mm-f-4-cookie/) · 仅链接
- **B32**　老蛙使用手册，PDF 6 中文规格，9–11 零件、机械光圈环、对焦与尺寸。 [原始入口](https://www.laowalens.com/Public/Uploads/uploadfile/files/20240403/LAOWACF10mmF4.0Cookie.pdf) · 仅链接
- **B33**　Raspberry Pi Picamera2 Guide，RP-008156-DS-7，PDF 元数据 2026-10-27，第 22–26、79 页 raw / sensor 配置与打包。 [原始入口](https://pip-assets.raspberrypi.com/categories/659-raspberry-pi-high-quality-camera/documents/RP-008156-DS-7-picamera2-manual.pdf) · [本地](<sources/Picamera2-manual.pdf>) · SHA-256 `0c11befd680111b4e056a3f465303d62342eee65f57a89b2aadfd8b09e7377f7`
- **B34**　Raspberry Pi CM5 Datasheet，RP-008180-DS-8，PDF 元数据 2026-11-19，第 6、10 页 MIPI 接口。 [原始入口](https://pip-assets.raspberrypi.com/categories/944-raspberry-pi-compute-module-5/documents/RP-008180-DS-8-cm5-datasheet.pdf) · [本地](<sources/CM5-datasheet.pdf>) · SHA-256 `47f4eada50a7e0cf4807ecb60a02774b9c151739e2d2b4df1c5315ac7ff21f92`
- **B35**　Linux 9206359b2c396ff594adf39bc7daaadab0fcb367，作者日期 2026-02-14。提交说明及 start_streaming、disable_streams diff，旧尺寸帧与 FIFO 溢出。 [原始入口](https://github.com/torvalds/linux/commit/9206359b2c396ff594adf39bc7daaadab0fcb367) · [本地](<sources/linux-fix-large-to-small.patch>) · SHA-256 `ae56c10d1d9cc34869c7c1b8661e5baf7ffef5751a7aaea17ed12fb5fac3c307`
- **B36**　Linux bce1349dbf6348ddee47308e2ed08878356de317，作者日期 2026-02-14。提交说明及 disable_streams diff，完整待机、热切回全幅。 [原始入口](https://github.com/torvalds/linux/commit/bce1349dbf6348ddee47308e2ed08878356de317) · [本地](<sources/linux-fix-standby.patch>) · SHA-256 `4bf8968665973bcb547f79a4787c17d29becc4c793ce469777ef418742e8bd49`
- **B37**　Linux bac5990b8848d984b011d2d83569cae1f0c56ba0，作者日期 2026-01-12。提交说明及 MIPI_CLK diff，连续/非连续时钟。 [原始入口](https://github.com/torvalds/linux/commit/bac5990b8848d984b011d2d83569cae1f0c56ba0) · [本地](<sources/linux-noncontinuous-clock.patch>) · SHA-256 `202b9cdb2ae5a96709fc918d8268aee6e8ca2ce4c30c7265bc2d7103bdbd7e5b`

## 固定仓库与具体位置

前四个仓库本轮归档，其余沿用已固定的成像栈。更新时比较提交差异，重新核对模式、时钟、裁切和元数据。

- **G1 OneInchEye**　2026-01-01，`95fd695905b14ef6db79789743de0b3649cbbc88`。同版 OneInchEye.kicad_sch、OneInchEye.pdf、Gerber/CPL_JLCSMT.xlsx、bom/BOM_JLCSMT.xlsx。U3/J1/U7/FL1–5。MIT；v2.0 标签与之后 V2.1 WIP 分别核图。 [本地具体文件](<../../04-projects/OneInchEye/OneInchEye.kicad_pcb>) · [上游固定版本](https://github.com/will127534/OneInchEye/blob/95fd695905b14ef6db79789743de0b3649cbbc88/OneInchEye.kicad_pcb)
- **G2 imx283-v4l2-driver**　2025-09-01，`c7dab0ac5716de5b8c7184b524b03e9357c06a13`。作者历史驱动和 imx283-overlay.dts；驱动源码 SPDX GPL-2.0。 [本地具体文件](<../../04-projects/imx283-v4l2-driver/imx283.c>) · [上游固定版本](https://github.com/will127534/imx283-v4l2-driver/blob/c7dab0ac5716de5b8c7184b524b03e9357c06a13/imx283.c)
- **G3 Kurokesu-imx283-jetson-driver**　2026-08-04，`12fb5684f7785c2c603935a60fb5c1dc6cdd06e2`。DTS L205–240，另见 nv_imx283.c 中控制、模式和 probe，GPL-2.0。 [本地具体文件](<../../04-projects/Kurokesu-imx283-jetson-driver/tegra234-p3767-camera-p3768-imx283-C.dts>) · [上游固定版本](https://github.com/Kurokesu/imx283-jetson-driver/blob/12fb5684f7785c2c603935a60fb5c1dc6cdd06e2/tegra234-p3767-camera-p3768-imx283-C.dts)
- **G4 cinepi-kurokesu**　2026-07-16，`29153a597e72db67bcb4127218155f568d343f18`。L380、635–647 附近，DNG 尺寸、标记及裁切。本文件 BSD-2-Clause，整仓 LICENSE 与 LICENSES 分别检查。 [本地具体文件](<../../04-projects/cinepi-kurokesu/app/camera/dng_encoder.cpp>) · [上游固定版本](https://github.com/Kurokesu/cinepi-kurokesu/blob/29153a597e72db67bcb4127218155f568d343f18/app/camera/dng_encoder.cpp)
- **G5 libcamera**　2026-11-12，`670581c2f85fed5b4596bc19275748a7b8316579`。gainCode、hideFramesModeSwitch，以及 src/ipa/rpi/{pisp,vc4}/data/imx283.json 两份调校。helper 为 BSD-2-Clause，调校按各文件和仓库说明。 [本地具体文件](<../../07-imaging/libcamera/src/ipa/rpi/cam_helper/cam_helper_imx283.cpp>) · [上游固定版本](https://github.com/raspberrypi/libcamera/blob/670581c2f85fed5b4596bc19275748a7b8316579/src/ipa/rpi/cam_helper/cam_helper_imx283.cpp)
- **G6 rpicam-apps**　2026-11-26，`fb3d23ffed8b4470485a8ebb4ed7d7e72196043e`。L117 起 RAW，L367–382 黑电平转换、L507–529 DNG IFD 样本位深和黑白电平。SPDX 见文件头。 [本地具体文件](<../../07-imaging/rpicam-apps/image/dng.cpp>) · [上游固定版本](https://github.com/raspberrypi/rpicam-apps/blob/fb3d23ffed8b4470485a8ebb4ed7d7e72196043e/image/dng.cpp)

## 实物报告、作者答复及样本线索

- OneInchEye #7，2024-01-27，v1.4, EQJ vs. CQJ, JLCPCB ordering。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/7) · [作者回复](https://github.com/will127534/OneInchEye/issues/7#issuecomment-1913339830)
- OneInchEye #22，2024-09-04，Issue of striped lines appearing in photos.。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/22) · [作者回复](https://github.com/will127534/OneInchEye/issues/22#issuecomment-2328019215)
- OneInchEye #34，2025-02-11，About the Tuning File。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/34) · [作者回复](https://github.com/will127534/OneInchEye/issues/34#issuecomment-2652571313)
- OneInchEye #35，2025-02-26，Actual max frame rate for each readout Mode。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/35) · [作者回复](https://github.com/will127534/OneInchEye/issues/35#issuecomment-2685972534)
- OneInchEye #43，2025-09-20，PCB Assembly。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/43) · [作者回复](https://github.com/will127534/OneInchEye/issues/43#issuecomment-3315131487)
- OneInchEye #44，2025-10-21，Replacement components for discontinued parts。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/44) · [作者回复](https://github.com/will127534/OneInchEye/issues/44#issuecomment-3430438063)
- OneInchEye #47，2026-03-23，IMX283 full well depth?。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/47)
- OneInchEye #48，2026-04-24，Power ON and OFF sequencing。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/48)
- OneInchEye #50，2026-10-22，purchase of a oneincheye。[问题及版本上下文](https://github.com/will127534/OneInchEye/issues/50) · [作者回复](https://github.com/will127534/OneInchEye/issues/50#issuecomment-6380601610)

按 IMX283、OneInchEye 查 raw.pixls.us 未定位到许可和后缀明确的对应样本；相机也可能以成品机型命名。论坛实物样本授权不清，保留入口。[RAW 样本库](https://raw.pixls.us/) · [实机样本讨论](https://forums.raspberrypi.com/viewtopic.php?p=2228848)

## 各候选机身卡口的法兰距依据

- **B38**　Fujifilm X-Pro1，Allurement of M Mount Adapter，17.7 mm。 [原始入口](https://www.fujifilm-x.com/global/stories/allurement-of-m-mount-adapter/) · 仅链接
- **B39**　Nikon FAQ 000056478，2026-10-27 更新，Z 16 mm，内径 55 mm。 [原始入口](https://nij.nikon.com/support/faq/products/article?articleNo=000056478) · [本地](<sources/Nikon-Z-mount.html>) · SHA-256 `2477caba339071d65e5f2ee1285e769a429f20419a9231f5c589ba80125d2873`
- **B40**　Canon EOS R White Paper，第 8 节图 7（PDF 10），RF 20 mm，含 EF 对照及卡榫示意。 [原始入口](https://downloads.canon.com/nw/camera/misc-pages/eos-r/pdf/canon_eos_r_white_paper.pdf) · [本地](<sources/Canon-EOS-R-white-paper.pdf>) · SHA-256 `3468d7b3e13c07707fa7c4e4cd749e8589ad77e05e719284b6917ecd4dbe5796`
- **B41**　L-Mount Alliance，Overview，法兰距 20 mm。 [原始入口](https://l-mount.com/en/overview-213) · 仅链接
- **B42**　Sony FS700，PDF 22 法兰距示意与原厂说明，E 18 mm。 [原始入口](https://pro.sony/s3/cms-static-content/file/40/1237490953840.pdf) · 仅链接
- **B43**　XIMEA ME-ADPT-MQ-M43-MOUNT，Specifications，19.25 mm，实物被动座。 [原始入口](https://www.ximea.com/accessories/lensadapters/mft-lens-mount-adapter) · [本地](<sources/Ximea-MFT-passive.html>) · SHA-256 `d6a46265bf49ca30c8f5559781044167c0825af8dd25a6edcadc75951fb35865`
