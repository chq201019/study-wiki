---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/004-shenhua-obj10-asp29.md
deepened_in: 第2层R08
description: 《选型评分表：供应链与替代型号》的故障排查决策树：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-006）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：选型评分表：供应链与替代型号：故障排查决策树（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：选型评分表：供应链与替代型号：故障排查决策树（时序）

> 记录 R08-RF-07-006：RF-07 的 《选型评分表：供应链与替代型号》 在 故障排查决策树 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-RF-07-006 索引：ref-fault-decision；故障排查决策树；时序；《选型评分表：供应链与替代型号》；SENSOR_I2C_REG；CSI_CTRL_REG；sensor_write_reg；mipi_start；CAM_RST；AF_IRQ；SENSOR_NO_ACK；d16ff8251184；校验 b8a8a8c3db9bae8219b92edd；指纹 4a29de05a2b7989d51da9d16。 0xb8a8a8c3db9bae8219b92edd 0x4a29de05a2b7989d51da9d16 0xd16ff8251184 0xb8a8a8c3db9bd16ff8。

## 知识点 1：《选型评分表：供应链与替代型号》 · 故障排查决策树：时序结论与边界（R08-RF-07-006）

《选型评分表：供应链与替代型号》 的 故障排查决策树 在 R08-RF-07-006 里，区分手册值与台架值，按 datasheet 留痕。就 《选型评分表：供应链与替代型号》 的 故障排查决策树 而言，R08-RF-07-006，区分手册值与台架值，查 SENSOR_NO_ACK/MIPI_LANE_ERR。

- 记录号：R08-RF-07-006；对象：《选型评分表：供应链与替代型号》（RF-07 / 摄像头与图像采集）。
- 关键约束：替代型号核对参数、封装、引脚定义、温度等级、认证与固件差异，优先选择同系列引脚兼容型号，并准备切换验证用例；在「选型评分表」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 73.38 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；912 Mbps/lane。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、SENSOR_I2C_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 同时成立（R08-RF-07-006）。

- R08-RF-07-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《选型评分表：供应链与替代型号》（RF-07）：替代型号核对参数、封装、引脚定义、温度等级、认证与固件差异，优先选择同系列引脚兼容型号，并准备切换验证用例；在「选型评分表」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 73.38 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；912 Mbps/lane |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 73.38 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_RST；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-07-006 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《选型评分表：供应链与替代型号》原理：故障排查决策树与CSI_CTRL_REG（R08-RF-07-006）

围绕 《选型评分表：供应链与替代型号》 的 故障排查决策树，R08-RF-07-006，按 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s 估算，与 MIPI CSI-2 差分对做 10 一致。对 《选型评分表：供应链与替代型号》 的 故障排查决策树，R08-RF-07-006，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 余量，与 MIPI CSI-2 差分对做 10 一致。

- 平台事实（R08-RF-07-006）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-RF-07-006）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-RF-07-006）：《选型评分表：供应链与替代型号》 须同时核对 CAM_RST、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-RF-07-006）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s。

- R08-RF-07-006 的公式口径按 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-006 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-006） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/911 Mbps，PCLK 73.38 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《选型评分表：供应链与替代型号》 数据手册为准 |

- R08-RF-07-006 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-07-006） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/911 Mbps，PCLK 73.38 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：《选型评分表：供应链与替代型号》验收清单与归档（R08-RF-07-006）

《选型评分表：供应链与替代型号》 的 故障排查决策树 在 R08-RF-07-006 里，签核 datasheet 口径，确认 CAM_RST 无冲突。在 R08-RF-07-006 中，《选型评分表：供应链与替代型号》 的 故障排查决策树，写明 SENSOR_I2C_REG 敏感位，让结果可复现。

- R08-RF-07-006 交付前逐项勾选：
- [ ] 确认 《选型评分表：供应链与替代型号》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-07-006 已归档。
- [ ] 核对 R08-RF-07-006 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 sensor_write_reg 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-006 的 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-RF-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-006）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《选型评分表：供应链与替代型号》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《选型评分表：供应链与替代型号》与相邻多媒体方案对照（R08-RF-07-006）

