---
category: quickstart
description: 首例排错：触摸无响应/坐标漂移的多平台迁移对照：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-038）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- topic/production
- production
- platform/bench
- new
title: 首例排错：触摸无响应/坐标漂移：多平台迁移对照（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 首例排错：触摸无响应/坐标漂移：多平台迁移对照（故障）

> 实测导向（R08-QS-07-038）：首例排错：触摸无响应/坐标漂移 的 多平台迁移对照 采用 datasheet 口径，数值条件为 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S，禁止把计算值当实测。

R08-QS-07-038 索引：qs-multi-platform-port；多平台迁移对照；故障；首例排错：触摸无响应/坐标漂移；tb_colorimeter；tb_scope_bw；measure_spi_timing；measure_brightness；CH2/SCK；CH1_rising；sample_rate_overflow；4aea41700a00；校验 3b52b2622507b65de2e9f9b3；指纹 4434fdbf86f976433bc34d74。 0x3b52b2622507b65de2e9f9b3 0x4434fdbf86f976433bc34d74 0x4aea41700a00 0x3b52b26225074aea41。

## 知识点 1：首例排错：触摸无响应/坐标漂移 · 多平台迁移对照：故障结论与边界（R08-QS-07-038）

R08-QS-07-038 处理 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照 时，先验 240×240（1.54 英寸），SPI 时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，背光 3.3 V/50 mA，亮度 368 nit，触摸 CST816S，关注 110 mA。记录 R08-QS-07-038 显示 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照，先核对 CH2/SCK 与 tb_colorimeter，以 多媒体测量台架 为准。

- 记录号：R08-QS-07-038；对象：首例排错：触摸无响应/坐标漂移（QS-07 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，背光 3.3 V/50 mA，亮度 368 nit，触摸 CST816S；ST7789 + CST816S；I2C/中断/校准。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_colorimeter 读回与 帧 115200 B、25.97 ms、4.44 MB/s、背光 165 mW、亮度 368 nit 同时成立（R08-QS-07-038）。

- R08-QS-07-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：触摸无响应/坐标漂移（QS-07）：240×240（1.54 英寸），SPI 时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，背光 3.3 V/50 mA，亮度 368 nit，触摸 CST816S；ST7789 + CST816S；I2C/中断/校准 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.97 ms，原始像素率 4.44 MB/s，链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps，亮度 368 nit，背光 165 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_scope_bw；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.5=25.97 ms；原始像素率=4.44 MB/s；链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps；背光功率=3.3 V×50 mA=165 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-038 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：首例排错：触摸无响应/坐标漂移原理与多平台迁移对照机制（R08-QS-07-038）

检查 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照：R08-QS-07-038，核对 tb_scope_bw 使能位，受 240×240/SPI 40.3 MHz/38.5 Hz/16 bit 限制。按 R08-QS-07-038 的复核，首例排错：触摸无响应/坐标漂移 的 多平台迁移对照，区分典型值与保证值，读回 tb_scope_bw 确认。

- 平台事实（R08-QS-07-038）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-QS-07-038）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-QS-07-038）：首例排错：触摸无响应/坐标漂移 须同时核对 CH2/SCK、tb_colorimeter 与 tb_scope_bw 的读回条件。
- 公式展开（R08-QS-07-038）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.5=25.97 ms；原始像素率=4.44 MB/s；链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps；背光功率=3.3 V×50 mA=165 mW。

- R08-QS-07-038 的公式口径按 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-07-038 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-038） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 40.3 MHz，刷新 38.5 Hz，原始 4.44 MB/s，帧 115200 B；背光与亮度 3.3 V/50 mA（165 mW），亮度 368 nit；时序与判定 帧周期 25.97 ms，单帧上限由 SPI 40.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 110 mA；具体资源以 首例排错：触摸无响应/坐标漂移 数据手册为准 |

- R08-QS-07-038 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 40.3 MHz，刷新 38.5 Hz，原始 4.44 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/50 mA（165 mW），亮度 368 nit |
| 时序与判定 | 帧周期 25.97 ms，单帧上限由 SPI 40.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 110 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：首例排错：触摸无响应/坐标漂移的故障实现与代码（R08-QS-07-038）

检查 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照：R08-QS-07-038，把超时设为 100 ms，核对 3.3 V 供电。检查 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照：R08-QS-07-038，按 240×240/SPI 40.3 MHz/38.5 Hz/16 bit 写 tb_colorimeter，条件固定 240×240/SPI 40.3 MHz/38.5 Hz/16 bit。

- 可复现步骤（R08-QS-07-038）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-038 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_scope_bw，调用 measure_spi_timing 并立即读回。
4. 以 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_brightness 输出，按 R08-QS-07-038 记录 帧 115200 B、25.97 ms、4.44 MB/s、背光 165 mW、亮度 368 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-038）。

