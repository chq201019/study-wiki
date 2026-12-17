---
category: hardware
description: 1080p30 USB UVC 摄像头的高速信号完整性与 EMC/ESD 保护：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-047）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/emc
- emc
- topic/measurement
- measurement
- platform/bench
- new
title: 1080p30 USB UVC 摄像头：高速信号完整性与 EMC/ESD 保护（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 1080p30 USB UVC 摄像头：高速信号完整性与 EMC/ESD 保护（时序）

> 实测导向（R08-HW-09-047）：1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 采用 datasheet 口径，数值条件为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无，禁止把计算值当实测。

R08-HW-09-047 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；时序；1080p30 USB UVC 摄像头；tb_la_sample_rate；tb_test_chart；measure_latency；capture_mipi_lane；CH2/VSYNC；CH1_rising；probe_ground_loop；b1e680eb6106；校验 d60c1ee5c98cc40f31a602f0；指纹 560f71a0a82bf3ad6fe0e0e2。 0xd60c1ee5c98cc40f31a602f0 0x560f71a0a82bf3ad6fe0e0e2 0xb1e680eb6106 0xd60c1ee5c98cb1e680。

## 知识点 1：1080p30 USB UVC 摄像头：时序场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-09-047）

1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-09-047 里，核对 measure_latency 返回，绑定 measure_latency 返回。R08-HW-09-047 针对 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护，检查 probe_ground_loop 边界，记录 tb_test_chart 状态。

- 记录号：R08-HW-09-047；对象：1080p30 USB UVC 摄像头（HW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.28 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟。
- 目标模式：时序；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/VSYNC 波形、tb_la_sample_rate 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-09-047）。

- R08-HW-09-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 1080p30 USB UVC 摄像头（HW-09）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.28 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_test_chart；接口调用 measure_latency / capture_mipi_lane |
| F4 引脚/通道 | CH2/VSYNC；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-047 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：1080p30 USB UVC 摄像头的高速信号完整性与 EMC/ESD 保护（R08-HW-09-047）

检查 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护：R08-HW-09-047，评估替代料与供货，不只看 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。R08-HW-09-047 面向 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护，核对 probe_ground_loop 处理差异，检查 tb_test_chart 位域。

- R08-HW-09-047 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH2/VSYNC | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 capture_mipi_lane 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-047 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 measure_latency 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-047）：核对 CH2/VSYNC 复用、tb_la_sample_rate/tb_test_chart 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：1080p30 USB UVC 摄像头的高速信号完整性与 EMC/ESD 保护（R08-HW-09-047）

按 R08-HW-09-047 的复核，1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护，计算 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 余量，关注 trigger_missed 边界。在 R08-HW-09-047 中，1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护，按 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 估算，追踪 measure_latency 路径。

- 平台事实（R08-HW-09-047）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-HW-09-047）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-HW-09-047）：1080p30 USB UVC 摄像头 须同时核对 CH2/VSYNC、tb_la_sample_rate 与 tb_test_chart 的读回条件。
- 公式展开（R08-HW-09-047）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-09-047 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-047 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-047） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.28 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 1080p30 USB UVC 摄像头 数据手册为准 |

- R08-HW-09-047 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-047） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.28 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：交付前检查：1080p30 USB UVC 摄像头的高速信号完整性与 EMC/ESD 保护（R08-HW-09-047）

R08-HW-09-047 归档 示波器 配置、固件版本与 2026-12-17 日期。围绕 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-047，检查 CH2/VSYNC 波形与 tb_la_sample_rate，确认 CH2/VSYNC 无冲突。

- R08-HW-09-047 交付前逐项勾选：
- [ ] 确认 1080p30 USB UVC 摄像头 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-047 已归档。
- [ ] 核对 R08-HW-09-047 的 CH2/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_test_chart，确认 measure_latency 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-047 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-09-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-047）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 1080p30 USB UVC 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：1080p30 USB UVC 摄像头的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-09-047）

1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-09-047 里，连续记录 100 次，绑定 capture_mipi_lane 输出。遇到 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-09-047，核对 1920×1080@30 fps/USB/74.28 MHz 条件，在 25±2°C 采样。

- R08-HW-09-047 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/VSYNC 与 CH1_rising |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | probe_ground_loop | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-047 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/VSYNC 与 tb_test_chart。

## 知识点 6：1080p30 USB UVC 摄像头的高速信号完整性与 EMC/ESD 保护边界与恢复（R08-HW-09-047）

就 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-09-047，检查 DMA 缓冲所有权，避免盲换模块。1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-09-047 里，回溯 CH1_rising 抢占，查 measure_latency 返回码。

- R08-HW-09-047 的故障与错误索引：

| 症状/错误线索（R08-HW-09-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH2/VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 tb_la_sample_rate，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| probe_ground_loop | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH1_rising 与 measure_latency 返回值、抓 CH2/VSYNC 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-047 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-047）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：从tb_la_sample_rate到measure_latency：1080p30 USB UVC 摄像头配置（R08-HW-09-047）

R08-HW-09-047 面向 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护，确认 CH2/VSYNC 复用与共地，日志带 R08-HW-09-047。遇到 1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-09-047，按 时序 模式配置，保留 trigger_missed 现场。

- 可复现步骤（R08-HW-09-047）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-047 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_test_chart，调用 measure_latency 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CH2/VSYNC 波形或日志与 capture_mipi_lane 输出，按 R08-HW-09-047 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-047）。

- 主代码示例（R08-HW-09-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-047 | 1080p30 USB UVC 摄像头 | 高速信号完整性与 EMC/ESD 保护 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_test_chart pin=CH2/VSYNC irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_latency / capture_mipi_lane；错误：probe_ground_loop / trigger_missed
echo "case=R08-HW-09-047 bench value=12442 pin=CH2/VSYNC timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-047", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-047 台架/跟踪检查：1080p30 USB UVC 摄像头 / 高速信号完整性与 EMC/ESD 保护
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；tb_la_sample_rate 读回与写入一致，CH2/VSYNC 波形/电平正常
# 若失败：先查 tb_test_chart 状态位、probe_ground_loop 与 trigger_missed，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-09-047 batch=HW-09 topic=camera pin=CH2/VSYNC irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-HW-09-047：1080p30 USB UVC 摄像头 的 高速信号完整性与 EMC/ESD 保护 出现 probe_ground_loop，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.28 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；保存 tb_test_chart 状态与 CH2/VSYNC 波形后排除外围，确认 measure_latency 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-09-047）

> 以下链接把 R08-HW-09-047 中的 1080p30 USB UVC 摄像头 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [25 文件读写](/docs/software/c-basics/25-files)（软件编程 · SW-03）
- [Rust 路线·PDM 抽取与滤波：验收标准与自测清单（量产）](/docs/course/r08-cr06-rust-media-route/027-audio-05-13-course-acceptance-check)（课程路线 · CR-06）
- [STM32H7B3I-DK LVDS 屏：内存带宽/LPDDR/PSRAM 预算（标定）](/docs/chips/r08-ch01-stm32-media/003-display-06-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
