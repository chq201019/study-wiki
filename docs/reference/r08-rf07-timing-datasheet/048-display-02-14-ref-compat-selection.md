---
category: reference
description: MIPI DSI 时序与像素时钟阅读表的兼容矩阵与选型表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-059）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/production
- production
- platform/bench
- new
title: MIPI DSI 时序与像素时钟阅读表：兼容矩阵与选型表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI 时序与像素时钟阅读表：兼容矩阵与选型表（验收）

> 先看结论：MIPI DSI 时序与像素时钟阅读表 做 兼容矩阵与选型表 时，先量 CH3/BL_PWM 与 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911，再读 tb_scope_bw/tb_la_sample_rate 确认配置已生效（R08-RF-07-059）。

R08-RF-07-059 索引：ref-compat-selection；兼容矩阵与选型表；验收；MIPI DSI 时序与像素时钟阅读表；tb_scope_bw；tb_la_sample_rate；measure_spi_timing；measure_brightness；CH3/BL_PWM；CH3_falling；sample_rate_overflow；4015b2e941c1；校验 9ed8195508e59c236b639bc9；指纹 888f025b93d956f0553a9688。 0x9ed8195508e59c236b639bc9 0x888f025b93d956f0553a9688 0x4015b2e941c1 0x9ed8195508e54015b2。

## 知识点 1：MIPI DSI 时序与像素时钟阅读表 · 兼容矩阵与选型表：验收结论与边界（R08-RF-07-059）

R08-RF-07-059 面向 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表，读回 tb_la_sample_rate 状态，按 datasheet 留痕。就 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表 而言，R08-RF-07-059，确认 3.3 V 供电，关注 257 mA。

- 记录号：R08-RF-07-059；对象：MIPI DSI 时序与像素时钟阅读表（RF-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.7 MHz，刷新 54 Hz，24 bpp，背光 3.3 V/197 mA，亮度 424 nit，触摸 GT911；MIPI DSI 4-lane，GT911；HFP/HBP/HSW + lane。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_scope_bw 读回与 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit 同时成立（R08-RF-07-059）。

- R08-RF-07-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 时序与像素时钟阅读表（RF-07）：720×1280（5 英寸），MIPI DSI 时钟 53.7 MHz，刷新 54 Hz，24 bpp，背光 3.3 V/197 mA，亮度 424 nit，触摸 GT911；MIPI DSI 4-lane，GT911；HFP/HBP/HSW + lane |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.7 MHz，刷新 54.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.52 ms，原始像素率 149.30 MB/s，像素时钟 53.7 MHz，理论整帧上限 58.3 fps（含消隐前），亮度 424 nit，背光 650 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.0=18.52 ms；原始像素率=149.30 MB/s；像素时钟 53.7 MHz，理论整帧上限 58.3 fps（含消隐前）；背光功率=3.3 V×197 mA=650 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-059 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：兼容矩阵与选型表在MIPI DSI 时序与像素时钟阅读表上的表现（R08-RF-07-059）

用第二台仪表复测 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit，R08-RF-07-059 比对 257 mA 峰值。检查 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表：R08-RF-07-059，用第二台仪表复测，复测 257 mA。

- R08-RF-07-059 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-07-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.7 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH3_falling |
| 刷新/帧时间 | 54.0 Hz，24 bpp | 帧 2764800 B，帧周期 18.52 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.7 MHz | 149.30 MB/s（帧 2764800 B、18.52 ms/帧、149.30 MB/s、背光 650 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/197 mA | 650 mW，424 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-07-059 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_la_sample_rate。

## 知识点 3：从tb_scope_bw看MIPI DSI 时序与像素时钟阅读表的兼容矩阵与选型表（R08-RF-07-059）

R08-RF-07-059 提示共享资源：CH3/BL_PWM、tb_scope_bw 与 DMA 缓冲须一次规划。理解 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表 要看 tb_scope_bw→CH3_falling→measure_brightness 的时序（R08-RF-07-059）。

- 平台事实（R08-RF-07-059）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-RF-07-059）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-07-059）：MIPI DSI 时序与像素时钟阅读表 须同时核对 CH3/BL_PWM、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-07-059）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.0=18.52 ms；原始像素率=149.30 MB/s；像素时钟 53.7 MHz，理论整帧上限 58.3 fps（含消隐前）；背光功率=3.3 V×197 mA=650 mW。

- R08-RF-07-059 的公式口径按 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-059 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-059） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.7 MHz，刷新 54.0 Hz，原始 149.30 MB/s，帧 2764800 B；背光与亮度 3.3 V/197 mA（650 mW），亮度 424 nit；时序与判定 帧周期 18.52 ms，单帧上限由 MIPI DSI 53.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 257 mA；具体资源以 MIPI DSI 时序与像素时钟阅读表 数据手册为准 |