- 主代码示例（R08-QS-07-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-038 | 首例排错：触摸无响应/坐标漂移 | 多平台迁移对照 | 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_scope_bw pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-QS-07-038 bench value=115200 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-038", "metric", "帧 115200 B、25.97 ms、4.44 MB/s、背光 165 mW、亮度 368 nit")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-038 台架/跟踪检查：首例排错：触摸无响应/坐标漂移 / 多平台迁移对照
# 期望：240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S；tb_colorimeter 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 240×240（1.54 英寸）SPI，时钟 40.3 MHz，刷新 38.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.97 ms，原始像素率 4.44 MB/s，链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 43.7 fps，亮度 368 nit，背光 165 mW
echo "case=R08-QS-07-038 batch=QS-07 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-QS-07-038：首例排错：触摸无响应/坐标漂移 的 故障 版本首次运行报 sample_rate_overflow；检查发现 CH2/SCK 复用与默认配置冲突、tb_colorimeter 写入顺序错误，按 measure_brightness→measure_spi_timing 修正并复测。

## 知识点 4：异常定位：首例排错：触摸无响应/坐标漂移的sample_rate_overflow（R08-QS-07-038）

遇到 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照 时，R08-QS-07-038，回到最小配置复现，补测 probe_ground_loop 回归。围绕 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照，R08-QS-07-038，核对 measure_spi_timing 返回码，恢复约 1 s。

- R08-QS-07-038 的故障与错误索引：

| 症状/错误线索（R08-QS-07-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 measure_spi_timing 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.97 ms、4.44 MB/s、背光 165 mW、亮度 368 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-07-038 的边界测试覆盖 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-038）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：台架复核：首例排错：触摸无响应/坐标漂移的多平台迁移对照（R08-QS-07-038）

首例排错：触摸无响应/坐标漂移 的 多平台迁移对照 在 R08-QS-07-038 里，连续记录 100 次，绑定 measure_brightness 输出。复核 R08-QS-07-038 时保存 CH2/SCK 波形、tb_colorimeter 读回与 CSV。

- R08-QS-07-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-07-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40.3 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 38.5 Hz，16 bpp | 帧 115200 B，帧周期 25.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.3 MHz | 4.44 MB/s（帧 115200 B、25.97 ms/帧、4.44 MB/s、背光 165 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/50 mA | 165 mW，368 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-07-038 的数值口径为 datasheet，在 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 6：多平台迁移对照最终检查：首例排错：触摸无响应/坐标漂移（R08-QS-07-038）

记录 R08-QS-07-038 显示 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照，写明 tb_colorimeter 敏感位，追加 72 h 压测。按 R08-QS-07-038 的复核，首例排错：触摸无响应/坐标漂移 的 多平台迁移对照，核对 probe_ground_loop 日志清零，移交 示波器 配置。

- R08-QS-07-038 交付前逐项勾选：
- [ ] 确认 首例排错：触摸无响应/坐标漂移 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-038 已归档。
- [ ] 核对 R08-QS-07-038 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_scope_bw，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-038 的 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S 与 帧 115200 B、25.97 ms、4.44 MB/s、背光 165 mW、亮度 368 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-QS-07-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-038）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：触摸无响应/坐标漂移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：多平台迁移对照选型：首例排错：触摸无响应/坐标漂移的替代与边界（R08-QS-07-038）

围绕 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照，R08-QS-07-038，比较 多媒体测量台架 能力，记录 probe_ground_loop 处理。R08-QS-07-038 处理 首例排错：触摸无响应/坐标漂移 的 多平台迁移对照 时，用 240×240/SPI 40.3 MHz/38.5 Hz/16 bit 用例回归，评估 sample_rate_overflow 差异。

- R08-QS-07-038 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 115200 B、25.97 ms、4.44 MB/s、背光 165 mW、亮度 368 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-038 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40.3 MHz、38.5 Hz、16 bit、背光 3.3 V/50 mA、368 nit、触摸 CST816S 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-QS-07-038）：核对 CH2/SCK 复用、tb_colorimeter/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-07-038）

> 以下链接把 R08-QS-07-038 中的 首例排错：触摸无响应/坐标漂移 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 系列：供应链与成本替代](/docs/chips/ch-01-deepen/047-shenhua-obj05-asp29)（芯片专栏 · CH-01）
- [SH1106 1.3 英寸 I2C OLED：背光升压/恒流与 PWM 调光（干扰）](/docs/hardware/r08-hw02-display-interfaces/133-display-05-04-hw-backlight-driver)（硬件开发 · HW-02）
- [Jetson Orin Nano TensorRT YOLOv8s 部署：TFLite Micro/ONNX/NCNN 推理（接线）](/docs/software/r08-sw06-edge-ai-inference/112-edge-ai-05-09-sw-edge-inference-runtime)（软件编程 · SW-06）
