---
category: software
description: USB UVC 带宽与掉帧台架的错误码/日志与故障定位：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-168）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/bench
- new
title: USB UVC 带宽与掉帧台架：错误码/日志与故障定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB UVC 带宽与掉帧台架：错误码/日志与故障定位（低功耗）

> 实测导向（R08-SW-07-168）：USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位 采用 calculated 口径，数值条件为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无，禁止把计算值当实测。

R08-SW-07-168 索引：sw-error-code-debug；错误码/日志与故障定位；低功耗；USB UVC 带宽与掉帧台架；tb_la_sample_rate；tb_test_chart；capture_mipi_lane；decode_dvp；CH1/PCLK；CH3_falling；sample_rate_overflow；27beea1a8435；校验 dd8bd646c0200d2c8d28ecb8；指纹 e6b1c67dff9001b04348e805。 0xdd8bd646c0200d2c8d28ecb8 0xe6b1c67dff9001b04348e805 0x27beea1a8435 0xdd8bd646c02027beea。

## 知识点 1：R08-SW-07-168：USB UVC 带宽与掉帧台架与错误码/日志与故障定位的边界

R08-SW-07-168 面向 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位，检查 sample_rate_overflow 边界，绑定 capture_mipi_lane 返回。围绕 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位，R08-SW-07-168，建立 USB UVC 带宽与掉帧台架 基线，查 sample_rate_overflow/trigger_missed。

- 记录号：R08-SW-07-168；对象：USB UVC 带宽与掉帧台架（SW-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.92 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 分析仪 + 帧计数。
- 目标模式：低功耗；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/PCLK 波形、tb_la_sample_rate 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-SW-07-168）。

- R08-SW-07-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB UVC 带宽与掉帧台架（SW-07）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.92 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 分析仪 + 帧计数 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_test_chart；接口调用 capture_mipi_lane / decode_dvp |
| F4 引脚/通道 | CH1/PCLK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-168 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB UVC 带宽与掉帧台架的错误码/日志与故障定位：手册口径（R08-SW-07-168）

R08-SW-07-168 处理 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位 时，对比 MIPI CSI-2 测量用高速示波，满足 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 预算。就 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位 而言，R08-SW-07-168，拆解 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s），对照 多媒体测量台架 手册。

- 平台事实（R08-SW-07-168）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-SW-07-168）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-SW-07-168）：USB UVC 带宽与掉帧台架 须同时核对 CH1/PCLK、tb_la_sample_rate 与 tb_test_chart 的读回条件。
- 公式展开（R08-SW-07-168）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-07-168 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-168 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-168） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 72.92 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 USB UVC 带宽与掉帧台架 数据手册为准 |

- R08-SW-07-168 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-168） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 72.92 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：USB UVC 带宽与掉帧台架的低功耗证据链与复盘（R08-SW-07-168）

记录 R08-SW-07-168 显示 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位，写明 tb_la_sample_rate 敏感位，保留 48 h 记录。USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位 在 R08-SW-07-168 里，归档 CSV 与寄存器转储，移交 示波器 配置。

- R08-SW-07-168 交付前逐项勾选：
- [ ] 确认 USB UVC 带宽与掉帧台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-168 已归档。
- [ ] 核对 R08-SW-07-168 的 CH1/PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_test_chart，确认 capture_mipi_lane 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-168 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-168）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 USB UVC 带宽与掉帧台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：USB UVC 带宽与掉帧台架与相邻多媒体方案对照（R08-SW-07-168）

按 R08-SW-07-168 的复核，USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位，比较 多媒体测量台架 能力，记录 trigger_missed 处理。R08-SW-07-168 针对 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，对照 decode_dvp 能力。

- R08-SW-07-168 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_mipi_lane + CH1/PCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 decode_dvp 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-168 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 capture_mipi_lane 与 sample_rate_overflow。

- 兼容提醒（R08-SW-07-168）：核对 CH1/PCLK 复用、tb_la_sample_rate/tb_test_chart 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：USB UVC 带宽与掉帧台架的错误码/日志与故障定位（R08-SW-07-168）

按 1920×1080@30 fps/USB/72.92 MHz 配置 USB UVC 带宽与掉帧台架，R08-SW-07-168 用 100 ms 超时保护。对 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位，R08-SW-07-168，固定 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.92 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 参数，失败进 sample_rate_overflow 分支。

- 可复现步骤（R08-SW-07-168）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-168 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_test_chart，调用 capture_mipi_lane 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CH1/PCLK 波形或日志与 decode_dvp 输出，按 R08-SW-07-168 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-168）。

- 主代码示例（R08-SW-07-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-168 | USB UVC 带宽与掉帧台架 | 错误码/日志与故障定位 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_test_chart pin=CH1/PCLK irq=CH3_falling
set -uo pipefail
# 触发/采集：capture_mipi_lane / decode_dvp；错误：sample_rate_overflow / trigger_missed
echo "case=R08-SW-07-168 bench value=12442 pin=CH1/PCLK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-168", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-168 台架/跟踪检查：USB UVC 带宽与掉帧台架 / 错误码/日志与故障定位
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；tb_la_sample_rate 读回与写入一致，CH1/PCLK 波形/电平正常
# 若失败：先查 tb_test_chart 状态位、sample_rate_overflow 与 trigger_missed，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-07-168 batch=SW-07 topic=camera pin=CH1/PCLK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-168：低功耗 验证中 USB UVC 带宽与掉帧台架 触发“sample_rate_overflow”；现场先量 3.3 V 与 CH1/PCLK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无。

## 知识点 6：逻辑分析仪/示波器下的USB UVC 带宽与掉帧台架（R08-SW-07-168）

R08-SW-07-168 处理 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位 时，记录 25±2°C 环境，绑定 decode_dvp 输出。R08-SW-07-168 把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） 对照，偏差按 ±5% 判定。

- R08-SW-07-168 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/PCLK 与 CH3_falling |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | sample_rate_overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-168 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/PCLK 与 tb_test_chart。

## 知识点 7：USB UVC 带宽与掉帧台架：故障定位与保护动作（R08-SW-07-168）

遇到 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位 时，R08-SW-07-168，先查 sample_rate_overflow 与 trigger_missed，补测 trigger_missed 回归。遇到 USB UVC 带宽与掉帧台架 的 错误码/日志与故障定位 时，R08-SW-07-168，回到最小配置复现，补测 trigger_missed 回归。

- R08-SW-07-168 的故障与错误索引：

| 症状/错误线索（R08-SW-07-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH1/PCLK 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 tb_la_sample_rate，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| sample_rate_overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH3_falling 与 capture_mipi_lane 返回值、抓 CH1/PCLK 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-168 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-168）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-SW-07-168）

> 以下链接把 R08-SW-07-168 中的 USB UVC 带宽与掉帧台架 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SGTL5000 Codec 模块：地回路/隔直/底噪与爆音抑制（时序）](/docs/hardware/r08-hw03-audio-hardware/013-audio-11-08-hw-audio-ground-pop)（硬件开发 · HW-03）
- [Linux 路线·RKNN NPU 运行时与 DMA-BUF：硬件设计路线与 EMC 实验（标定）](/docs/course/r08-cr07-linux-driver-route/061-edge-ai-10-19-course-hardware-route)（课程路线 · CR-07）
- [RP2040 Pico + OV2640 PIO 采集：时钟树与像素/音频时钟（高速）](/docs/chips/r08-ch03-rp2040-rp2350/018-camera-08-07-chip-clock-tree)（芯片专栏 · CH-03）
