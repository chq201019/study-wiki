---
category: reference
description: DVP PCLK/VSYNC/HREF 时序阅读表的摄像头分辨率/接口/带宽表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-032）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- platform/bench
- new
title: DVP PCLK/VSYNC/HREF 时序阅读表：摄像头分辨率/接口/带宽表（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DVP PCLK/VSYNC/HREF 时序阅读表：摄像头分辨率/接口/带宽表（移植）

> 核心结论：DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表 必须同时核对 CH3/HREF 波形、tb_scope_bw 读回与 tb_test_chart 状态（R08-RF-07-032），缺一不可。

R08-RF-07-032 索引：ref-camera-bandwidth-table；摄像头分辨率/接口/带宽表；移植；DVP PCLK/VSYNC/HREF 时序阅读表；tb_scope_bw；tb_test_chart；measure_latency；capture_mipi_lane；CH3/HREF；ext_trig；trigger_missed；dfe1a9f97b2b；校验 bf9d2f8d700006cdce0f834a；指纹 8537a76a59ce361f9e40963a。 0xbf9d2f8d700006cdce0f834a 0x8537a76a59ce361f9e40963a 0xdfe1a9f97b2b 0xbf9d2f8d7000dfe1a9。

## 知识点 1：DVP PCLK/VSYNC/HREF 时序阅读表的摄像头分辨率/接口/带宽表：移植适用条件（R08-RF-07-032）

记录 R08-RF-07-032 显示 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表，区分手册值与台架值，判据是 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。R08-RF-07-032 处理 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表 时，核对 measure_latency 返回，按 datasheet 留痕。

- 记录号：R08-RF-07-032；对象：DVP PCLK/VSYNC/HREF 时序阅读表（RF-07 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；行/帧/消隐。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/HREF 波形、tb_scope_bw 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-RF-07-032）。

- R08-RF-07-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DVP PCLK/VSYNC/HREF 时序阅读表（RF-07）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；行/帧/消隐 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | tb_scope_bw 与 tb_test_chart；接口调用 measure_latency / capture_mipi_lane |
| F4 引脚/通道 | CH3/HREF；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-032 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DVP PCLK/VSYNC/HREF 时序阅读表的移植台架与判据（R08-RF-07-032）

在 R08-RF-07-032 中，DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表，对比前后 tb_scope_bw 读回，绑定 capture_mipi_lane 输出。R08-RF-07-032 处理 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表 时，做 30 min 稳定性，记录 示波器 设置。

- R08-RF-07-032 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/HREF 与 ext_trig |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | trigger_missed | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-07-032 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/HREF 与 tb_test_chart。

## 知识点 3：摄像头分辨率/接口/带宽表最终检查：DVP PCLK/VSYNC/HREF 时序阅读表（R08-RF-07-032）

R08-RF-07-032 建立月度回归，覆盖 trigger_missed、probe_ground_loop 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。R08-RF-07-032 交接材料含接线图、CH3/HREF 复用冲突与 tb_scope_bw 敏感位。

- R08-RF-07-032 交付前逐项勾选：
- [ ] 确认 DVP PCLK/VSYNC/HREF 时序阅读表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-032 已归档。
- [ ] 核对 R08-RF-07-032 的 CH3/HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_test_chart，确认 measure_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-032 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-032）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 DVP PCLK/VSYNC/HREF 时序阅读表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：DVP PCLK/VSYNC/HREF 时序阅读表跨平台对照与选型（R08-RF-07-032）

遇到 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表 时，R08-RF-07-032，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。记录 R08-RF-07-032 显示 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表，比较 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与功耗，核对 measure_latency 语义。

- R08-RF-07-032 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH3/HREF | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 capture_mipi_lane 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-032 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 measure_latency 与 trigger_missed。

- 兼容提醒（R08-RF-07-032）：核对 CH3/HREF 复用、tb_scope_bw/tb_test_chart 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：从tb_scope_bw看DVP PCLK/VSYNC/HREF 时序阅读表的摄像头分辨率/接口/带宽表（R08-RF-07-032）

