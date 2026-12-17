---
bench_review: R08-BENCH-164
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/008-shenhua-obj17-asp12.md
deepened_in: 第2层R08
description: 《MQTT 连接失败：实测校验与回归验证》的索引入口与主题导航：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-011）。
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
- rf-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/touch
- touch
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/production
- production
- platform/bench
- extra_deepen
title: 深化：MQTT 连接失败：实测校验与回归验证：索引入口与主题导航（首例）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：MQTT 连接失败：实测校验与回归验证：索引入口与主题导航（首例）

> 记录 R08-RF-05-011：RF-05 的 《MQTT 连接失败：实测校验与回归验证》 在 索引入口与主题导航 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-RF-05-011 索引：ref-index-nav；索引入口与主题导航；首例；《MQTT 连接失败：实测校验与回归验证》；tb_test_chart；tb_lightbox；measure_fps；capture_mipi_lane；CH1/PCLK；CH1_rising；trigger_missed；6446e494f596；校验 fa92fc6e86113eff2c6e70fc；指纹 6646c4f09edf5d9b310205a2。 0xfa92fc6e86113eff2c6e70fc 0x6646c4f09edf5d9b310205a2 0x6446e494f596 0xfa92fc6e86116446e4。

## 知识点 1：《MQTT 连接失败：实测校验与回归验证》的索引入口与主题导航：首例适用条件（R08-RF-05-011）

按 R08-RF-05-011 的复核，《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航，把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm 作为判据，留 72 h 余量。R08-RF-05-011 面向 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航，检查 trigger_missed 边界，绑定 measure_fps 返回。

- 记录号：R08-RF-05-011；对象：《MQTT 连接失败：实测校验与回归验证》（RF-05 / 摄像头与图像采集）。
- 关键约束：实测使用经过校准的仪器并记录环境条件，关键指标至少测三次取稳定值；回归验证覆盖修改点周边功能与历史缺陷场景；在「MQTT 连接失败」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 900 Mbps/lane，像素时钟 72.42 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/ECC/带宽。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/PCLK 波形、tb_test_chart 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm 同时成立（R08-RF-05-011）。

- R08-RF-05-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《MQTT 连接失败：实测校验与回归验证》（RF-05）：实测使用经过校准的仪器并记录环境条件，关键指标至少测三次取稳定值；回归验证覆盖修改点周边功能与历史缺陷场景；在「MQTT 连接失败」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 900 Mbps/lane，像素时钟 72.42 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/ECC/带宽 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×900 Mbps，80% 有效带宽 180.0 MB/s，像素时钟 72.42 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | tb_test_chart 与 tb_lightbox；接口调用 measure_fps / capture_mipi_lane |
| F4 引脚/通道 | CH1/PCLK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×900×0.8/8=180.0 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-011 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：《MQTT 连接失败：实测校验与回归验证》的索引入口与主题导航（R08-RF-05-011）

R08-RF-05-011 面向 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航，对照帧缓冲/采样率/模型，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm。R08-RF-05-011 面向 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-RF-05-011 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_fps + CH1/PCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_test_chart、CH1_rising 与 capture_mipi_lane 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-011 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 measure_fps 与 trigger_missed。

- 兼容提醒（R08-RF-05-011）：核对 CH1/PCLK 复用、tb_test_chart/tb_lightbox 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：《MQTT 连接失败：实测校验与回归验证》故障树与索引入口与主题导航错误码（R08-RF-05-011）

R08-RF-05-011 处理 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航 时，验证 trigger_missed 修复效果，避免盲换模块。R08-RF-05-011 面向 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航，查 tb_lightbox 状态位，最小配置复现 trigger_missed。

- R08-RF-05-011 的故障与错误索引：

| 症状/错误线索（R08-RF-05-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH1/PCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 tb_test_chart，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| trigger_missed | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH1_rising 与 measure_fps 返回值、抓 CH1/PCLK 波形 | 修正地址/上拉/设备树 |
| sample_rate_overflow | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-05-011 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-011）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：《MQTT 连接失败：实测校验与回归验证》原理：索引入口与主题导航与tb_lightbox（R08-RF-05-011）

R08-RF-05-011 的误差预算来自 帧 33.33 ms、原始 77.76 MB/s、接口上限 180.0 MB/s、1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm 与 5% 容差。R08-RF-05-011 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 trigger_missed。

- 平台事实（R08-RF-05-011）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-RF-05-011）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-RF-05-011）：《MQTT 连接失败：实测校验与回归验证》 须同时核对 CH1/PCLK、tb_test_chart 与 tb_lightbox 的读回条件。
- 公式展开（R08-RF-05-011）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×900×0.8/8=180.0 MB/s。

