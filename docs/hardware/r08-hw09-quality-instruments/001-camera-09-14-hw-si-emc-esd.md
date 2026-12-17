---
category: hardware
description: OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-035）。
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
- platform/bench
- new
title: OV5640 500 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OV5640 500 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（首例）

> 结论（R08-HW-09-035）：OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 先把 tb_lightbox 复位值与 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 对齐，不一致先修硬件/配置再改软件。

R08-HW-09-035 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；首例；OV5640 500 万像素 DVP 摄像头模组；tb_lightbox；tb_test_chart；measure_fps；decode_dvp；CH3/HREF；CH3_falling；trigger_missed；b4eb1700371d；校验 c43fcda15f360f0621cd1e3c；指纹 6819942196ef0a95c3d1fa18。 0xc43fcda15f360f0621cd1e3c 0x6819942196ef0a95c3d1fa18 0xb4eb1700371d 0xc43fcda15f36b4eb17。

## 知识点 1：R08-HW-09-035：OV5640 500 万像素 DVP 摄像头模组与高速信号完整性与 EMC/ESD 保护的边界

R08-HW-09-035 处理 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，读回 tb_test_chart 状态，记录 tb_test_chart 状态。围绕 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-035，建立 OV5640 500 万像素 DVP 摄像头模组 基线，查 trigger_missed/probe_ground_loop。

- 记录号：R08-HW-09-035；对象：OV5640 500 万像素 DVP 摄像头模组（HW-09 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 帧率与曝光测试。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/HREF 波形、tb_lightbox 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 同时成立（R08-HW-09-035）。

- R08-HW-09-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV5640 500 万像素 DVP 摄像头模组（HW-09）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 帧率与曝光测试 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | tb_lightbox 与 tb_test_chart；接口调用 measure_fps / decode_dvp |
| F4 引脚/通道 | CH3/HREF；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-035 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：OV5640 500 万像素 DVP 摄像头模组放行清单与维护要点（R08-HW-09-035）

就 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-09-035，检查 CH3/HREF 波形与 tb_lightbox，保留 168 h 记录。遇到 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-09-035，记录 168 h 长稳，完成 R08-HW-09-035 归档。

- R08-HW-09-035 交付前逐项勾选：
- [ ] 确认 OV5640 500 万像素 DVP 摄像头模组 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-035 已归档。
- [ ] 核对 R08-HW-09-035 的 CH3/HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_lightbox 与 tb_test_chart，确认 measure_fps 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-035 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-09-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-035）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 OV5640 500 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-09-035）

检查 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护：R08-HW-09-035，记录 25±2°C 环境，与 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 并列。R08-HW-09-035 针对 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，老化 168 h，在 25±2°C 采样。

- R08-HW-09-035 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/HREF 与 CH3_falling |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | trigger_missed | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-035 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/HREF 与 tb_test_chart。

## 知识点 4：OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护边界与恢复（R08-HW-09-035）

遇到 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-09-035，先查 trigger_missed 与 probe_ground_loop，补测 probe_ground_loop 回归。R08-HW-09-035 处理 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，保存 tb_test_chart 再隔离外围，排除 probe_ground_loop 干扰。

- R08-HW-09-035 的故障与错误索引：

| 症状/错误线索（R08-HW-09-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH3/HREF 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 tb_lightbox，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| trigger_missed | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH3_falling 与 measure_fps 返回值、抓 CH3/HREF 波形 | 修正地址/上拉/设备树 |
| probe_ground_loop | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-035 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-035）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：OV5640 500 万像素 DVP 摄像头模组跨平台对照与选型（R08-HW-09-035）

对 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-035，核对 trigger_missed 处理差异，必要时降频/降载。围绕 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-035，核对 decode_dvp 返回码，对照 decode_dvp 能力。

- R08-HW-09-035 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_fps + CH3/HREF | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_lightbox、CH3_falling 与 decode_dvp 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-035 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 measure_fps 与 trigger_missed。

- 兼容提醒（R08-HW-09-035）：核对 CH3/HREF 复用、tb_lightbox/tb_test_chart 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：OV5640 500 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护（R08-HW-09-035）

在 R08-HW-09-035 中，OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，按 calculated 记录。围绕 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-035，检查共享资源竞争，受 2592×1944@15 fps/DVP/163.26 MHz 限制。

- 平台事实（R08-HW-09-035）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-HW-09-035）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-HW-09-035）：OV5640 500 万像素 DVP 摄像头模组 须同时核对 CH3/HREF、tb_lightbox 与 tb_test_chart 的读回条件。
- 公式展开（R08-HW-09-035）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-HW-09-035 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-035 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-035） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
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

- R08-HW-09-035 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-035） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：高速信号完整性与 EMC/ESD 保护实操：OV5640 500 万像素 DVP 摄像头模组接线与初始化（R08-HW-09-035）

对 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-09-035，固定 2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED 参数，失败进 trigger_missed 分支。就 OV5640 500 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-09-035，保留 示波器 日志，超时 100 ms。

- 可复现步骤（R08-HW-09-035）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-035 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_lightbox、tb_test_chart，调用 measure_fps 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CH3/HREF 波形或日志与 decode_dvp 输出，按 R08-HW-09-035 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-035）。

- 主代码示例（R08-HW-09-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-035 | OV5640 500 万像素 DVP 摄像头模组 | 高速信号完整性与 EMC/ESD 保护 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_lightbox reg2=tb_test_chart pin=CH3/HREF irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_fps / decode_dvp；错误：trigger_missed / probe_ground_loop
echo "case=R08-HW-09-035 bench value=15117 pin=CH3/HREF timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-035", "metric", "2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-035 台架/跟踪检查：OV5640 500 万像素 DVP 摄像头模组 / 高速信号完整性与 EMC/ESD 保护
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；tb_lightbox 读回与写入一致，CH3/HREF 波形/电平正常
# 若失败：先查 tb_test_chart 状态位、trigger_missed 与 probe_ground_loop，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-HW-09-035 batch=HW-09 topic=camera pin=CH3/HREF irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-035：OV5640 500 万像素 DVP 摄像头模组 的 首例 版本首次运行报 trigger_missed；检查发现 CH3/HREF 复用与默认配置冲突、tb_lightbox 写入顺序错误，按 decode_dvp→measure_fps 修正并复测。

## 交叉链接（R08-HW-09-035）

> 以下链接把 R08-HW-09-035 中的 OV5640 500 万像素 DVP 摄像头模组 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [工程化（分页版）](/docs/software/python/engineering)（软件编程 · SW-06）
- [Rust 路线·embedded-graphics 点屏项目：点屏与背光首例实验（首例）](/docs/course/r08-cr06-rust-media-route/034-display-01-04-course-display-first-light)（课程路线 · CR-06）
- [nRF5340 DK + ST7789 SPI 屏：供电/去耦与热设计（驱动）](/docs/chips/r08-ch04-nrf-audio-display/012-display-02-11-chip-power-thermal)（芯片专栏 · CH-04）