R08-RF-07-032 处理 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表 时，画 measure_latency→capture_mipi_lane 时序，对照 多媒体测量台架 手册。按 R08-RF-07-032 的复核，DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表，映射到帧/样本/张量，与 MIPI CSI-2 测量用高速示波 一致。

- 平台事实（R08-RF-07-032）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-RF-07-032）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-RF-07-032）：DVP PCLK/VSYNC/HREF 时序阅读表 须同时核对 CH3/HREF、tb_scope_bw 与 tb_test_chart 的读回条件。
- 公式展开（R08-RF-07-032）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-RF-07-032 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-032 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-032） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 DVP PCLK/VSYNC/HREF 时序阅读表 数据手册为准 |

- R08-RF-07-032 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-032） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：DVP PCLK/VSYNC/HREF 时序阅读表接线、配置与代码（R08-RF-07-032）

检查 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表：R08-RF-07-032，先跑最小 capture_mipi_lane 用例，超时 100 ms。检查 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表：R08-RF-07-032，按 1600×1200@15 fps/DVP/62.21 MHz 写 tb_scope_bw，条件固定 1600×1200@15 fps/DVP/62.21 MHz。

- 可复现步骤（R08-RF-07-032）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-032 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_test_chart，调用 measure_latency 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CH3/HREF 波形或日志与 capture_mipi_lane 输出，按 R08-RF-07-032 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-032）。

- 主代码示例（R08-RF-07-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-032 | DVP PCLK/VSYNC/HREF 时序阅读表 | 摄像头分辨率/接口/带宽表 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_test_chart pin=CH3/HREF irq=ext_trig
set -uo pipefail
# 触发/采集：measure_latency / capture_mipi_lane；错误：trigger_missed / probe_ground_loop
echo "case=R08-RF-07-032 bench value=5760 pin=CH3/HREF timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-032", "metric", "1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-032 台架/跟踪检查：DVP PCLK/VSYNC/HREF 时序阅读表 / 摄像头分辨率/接口/带宽表
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；tb_scope_bw 读回与写入一致，CH3/HREF 波形/电平正常
# 若失败：先查 tb_test_chart 状态位、trigger_missed 与 probe_ground_loop，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-RF-07-032 batch=RF-07 topic=camera pin=CH3/HREF irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-07-032：DVP PCLK/VSYNC/HREF 时序阅读表 的 移植 版本首次运行报 trigger_missed；检查发现 CH3/HREF 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 capture_mipi_lane→measure_latency 修正并复测。

## 知识点 7：DVP PCLK/VSYNC/HREF 时序阅读表：故障定位与保护动作（R08-RF-07-032）

R08-RF-07-032 针对 DVP PCLK/VSYNC/HREF 时序阅读表 的 摄像头分辨率/接口/带宽表，回溯 ext_trig 抢占，确认 3.3 V 稳定。R08-RF-07-032 的排查链：3.3 V→CH3/HREF→tb_scope_bw→ext_trig→1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。

- R08-RF-07-032 的故障与错误索引：

| 症状/错误线索（R08-RF-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH3/HREF 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 tb_scope_bw，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| trigger_missed | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 measure_latency 返回值、抓 CH3/HREF 波形 | 修正地址/上拉/设备树 |
| probe_ground_loop | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-07-032 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-032）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R08-RF-07-032）

> 以下链接把 R08-RF-07-032 中的 DVP PCLK/VSYNC/HREF 时序阅读表 与 摄像头分辨率/接口/带宽表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC9A01 1.28 英寸圆形 SPI TFT：故障根因与复位恢复](/docs/hardware/r08-hw02-display-interfaces/183-display-06-18-hw-fault-rootcause)（硬件开发 · HW-02）
- [ST7789 触摸屏 LVGL 触摸校准：错误码/日志与故障定位（首例）](/docs/software/r08-sw03-display-driver-graphics/149-display-10-19-sw-error-code-debug)（软件编程 · SW-03）
- [Linux 路线·LVDS 与背光设备树：显示/音频/摄像头/AI 术语与概念（低功耗）](/docs/course/r08-cr07-linux-driver-route/007-display-02-02-course-concepts-terms)（课程路线 · CR-07）
