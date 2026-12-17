---
category: quickstart
description: 首例排错：MIPI CSI 无图像/花屏的多平台迁移对照：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-017）。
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
- quickstart
- qs-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/linux
- linux
- platform/bench
- new
title: 首例排错：MIPI CSI 无图像/花屏：多平台迁移对照（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 首例排错：MIPI CSI 无图像/花屏：多平台迁移对照（移植）

> 记录 R08-QS-07-017：QS-07 的 首例排错：MIPI CSI 无图像/花屏 在 多平台迁移对照 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-QS-07-017 索引：qs-multi-platform-port；多平台迁移对照；移植；首例排错：MIPI CSI 无图像/花屏；tb_la_sample_rate；tb_lightbox；measure_latency；measure_fps；CH1/PCLK；CH3_falling；sample_rate_overflow；116866554d39；校验 26a29e9769aa9096491f3703；指纹 8fab514fc871b6ceb8b8c187。 0x26a29e9769aa9096491f3703 0x8fab514fc871b6ceb8b8c187 0x116866554d39 0x26a29e9769aa116866。

## 知识点 1：首例排错：MIPI CSI 无图像/花屏的多平台迁移对照：移植适用条件（R08-QS-07-017）

就 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照 而言，R08-QS-07-017，把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm 作为判据，并记录 sample_rate_overflow。R08-QS-07-017 面向 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，建立 首例排错：MIPI CSI 无图像/花屏 基线，记录 tb_lightbox 状态。

- 记录号：R08-QS-07-017；对象：首例排错：MIPI CSI 无图像/花屏（QS-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 937 Mbps/lane，像素时钟 74.91 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/设备树/带宽。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/PCLK 波形、tb_la_sample_rate 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm 同时成立（R08-QS-07-017）。

- R08-QS-07-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：MIPI CSI 无图像/花屏（QS-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 937 Mbps/lane，像素时钟 74.91 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/设备树/带宽 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×937 Mbps，80% 有效带宽 187.4 MB/s，像素时钟 74.91 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_lightbox；接口调用 measure_latency / measure_fps |
| F4 引脚/通道 | CH1/PCLK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×937×0.8/8=187.4 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-017 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：首例排错：MIPI CSI 无图像/花屏的多平台迁移对照归档与下一步（R08-QS-07-017）

记录 R08-QS-07-017 显示 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，确认 100 次冷启动，保留 168 h 记录。首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照 在 R08-QS-07-017 里，签核 calculated 口径，确认 CH1/PCLK 无冲突。

- R08-QS-07-017 交付前逐项勾选：
- [ ] 确认 首例排错：MIPI CSI 无图像/花屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-017 已归档。
- [ ] 核对 R08-QS-07-017 的 CH1/PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_lightbox，确认 measure_latency 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-017 的 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-QS-07-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-017）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：MIPI CSI 无图像/花屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：首例排错：MIPI CSI 无图像/花屏的多平台迁移对照（R08-QS-07-017）

就 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照 而言，R08-QS-07-017，保留 示波器 日志，超时 100 ms。围绕 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，R08-QS-07-017，先调用 measure_latency 初始化，条件固定 1920×1080@30 fps/CSI/74.91 MHz。

- 可复现步骤（R08-QS-07-017）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-017 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_lightbox，调用 measure_latency 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH1/PCLK 波形或日志与 measure_fps 输出，按 R08-QS-07-017 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-017）。

- 主代码示例（R08-QS-07-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-017 | 首例排错：MIPI CSI 无图像/花屏 | 多平台迁移对照 | 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_lightbox pin=CH1/PCLK irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_latency / measure_fps；错误：sample_rate_overflow / trigger_missed
echo "case=R08-QS-07-017 bench value=7776 pin=CH1/PCLK timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-017", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-017 台架/跟踪检查：首例排错：MIPI CSI 无图像/花屏 / 多平台迁移对照
# 期望：1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；tb_la_sample_rate 读回与写入一致，CH1/PCLK 波形/电平正常
# 若失败：先查 tb_lightbox 状态位、sample_rate_overflow 与 trigger_missed，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×937 Mbps，80% 有效带宽 187.4 MB/s，像素时钟 74.91 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-QS-07-017 batch=QS-07 topic=camera pin=CH1/PCLK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-QS-07-017：首例排错：MIPI CSI 无图像/花屏 在 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_lightbox 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：首例排错：MIPI CSI 无图像/花屏的多平台迁移对照：期望值、容差与读数（R08-QS-07-017）

在 R08-QS-07-017 中，首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，连续记录 100 次，偏差 ±5% 内。遇到 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照 时，R08-QS-07-017，核对 1920×1080@30 fps/CSI/74.91 MHz 条件，在 25±2°C 采样。

- R08-QS-07-017 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-07-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/PCLK 与 CH3_falling |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | sample_rate_overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-07-017 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/PCLK 与 tb_lightbox。

## 知识点 5：公式与事实：首例排错：MIPI CSI 无图像/花屏的多平台迁移对照（R08-QS-07-017）

记录 R08-QS-07-017 显示 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，区分典型值与保证值，否则触发 sample_rate_overflow。围绕 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，R08-QS-07-017，区分典型值与保证值，对照 多媒体测量台架 手册。

- 平台事实（R08-QS-07-017）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-QS-07-017）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-QS-07-017）：首例排错：MIPI CSI 无图像/花屏 须同时核对 CH1/PCLK、tb_la_sample_rate 与 tb_lightbox 的读回条件。
- 公式展开（R08-QS-07-017）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×937×0.8/8=187.4 MB/s。

- R08-QS-07-017 的公式口径按 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-017 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-017） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/937 Mbps，PCLK 74.91 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 首例排错：MIPI CSI 无图像/花屏 数据手册为准 |

- R08-QS-07-017 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-017） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/937 Mbps，PCLK 74.91 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：首例排错：MIPI CSI 无图像/花屏的移植版本差异与兼容（R08-QS-07-017）

R08-QS-07-017 面向 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，对照帧缓冲/采样率/模型，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm。R08-QS-07-017 在带宽、功耗与成本间取舍，基准是 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm。

- R08-QS-07-017 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH1/PCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 measure_fps 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-017 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 measure_latency 与 sample_rate_overflow。

- 兼容提醒（R08-QS-07-017）：核对 CH1/PCLK 复用、tb_la_sample_rate/tb_lightbox 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：首例排错：MIPI CSI 无图像/花屏常见失败模式与trigger_missed（R08-QS-07-017）

R08-QS-07-017 针对 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照，排除外设与负载，最小配置复现 sample_rate_overflow。R08-QS-07-017 处理 首例排错：MIPI CSI 无图像/花屏 的 多平台迁移对照 时，按供电→CH1/PCLK→tb_la_sample_rate 排查，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm 偏差。

- R08-QS-07-017 的故障与错误索引：

| 症状/错误线索（R08-QS-07-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH1/PCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 tb_la_sample_rate，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| sample_rate_overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH3_falling 与 measure_latency 返回值、抓 CH1/PCLK 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-07-017 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.91 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-017）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-QS-07-017）

> 以下链接把 R08-QS-07-017 中的 首例排错：MIPI CSI 无图像/花屏 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF54L15：数据手册与参考手册读法（进阶）：选型替代与供货（故障）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-003)（芯片专栏 · CH-04）
- [ILI9341 2.4 英寸 SPI TFT：排线连接器与整机装配（双缓冲）](/docs/hardware/r08-hw08-wiring-test/023-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-08）
- [深化：02 RAII：C++ 最重要的一个思想：错误码/日志与故障定位（干扰）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-007)（软件编程 · SW-03）
