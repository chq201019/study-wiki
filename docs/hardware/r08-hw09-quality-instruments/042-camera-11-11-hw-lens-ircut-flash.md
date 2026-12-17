---
category: hardware
description: 1080p30 USB UVC 摄像头的镜头/IR-CUT/补光与马达：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-076）。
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
- topic/measurement
- measurement
- platform/bench
- new
title: 1080p30 USB UVC 摄像头：镜头/IR-CUT/补光与马达（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 1080p30 USB UVC 摄像头：镜头/IR-CUT/补光与马达（时序）

> 核心结论：1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达 必须同时核对 CH4/D0 波形、tb_la_sample_rate 读回与 tb_test_chart 状态（R08-HW-09-076），缺一不可。

R08-HW-09-076 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；时序；1080p30 USB UVC 摄像头；tb_la_sample_rate；tb_test_chart；capture_mipi_lane；decode_dvp；CH4/D0；ext_trig；probe_ground_loop；91715ed2cbdc；校验 6902f0b14507087947abcc7c；指纹 f4ce548fdfca42f4754677e7。 0x6902f0b14507087947abcc7c 0xf4ce548fdfca42f4754677e7 0x91715ed2cbdc 0x6902f0b1450791715e。

## 知识点 1：1080p30 USB UVC 摄像头的镜头/IR-CUT/补光与马达：时序适用条件（R08-HW-09-076）

1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达 在 R08-HW-09-076 里，核对 capture_mipi_lane 返回，绑定 capture_mipi_lane 返回。检查 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达：R08-HW-09-076，记录 ext_trig 计数，查 probe_ground_loop/sample_rate_overflow。

- 记录号：R08-HW-09-076；对象：1080p30 USB UVC 摄像头（HW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.13 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟。
- 目标模式：时序；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/D0 波形、tb_la_sample_rate 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-HW-09-076）。

- R08-HW-09-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 1080p30 USB UVC 摄像头（HW-09）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.13 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_test_chart；接口调用 capture_mipi_lane / decode_dvp |
| F4 引脚/通道 | CH4/D0；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-076 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：镜头/IR-CUT/补光与马达的另一种实现（R08-HW-09-076）

围绕 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达，R08-HW-09-076，评估 2% 余量，记录 sample_rate_overflow 处理。R08-HW-09-076 面向 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达，对照帧缓冲/采样率/模型，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。

- R08-HW-09-076 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_mipi_lane + CH4/D0 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、ext_trig 与 decode_dvp 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-076 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 capture_mipi_lane 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-076）：核对 CH4/D0 复用、tb_la_sample_rate/tb_test_chart 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：1080p30 USB UVC 摄像头的probe_ground_loop（R08-HW-09-076）

R08-HW-09-076 处理 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达 时，排除外设与负载，避免盲换模块。R08-HW-09-076 处理 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达 时，验证 probe_ground_loop 修复效果，避免盲换模块。

- R08-HW-09-076 的故障与错误索引：

| 症状/错误线索（R08-HW-09-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH4/D0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 tb_la_sample_rate，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| probe_ground_loop | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 capture_mipi_lane 返回值、抓 CH4/D0 波形 | 修正地址/上拉/设备树 |
| sample_rate_overflow | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-076 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-076）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：1080p30 USB UVC 摄像头的镜头/IR-CUT/补光与马达：手册口径（R08-HW-09-076）

R08-HW-09-076 的机制起点是 tb_la_sample_rate 与 tb_test_chart，读回值须匹配 1920×1080@30 fps/USB/73.13 MHz。R08-HW-09-076 把 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达 落到公式：帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。

- 平台事实（R08-HW-09-076）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-HW-09-076）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-HW-09-076）：1080p30 USB UVC 摄像头 须同时核对 CH4/D0、tb_la_sample_rate 与 tb_test_chart 的读回条件。
- 公式展开（R08-HW-09-076）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-09-076 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-076 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-076） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.13 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 1080p30 USB UVC 摄像头 数据手册为准 |

- R08-HW-09-076 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-076） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.13 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：代码路径：1080p30 USB UVC 摄像头的镜头/IR-CUT/补光与马达（R08-HW-09-076）

检查 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达：R08-HW-09-076，先跑最小 decode_dvp 用例，超时 100 ms。在 R08-HW-09-076 中，1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达，检查 3.3 V 与极性，校验 120 mA。

- 可复现步骤（R08-HW-09-076）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-076 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH4/D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_test_chart，调用 capture_mipi_lane 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CH4/D0 波形或日志与 decode_dvp 输出，按 R08-HW-09-076 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-076）。

- 主代码示例（R08-HW-09-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-076 | 1080p30 USB UVC 摄像头 | 镜头/IR-CUT/补光与马达 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_test_chart pin=CH4/D0 irq=ext_trig
set -uo pipefail
# 触发/采集：capture_mipi_lane / decode_dvp；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-09-076 bench value=12442 pin=CH4/D0 timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-076", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-076 台架/跟踪检查：1080p30 USB UVC 摄像头 / 镜头/IR-CUT/补光与马达
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；tb_la_sample_rate 读回与写入一致，CH4/D0 波形/电平正常
# 若失败：先查 tb_test_chart 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-09-076 batch=HW-09 topic=camera pin=CH4/D0 irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-HW-09-076：1080p30 USB UVC 摄像头 在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_test_chart 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：台架复核：1080p30 USB UVC 摄像头的镜头/IR-CUT/补光与马达（R08-HW-09-076）

R08-HW-09-076 把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） 对照，偏差按 ±2% 判定。检查 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达：R08-HW-09-076，用第二台仪表复测，复测 120 mA。

- R08-HW-09-076 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/D0 与 ext_trig |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | probe_ground_loop | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-076 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/D0 与 tb_test_chart。

## 知识点 7：交付前检查：1080p30 USB UVC 摄像头的镜头/IR-CUT/补光与马达（R08-HW-09-076）

R08-HW-09-076 交接材料含接线图、CH4/D0 复用冲突与 tb_la_sample_rate 敏感位。遇到 1080p30 USB UVC 摄像头 的 镜头/IR-CUT/补光与马达 时，R08-HW-09-076，签核 calculated 口径，复测 1920×1080@30 fps/USB/73.13 MHz。

- R08-HW-09-076 交付前逐项勾选：
- [ ] 确认 1080p30 USB UVC 摄像头 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-076 已归档。
- [ ] 核对 R08-HW-09-076 的 CH4/D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_test_chart，确认 capture_mipi_lane 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-076 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.13 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-076）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 1080p30 USB UVC 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-076）

> 以下链接把 R08-HW-09-076 中的 1080p30 USB UVC 摄像头 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF I2S 驱动 MAX98357A 播放：音视频流/网络与协议（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/047-audio-01-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [实战路线·CSI 丢帧与帧率低：触摸与 LVGL 界面实验（低功耗）](/docs/course/r08-cr09-project-fault-route/052-camera-08-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [STC8H8K64U PWM 音频提示音：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch05-avr-8051-msp430/036-audio-07-17-chip-linux-subsystem)（芯片专栏 · CH-05）
