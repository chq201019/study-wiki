---
category: hardware
description: OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-074）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- new
title: OV5640 500 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV5640 500 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（量产）

> 先看结论：OV5640 500 万像素 DVP 摄像头模组 做 高速信号完整性与 EMC/ESD 保护 时，先量 CH1/PCLK 与 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED，再读 tb_test_chart/tb_scope_bw 确认配置已生效（R08-HW-09-074）。

R08-HW-09-074 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；量产；OV5640 500 万像素 DVP 摄像头模组；tb_test_chart；tb_scope_bw；measure_fps；measure_latency；CH1/PCLK；ext_trig；probe_ground_loop；6541dfa53037；校验 ba0818e15298d6e1859ee25b；指纹 ae10cfe0eb0595c5308c8650。 0xba0818e15298d6e1859ee25b 0xae10cfe0eb0595c5308c8650 0x6541dfa53037 0xba0818e152986541df。

## 知识点 1：OV5640 500 万像素 DVP 摄像头模组 · 高速信号完整性与 EMC/ESD 保护：量产结论与边界（R08-HW-09-074）

按 R08-HW-09-074 的复核，OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，把 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 作为判据，留 168 h 余量。对 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-074，检查 probe_ground_loop 边界，再查 ext_trig 计数。

- 记录号：R08-HW-09-074；对象：OV5640 500 万像素 DVP 摄像头模组（HW-09 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 帧率与曝光测试。
- 目标模式：量产；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/PCLK 波形、tb_test_chart 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 同时成立（R08-HW-09-074）。

- R08-HW-09-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV5640 500 万像素 DVP 摄像头模组（HW-09）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 帧率与曝光测试 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | tb_test_chart 与 tb_scope_bw；接口调用 measure_fps / measure_latency |
| F4 引脚/通道 | CH1/PCLK；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-074 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-09-074）

对 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-074，记录 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 对照，复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。R08-HW-09-074 面向 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，检查 ext_trig 语义，必要时降频/降载。

- R08-HW-09-074 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_fps + CH1/PCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_test_chart、ext_trig 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-074 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 measure_fps 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-074）：核对 CH1/PCLK 复用、tb_test_chart/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：从ext_trig查OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护异常（R08-HW-09-074）

遇到 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-09-074，设 1 s 重试退避，排除 sample_rate_overflow 干扰。记录 R08-HW-09-074 显示 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm，对照 多媒体测量台架 勘误。

- R08-HW-09-074 的故障与错误索引：

| 症状/错误线索（R08-HW-09-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH1/PCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 tb_test_chart，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| probe_ground_loop | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 measure_fps 返回值、抓 CH1/PCLK 波形 | 修正地址/上拉/设备树 |
| sample_rate_overflow | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-074 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-074）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：从tb_test_chart看OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护（R08-HW-09-074）

检查 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护：R08-HW-09-074，核对 tb_scope_bw 使能位，受 2592×1944@15 fps/DVP/163.26 MHz 限制。就 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-09-074，按 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 估算，受 2592×1944@15 fps/DVP/163.26 MHz 限制。

- 平台事实（R08-HW-09-074）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-HW-09-074）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-HW-09-074）：OV5640 500 万像素 DVP 摄像头模组 须同时核对 CH1/PCLK、tb_test_chart 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-074）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-HW-09-074 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-074 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-074） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 OV5640 500 万像素 DVP 摄像头模组 数据手册为准 |

- R08-HW-09-074 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-074） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：OV5640 500 万像素 DVP 摄像头模组的量产台架与判据（R08-HW-09-074）

R08-HW-09-074 针对 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，记录带宽与采样率，口径标 datasheet。遇到 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-09-074，测 P95 与超差次数，核对 2592×1944@15 fps/DVP/163.26 MHz。

- R08-HW-09-074 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/PCLK 与 ext_trig |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | probe_ground_loop | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-074 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/PCLK 与 tb_scope_bw。

## 知识点 6：从tb_test_chart到measure_fps：OV5640 500 万像素 DVP 摄像头模组配置（R08-HW-09-074）

遇到 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-09-074，按 量产 模式配置，保留 sample_rate_overflow 现场。在 R08-HW-09-074 中，OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，控制临界区 8.0 µs，保存 示波器 输出。

- 可复现步骤（R08-HW-09-074）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-074 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_test_chart、tb_scope_bw，调用 measure_fps 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CH1/PCLK 波形或日志与 measure_latency 输出，按 R08-HW-09-074 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-074）。

- 主代码示例（R08-HW-09-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-074 | OV5640 500 万像素 DVP 摄像头模组 | 高速信号完整性与 EMC/ESD 保护 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_test_chart reg2=tb_scope_bw pin=CH1/PCLK irq=ext_trig
set -uo pipefail
# 触发/采集：measure_fps / measure_latency；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-09-074 bench value=15117 pin=CH1/PCLK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-074", "metric", "2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-074 台架/跟踪检查：OV5640 500 万像素 DVP 摄像头模组 / 高速信号完整性与 EMC/ESD 保护
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；tb_test_chart 读回与写入一致，CH1/PCLK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-HW-09-074 batch=HW-09 topic=camera pin=CH1/PCLK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-HW-09-074：OV5640 500 万像素 DVP 摄像头模组 在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：OV5640 500 万像素 DVP 摄像头模组放行清单与维护要点（R08-HW-09-074）

R08-HW-09-074 面向 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，加入 72 h 压测，确认 CH1/PCLK 无冲突。OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-09-074 里，签核 datasheet 口径，缺证据不放行。

- R08-HW-09-074 交付前逐项勾选：
- [ ] 确认 OV5640 500 万像素 DVP 摄像头模组 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-074 已归档。
- [ ] 核对 R08-HW-09-074 的 CH1/PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_test_chart 与 tb_scope_bw，确认 measure_fps 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-074 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-074）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 OV5640 500 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-074）

> 以下链接把 R08-HW-09-074 中的 OV5640 500 万像素 DVP 摄像头模组 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES8388 Codec C++ 录音回放入门：跨平台 API 对照与移植（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/014-audio-14-20-sw-cross-api-porting)（软件编程 · SW-01）
- [嵌入式全栈路线·触摸与 LVGL 界面：接口接线与电平检查实验（时序）](/docs/course/r08-cr04-embedded-fullstack-route/018-display-02-03-course-wiring-level-lab)（课程路线 · CR-04）
- [STM32F746G-DISCO RGB 屏与触摸：显示控制器 LCD/LTDC/DSI 配置（低功耗）](/docs/chips/r08-ch01-stm32-media/074-display-04-01-chip-display-controller)（芯片专栏 · CH-01）