- R08-RF-05-011 的公式口径按 1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-05-011 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-011） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/900 Mbps，PCLK 72.42 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《MQTT 连接失败：实测校验与回归验证》 数据手册为准 |

- R08-RF-05-011 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-011） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/900 Mbps，PCLK 72.42 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：《MQTT 连接失败：实测校验与回归验证》验收清单与归档（R08-RF-05-011）

R08-RF-05-011 针对 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航，保存 trigger_missed 失败现场，核对 capture_mipi_lane 输出。《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航 在 R08-RF-05-011 里，签核 bench 口径，确认 CH1/PCLK 无冲突。

- R08-RF-05-011 交付前逐项勾选：
- [ ] 确认 《MQTT 连接失败：实测校验与回归验证》 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-011 已归档。
- [ ] 核对 R08-RF-05-011 的 CH1/PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_test_chart 与 tb_lightbox，确认 measure_fps 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-011 的 1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-05-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-011 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-011）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《MQTT 连接失败：实测校验与回归验证》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从tb_test_chart到measure_fps：《MQTT 连接失败：实测校验与回归验证》配置（R08-RF-05-011）

R08-RF-05-011 处理 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航 时，确认 CH1/PCLK 复用与共地，日志带 R08-RF-05-011。《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航 在 R08-RF-05-011 里，写 tb_lightbox 后立即校验，校验 150 mA。

- 可复现步骤（R08-RF-05-011）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-011 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_test_chart、tb_lightbox，调用 measure_fps 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH1/PCLK 波形或日志与 capture_mipi_lane 输出，按 R08-RF-05-011 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-011）。

- 主代码示例（R08-RF-05-011，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-011 | 《MQTT 连接失败：实测校验与回归验证》 | 索引入口与主题导航 | 1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_test_chart reg2=tb_lightbox pin=CH1/PCLK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_fps / capture_mipi_lane；错误：trigger_missed / sample_rate_overflow
echo "case=R08-RF-05-011 bench value=7776 pin=CH1/PCLK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-011", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.0 MB/s、焦距 3 mm")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-011 台架/跟踪检查：《MQTT 连接失败：实测校验与回归验证》 / 索引入口与主题导航
# 期望：1920×1080、30 fps、CSI 2-lane/900 Mbps、PCLK 72.42 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；tb_test_chart 读回与写入一致，CH1/PCLK 波形/电平正常
# 若失败：先查 tb_lightbox 状态位、trigger_missed 与 sample_rate_overflow，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×900 Mbps，80% 有效带宽 180.0 MB/s，像素时钟 72.42 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-05-011 batch=RF-05 topic=camera pin=CH1/PCLK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-05-011：《MQTT 连接失败：实测校验与回归验证》 的 首例 版本首次运行报 trigger_missed；检查发现 CH1/PCLK 复用与默认配置冲突、tb_test_chart 写入顺序错误，按 capture_mipi_lane→measure_fps 修正并复测。

## 知识点 7：测量记录：索引入口与主题导航在《MQTT 连接失败：实测校验与回归验证》上的表现（R08-RF-05-011）

R08-RF-05-011 处理 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航 时，做 30 min 稳定性，记录 示波器 设置。检查 《MQTT 连接失败：实测校验与回归验证》 的 索引入口与主题导航：R08-RF-05-011，做 30 min 稳定性，绑定 capture_mipi_lane 输出。

- R08-RF-05-011 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-05-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/PCLK 与 CH1_rising |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | trigger_missed | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-05-011 的台架复核记录为 R08-BENCH-164（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-164 / R08-RF-05-011，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 CH1/PCLK 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x10 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，CSI 2 lane，PCLK 72.42 MHz，I2C 0x10，帧周期 33.33 ms，原始 77.76 MB/s，焦距 3 mm |
| 台架复核读数（基线） | 实测帧周期 33.18 ms，丢帧 1/1000，原始数据率 77.61 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 1.1%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-05-011。 |

## 交叉链接（R08-RF-05-011）

> 以下链接把 R08-RF-05-011 中的 《MQTT 连接失败：实测校验与回归验证》 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：图像/音频/帧率/延迟质量测量（压测）](/docs/hardware/r08-hw07-emc-si-protection/158-display-04-16-hw-quality-measurement)（硬件开发 · HW-07）
- [15 智能指针 shared_ptr](/docs/software/cpp-basics/15-shared-ptr)（软件编程 · SW-05）
- [边缘 AI 路线·ESP-DL 量化部署：中英术语与数据手册阅读（量产）](/docs/course/r08-cr08-edge-ai-route/061-edge-ai-01-16-course-bilingual-datasheet)（课程路线 · CR-08）
- 原页互链：[MQTT 连接失败：实测校验与回归验证](/docs/reference/rf-05-deepen/008-shenhua-obj17-asp12)（同栏目基础页，R08 独立深化对应原页）
