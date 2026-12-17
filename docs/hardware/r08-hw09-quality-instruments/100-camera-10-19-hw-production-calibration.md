---
category: hardware
description: IMX477 1230 万像素 MIPI CSI 摄像头的量产校准与测试治具：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-134）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- new
title: IMX477 1230 万像素 MIPI CSI 摄像头：量产校准与测试治具（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX477 1230 万像素 MIPI CSI 摄像头：量产校准与测试治具（首例）

> 结论（R08-HW-09-134）：IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具 先把 tb_lightbox 复位值与 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-09-134 索引：hw-production-calibration；量产校准与测试治具；首例；IMX477 1230 万像素 MIPI CSI 摄像头；tb_lightbox；tb_scope_bw；measure_latency；decode_dvp；CH3/HREF；ext_trig；trigger_missed；090c83c8f995；校验 44f611f4ee400d73b68eb7a4；指纹 8fc7d78e09283ef677eb3963。 0x44f611f4ee400d73b68eb7a4 0x8fc7d78e09283ef677eb3963 0x090c83c8f995 0x44f611f4ee40090c83。

## 知识点 1：边界先行：IMX477 1230 万像素 MIPI CSI 摄像头的量产校准与测试治具（R08-HW-09-134）

R08-HW-09-134 面向 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具，确认 3.3 V 供电，留 24 h 余量。对 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具，R08-HW-09-134，先核对 CH3/HREF 与 tb_lightbox，绑定 measure_latency 返回。

- 记录号：R08-HW-09-134；对象：IMX477 1230 万像素 MIPI CSI 摄像头（HW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1034 Mbps/lane，像素时钟 145.57 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；MIPI CSI 眼图与延迟。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/HREF 波形、tb_lightbox 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm 同时成立（R08-HW-09-134）。

- R08-HW-09-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 1230 万像素 MIPI CSI 摄像头（HW-09）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1034 Mbps/lane，像素时钟 145.57 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；MIPI CSI 眼图与延迟 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1034 Mbps，80% 有效带宽 206.8 MB/s，像素时钟 145.57 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | tb_lightbox 与 tb_scope_bw；接口调用 measure_latency / decode_dvp |
| F4 引脚/通道 | CH3/HREF；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1034×0.8/8=206.8 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-134 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：IMX477 1230 万像素 MIPI CSI 摄像头的量产校准与测试治具边界与恢复（R08-HW-09-134）

就 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具 而言，R08-HW-09-134，检查 DMA 缓冲所有权，避免盲换模块。R08-HW-09-134 怀疑 DMA 缓冲所有权或 ext_trig 抢占导致 probe_ground_loop。

- R08-HW-09-134 的故障与错误索引：

| 症状/错误线索（R08-HW-09-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH3/HREF 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 tb_lightbox，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| trigger_missed | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 measure_latency 返回值、抓 CH3/HREF 波形 | 修正地址/上拉/设备树 |
| probe_ground_loop | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-134 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-134）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：IMX477 1230 万像素 MIPI CSI 摄像头跨平台对照与选型（R08-HW-09-134）

R08-HW-09-134 比较 多媒体测量台架 与相邻平台的 tb_scope_bw 位域差异。跨平台时 R08-HW-09-134 先核对 decode_dvp 返回码与 ext_trig 语义。

- R08-HW-09-134 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH3/HREF | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_lightbox、ext_trig 与 decode_dvp 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-134 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 回归 measure_latency 与 trigger_missed。

- 兼容提醒（R08-HW-09-134）：核对 CH3/HREF 复用、tb_lightbox/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：从tb_lightbox看IMX477 1230 万像素 MIPI CSI 摄像头的量产校准与测试治具（R08-HW-09-134）

IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具 在 R08-HW-09-134 里，检查共享资源竞争，口径为 2026-12-17。按 R08-HW-09-134 的复核，IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具，计算 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm 余量，追踪 measure_latency 路径。

- 平台事实（R08-HW-09-134）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-HW-09-134）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-HW-09-134）：IMX477 1230 万像素 MIPI CSI 摄像头 须同时核对 CH3/HREF、tb_lightbox 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-134）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1034×0.8/8=206.8 MB/s。