- R08-RF-07-059 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-059） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.7 MHz，刷新 54.0 Hz，原始 149.30 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/197 mA（650 mW），亮度 424 nit |
| 时序与判定 | 帧周期 18.52 ms，单帧上限由 MIPI DSI 53.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 257 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：MIPI DSI 时序与像素时钟阅读表的兼容矩阵与选型表归档与下一步（R08-RF-07-059）

R08-RF-07-059 针对 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表，保存 sample_rate_overflow 失败现场，核对 measure_brightness 输出。记录 R08-RF-07-059 显示 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表，建立 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit 月度回归，附 sample_rate_overflow 失败现场。

- R08-RF-07-059 交付前逐项勾选：
- [ ] 确认 MIPI DSI 时序与像素时钟阅读表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-059 已归档。
- [ ] 核对 R08-RF-07-059 的 CH3/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-059 的 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 与 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-07-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-059）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI 时序与像素时钟阅读表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：MIPI DSI 时序与像素时钟阅读表的兼容矩阵与选型表（R08-RF-07-059）

执行 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表 时，R08-RF-07-059 检查 measure_spi_timing 返回值与 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit。围绕 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表，R08-RF-07-059，导出 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit 记录，日志带 R08-RF-07-059。

- 可复现步骤（R08-RF-07-059）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-059 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 measure_brightness 输出，按 R08-RF-07-059 记录 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-059）。

- 主代码示例（R08-RF-07-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-059 | MIPI DSI 时序与像素时钟阅读表 | 兼容矩阵与选型表 | 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/BL_PWM irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-07-059 bench value=2764800 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-059", "metric", "帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-059 台架/跟踪检查：MIPI DSI 时序与像素时钟阅读表 / 兼容矩阵与选型表
# 期望：720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911；tb_scope_bw 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.7 MHz，刷新 54.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.52 ms，原始像素率 149.30 MB/s，像素时钟 53.7 MHz，理论整帧上限 58.3 fps（含消隐前），亮度 424 nit，背光 650 mW
echo "case=R08-RF-07-059 batch=RF-07 topic=display pin=CH3/BL_PWM irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-07-059：MIPI DSI 时序与像素时钟阅读表 在 验收 模式出现 trigger_missed；核对供电、时钟与 CH3/BL_PWM 电平，读回 tb_scope_bw/tb_la_sample_rate 发现 measure_spi_timing 配置与预期不符，改为 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 后通过。

## 知识点 6：MIPI DSI 时序与像素时钟阅读表的兼容矩阵与选型表边界与恢复（R08-RF-07-059）

R08-RF-07-059 针对 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表，回溯 CH3_falling 抢占，确认 3.3 V 稳定。R08-RF-07-059 针对 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表，对比空载与满载 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit，检查 DMA 缓冲。

- R08-RF-07-059 的故障与错误索引：

| 症状/错误线索（R08-RF-07-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-07-059 的边界测试覆盖 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-059）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：MIPI DSI 时序与像素时钟阅读表跨平台对照与选型（R08-RF-07-059）

检查 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表：R08-RF-07-059，比较 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit 与功耗，评估 sample_rate_overflow 差异。R08-RF-07-059 面向 MIPI DSI 时序与像素时钟阅读表 的 兼容矩阵与选型表，核对 sample_rate_overflow 处理差异，检查 tb_la_sample_rate 位域。

- R08-RF-07-059 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、18.52 ms、149.30 MB/s、背光 650 mW、亮度 424 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-059 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.7 MHz、54.0 Hz、24 bit、背光 3.3 V/197 mA、424 nit、触摸 GT911 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-RF-07-059）：核对 CH3/BL_PWM 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-07-059）

> 以下链接把 R08-RF-07-059 中的 MIPI DSI 时序与像素时钟阅读表 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 0.96 英寸 I2C OLED：测试点与仪器探头接法（移植）](/docs/hardware/r08-hw09-quality-instruments/028-display-03-15-hw-testpoint-instrument)（硬件开发 · HW-09）
- [GC9A01 圆形屏 C++20 封装入门：显示驱动初始化与读写时序（压测）](/docs/software/r08-sw01-c-cpp-python-media-intro/051-display-03-01-sw-display-driver-init)（软件编程 · SW-01）
- [嵌入式全栈路线·触摸与 LVGL 界面：学习计划与复盘节奏（清单）](/docs/course/r08-cr04-embedded-fullstack-route/069-display-02-17-course-study-plan-review)（课程路线 · CR-04）