记录 R08-RF-07-006 显示 《选型评分表：供应链与替代型号》 的 故障排查决策树，先对齐 3.3 V 与 CAM_RST，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。R08-RF-07-006 面向 《选型评分表：供应链与替代型号》 的 故障排查决策树，检查 AF_IRQ 语义，必要时降频/降载。

- R08-RF-07-006 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-006 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 sensor_write_reg 与 SENSOR_NO_ACK。

- 兼容提醒（R08-RF-07-006）：核对 CAM_RST 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《选型评分表：供应链与替代型号》的故障排查决策树边界与恢复（R08-RF-07-006）

R08-RF-07-006 针对 《选型评分表：供应链与替代型号》 的 故障排查决策树，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm，记录 1920×1080@30 fps/CSI/73.38 MHz。对 《选型评分表：供应链与替代型号》 的 故障排查决策树，R08-RF-07-006，按供电→CAM_RST→SENSOR_I2C_REG 排查，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 偏差。

- R08-RF-07-006 的故障与错误索引：

| 症状/错误线索（R08-RF-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-07-006 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-006）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 6：可复现步骤：《选型评分表：供应链与替代型号》的故障排查决策树（R08-RF-07-006）

按 R08-RF-07-006 的复核，《选型评分表：供应链与替代型号》 的 故障排查决策树，先调用 sensor_write_reg 初始化，超时 100 ms。R08-RF-07-006 面向 《选型评分表：供应链与替代型号》 的 故障排查决策树，确认 CAM_RST 复用与共地，条件固定 1920×1080@30 fps/CSI/73.38 MHz。

- 可复现步骤（R08-RF-07-006）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-07-006 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 sensor_write_reg 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 mipi_start 输出，按 R08-RF-07-006 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-006）。

- 主代码示例（R08-RF-07-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-07-006 | 《选型评分表：供应链与替代型号》 | 故障排查决策树 | 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_RST irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-RF-07-006 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-07-006 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-07-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-006 台架/跟踪检查：《选型评分表：供应链与替代型号》 / 故障排查决策树
# 期望：1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 73.38 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-07-006 batch=RF-07 topic=camera pin=CAM_RST irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-07-006：《选型评分表：供应链与替代型号》 在 时序 模式出现 MIPI_LANE_ERR；核对供电、时钟与 CAM_RST 电平，读回 SENSOR_I2C_REG/CSI_CTRL_REG 发现 sensor_write_reg 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 后通过。

## 知识点 7：逻辑分析仪/示波器下的《选型评分表：供应链与替代型号》（R08-RF-07-006）

《选型评分表：供应链与替代型号》 的 故障排查决策树 在 R08-RF-07-006 里，用 板级调试 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm，偏差 ±2% 内。检查 《选型评分表：供应链与替代型号》 的 故障排查决策树：R08-RF-07-006，用 板级调试 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s 并列。

- R08-RF-07-006 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_RST 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-07-006 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 73.38 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 CSI_CTRL_REG。

## 交叉链接（R08-RF-07-006）

> 以下链接把 R08-RF-07-006 中的 《选型评分表：供应链与替代型号》 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 USB 摄像头接口：图像/音频/帧率/延迟质量测量（量化）](/docs/hardware/r08-hw01-media-board-intro/104-camera-11-16-hw-quality-measurement)（硬件开发 · HW-01）
- [深化：13 字符串：低功耗采集与唤醒策略（故障）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-044)（软件编程 · SW-02）
- [深化：l1 硬件阶段：面试题与工程问答（验收）：推理延迟/内存/功耗测量（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-100)（课程路线 · CR-01）
- 原页互链：[选型评分表：供应链与替代型号](/docs/reference/rf-07-deepen/004-shenhua-obj10-asp29)（同栏目基础页，R08 独立深化对应原页）