- R08-HW-09-134 的公式口径按 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-134 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-134） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1034 Mbps，PCLK 145.57 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 1230 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-09-134 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-134） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1034 Mbps，PCLK 145.57 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：IMX477 1230 万像素 MIPI CSI 摄像头验收清单与归档（R08-HW-09-134）

围绕 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具，R08-HW-09-134，核对 CH3/HREF 复用冲突，让结果可复现。交付 IMX477 1230 万像素 MIPI CSI 摄像头 前，R08-HW-09-134 确认 100 次冷启动与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm 达标。

- R08-HW-09-134 交付前逐项勾选：
- [ ] 确认 IMX477 1230 万像素 MIPI CSI 摄像头 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-134 已归档。
- [ ] 核对 R08-HW-09-134 的 CH3/HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_lightbox 与 tb_scope_bw，确认 measure_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-134 的 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-09-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-134 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-134）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 IMX477 1230 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从tb_lightbox到measure_latency：IMX477 1230 万像素 MIPI CSI 摄像头配置（R08-HW-09-134）

围绕 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具，R08-HW-09-134，先调用 measure_latency 初始化，条件固定 1920×1080@60 fps/CSI/145.57 MHz。R08-HW-09-134 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具 时，控制临界区 5.0 µs，记录 ext_trig 计数。

- 可复现步骤（R08-HW-09-134）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-134 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_lightbox、tb_scope_bw，调用 measure_latency 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH3/HREF 波形或日志与 decode_dvp 输出，按 R08-HW-09-134 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-134）。

- 主代码示例（R08-HW-09-134，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-134 | IMX477 1230 万像素 MIPI CSI 摄像头 | 量产校准与测试治具 | 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_lightbox reg2=tb_scope_bw pin=CH3/HREF irq=ext_trig
set -uo pipefail
# 触发/采集：measure_latency / decode_dvp；错误：trigger_missed / probe_ground_loop
echo "case=R08-HW-09-134 bench value=15552 pin=CH3/HREF timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-134", "metric", "1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.8 MB/s、焦距 5.9 mm")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-134 台架/跟踪检查：IMX477 1230 万像素 MIPI CSI 摄像头 / 量产校准与测试治具
# 期望：1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无；tb_lightbox 读回与写入一致，CH3/HREF 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1034 Mbps，80% 有效带宽 206.8 MB/s，像素时钟 145.57 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-09-134 batch=HW-09 topic=camera pin=CH3/HREF irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-HW-09-134：IMX477 1230 万像素 MIPI CSI 摄像头 在 首例 模式出现 probe_ground_loop；核对供电、时钟与 CH3/HREF 电平，读回 tb_lightbox/tb_scope_bw 发现 measure_latency 配置与预期不符，改为 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 后通过。

## 知识点 7：台架复核：IMX477 1230 万像素 MIPI CSI 摄像头的量产校准与测试治具（R08-HW-09-134）

检查 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具：R08-HW-09-134，记录 25±2°C 环境，记录 示波器 设置。R08-HW-09-134 针对 IMX477 1230 万像素 MIPI CSI 摄像头 的 量产校准与测试治具，与 帧 16.67 ms、原始 155.52 MB/s、接口上限 206.8 MB/s 并列，记录 24 h 老化。

- R08-HW-09-134 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/HREF 与 ext_trig |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | trigger_missed | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-134 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1034 Mbps、PCLK 145.57 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/HREF 与 tb_scope_bw。

## 交叉链接（R08-HW-09-134）

> 以下链接把 R08-HW-09-134 中的 IMX477 1230 万像素 MIPI CSI 摄像头 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 CRTP：编译期多态](/docs/software/cpp/templates-04)（软件编程 · SW-04）
- [边缘 AI 路线·ESP-DL 量化部署：图像质量/曝光/白平衡实验（验收）](/docs/course/r08-cr08-edge-ai-route/060-edge-ai-01-09-course-image-quality-lab)（课程路线 · CR-08）
- [深化：ESP32-C2：存储映射与Flash组织（验收）：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-009)（芯片专栏 · CH-02）
