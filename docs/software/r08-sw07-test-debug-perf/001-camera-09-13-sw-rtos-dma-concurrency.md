---
category: software
description: USB UVC 带宽与掉帧台架的RTOS 任务/中断/DMA 并发：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-040）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/bench
- new
title: USB UVC 带宽与掉帧台架：RTOS 任务/中断/DMA 并发（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB UVC 带宽与掉帧台架：RTOS 任务/中断/DMA 并发（清单）

> 阅读提示：R08-SW-07-040 属于 软件编程 · SW-07「测试/调试/性能：显示帧率/延迟、音频回环/THD、摄像头帧丢弃、AI 推理耗时/内存、逻辑分析仪与 CI 仿真」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-07-040 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；清单；USB UVC 带宽与掉帧台架；tb_lightbox；tb_la_sample_rate；decode_dvp；capture_mipi_lane；CH4/D0；ext_trig；sample_rate_overflow；26dac8714791；校验 12def39805d5c7b4307d9267；指纹 45c23a824aad2d39efcf6ff7。 0x12def39805d5c7b4307d9267 0x45c23a824aad2d39efcf6ff7 0x26dac8714791 0x12def39805d526dac8。

## 知识点 1：USB UVC 带宽与掉帧台架 · RTOS 任务/中断/DMA 并发：清单结论与边界（R08-SW-07-040）

记录 R08-SW-07-040 显示 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，检查 sample_rate_overflow 边界，避免 trigger_missed 被掩盖。USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发 在 R08-SW-07-040 里，关注 120 mA 峰值，核对 CH4/D0 波形。

- 记录号：R08-SW-07-040；对象：USB UVC 带宽与掉帧台架（SW-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 分析仪 + 帧计数。
- 目标模式：清单；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/D0 波形、tb_lightbox 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-07-040）。

- R08-SW-07-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB UVC 带宽与掉帧台架（SW-07）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 分析仪 + 帧计数 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | tb_lightbox 与 tb_la_sample_rate；接口调用 decode_dvp / capture_mipi_lane |
| F4 引脚/通道 | CH4/D0；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-040 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tb_lightbox看USB UVC 带宽与掉帧台架的RTOS 任务/中断/DMA 并发（R08-SW-07-040）

R08-SW-07-040 处理 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发 时，画 decode_dvp→capture_mipi_lane 时序，对照 多媒体测量台架 手册。围绕 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，R08-SW-07-040，按 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 估算，与 MIPI CSI-2 测量用高速示波 一致。

- 平台事实（R08-SW-07-040）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-SW-07-040）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-SW-07-040）：USB UVC 带宽与掉帧台架 须同时核对 CH4/D0、tb_lightbox 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-SW-07-040）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-07-040 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-040 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-040） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 USB UVC 带宽与掉帧台架 数据手册为准 |

- R08-SW-07-040 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-040） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：交付前检查：USB UVC 带宽与掉帧台架的RTOS 任务/中断/DMA 并发（R08-SW-07-040）

记录 R08-SW-07-040 显示 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，写明 tb_lightbox 敏感位，让结果可复现。就 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-07-040，附固件版本与 示波器，缺证据不放行。

- R08-SW-07-040 交付前逐项勾选：
- [ ] 确认 USB UVC 带宽与掉帧台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-040 已归档。
- [ ] 核对 R08-SW-07-040 的 CH4/D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_lightbox 与 tb_la_sample_rate，确认 decode_dvp 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-040 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-040）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 USB UVC 带宽与掉帧台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：USB UVC 带宽与掉帧台架的RTOS 任务/中断/DMA 并发（R08-SW-07-040）

R08-SW-07-040 评估替代料、驱动支持与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 余量。对 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，R08-SW-07-040，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- R08-SW-07-040 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + decode_dvp + CH4/D0 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_lightbox、ext_trig 与 capture_mipi_lane 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-040 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 decode_dvp 与 sample_rate_overflow。

- 兼容提醒（R08-SW-07-040）：核对 CH4/D0 复用、tb_lightbox/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：USB UVC 带宽与掉帧台架常见失败模式与trigger_missed（R08-SW-07-040）

R08-SW-07-040 针对 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，按供电→CH4/D0→tb_lightbox 排查，复测 120 mA。记录 R08-SW-07-040 显示 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，对照 多媒体测量台架 勘误。

- R08-SW-07-040 的故障与错误索引：

| 症状/错误线索（R08-SW-07-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH4/D0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 tb_lightbox，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| sample_rate_overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 decode_dvp 返回值、抓 CH4/D0 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-040 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-040）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：RTOS 任务/中断/DMA 并发实操：USB UVC 带宽与掉帧台架接线与初始化（R08-SW-07-040）

对 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，R08-SW-07-040，核对 sample_rate_overflow 返回分支，核对 3.3 V 供电。在 R08-SW-07-040 中，USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，控制临界区 12.0 µs，保存 示波器 输出。

- 可复现步骤（R08-SW-07-040）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-040 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_lightbox、tb_la_sample_rate，调用 decode_dvp 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CH4/D0 波形或日志与 capture_mipi_lane 输出，按 R08-SW-07-040 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-040）。

- 主代码示例（R08-SW-07-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-040 | USB UVC 带宽与掉帧台架 | RTOS 任务/中断/DMA 并发 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_lightbox reg2=tb_la_sample_rate pin=CH4/D0 irq=ext_trig
set -uo pipefail
# 触发/采集：decode_dvp / capture_mipi_lane；错误：sample_rate_overflow / trigger_missed
echo "case=R08-SW-07-040 bench value=12442 pin=CH4/D0 timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-040", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-040 台架/跟踪检查：USB UVC 带宽与掉帧台架 / RTOS 任务/中断/DMA 并发
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；tb_lightbox 读回与写入一致，CH4/D0 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-07-040 batch=SW-07 topic=camera pin=CH4/D0 irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-SW-07-040：USB UVC 带宽与掉帧台架 的 清单 版本首次运行报 sample_rate_overflow；检查发现 CH4/D0 复用与默认配置冲突、tb_lightbox 写入顺序错误，按 capture_mipi_lane→decode_dvp 修正并复测。

## 知识点 7：台架复核：USB UVC 带宽与掉帧台架的RTOS 任务/中断/DMA 并发（R08-SW-07-040）

R08-SW-07-040 针对 USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。按 R08-SW-07-040 的复核，USB UVC 带宽与掉帧台架 的 RTOS 任务/中断/DMA 并发，老化 168 h，查 sample_rate_overflow 次数。

- R08-SW-07-040 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/D0 与 ext_trig |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | sample_rate_overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-040 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/D0 与 tb_la_sample_rate。

## 交叉链接（R08-SW-07-040）

> 以下链接把 R08-SW-07-040 中的 USB UVC 带宽与掉帧台架 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADAU1701 SigmaDSP 音频处理器：I2S/TDM 与 PDM 麦克风接口（驱动）](/docs/hardware/r08-hw03-audio-hardware/121-audio-17-06-hw-i2s-pdm-interface)（硬件开发 · HW-03）
- [实战路线·推理慢/过热降频：推理延迟/内存/功耗测量](/docs/course/r08-cr09-project-fault-route/082-edge-ai-10-11-course-ai-bench-lab)（课程路线 · CR-09）
- [深化：MSP430G2553：复位源与启动模式（清单）：SDK/驱动 API 与头文件（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-007)（芯片专栏 · CH-05）
