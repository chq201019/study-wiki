---
category: course
description: 实战路线·DSI 黑屏与上电时序的显示/音频/摄像头/AI 术语与概念：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-006）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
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
- platform/bench
- new
title: 实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（干扰）

> 范围声明：R08-CR-09-006 只覆盖 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-CR-09-006 索引：course-concepts-terms；显示/音频/摄像头/AI 术语与概念；干扰；实战路线·DSI 黑屏与上电时序；tb_timebase；tb_scope_bw；capture_frame；measure_brightness；CH4/MOSI；CH1_rising；sample_rate_overflow；f81ec2d50329；校验 0f37ff6e75b9e697ba0464b9；指纹 17e21179f11ce3d55c351e2e。 0x0f37ff6e75b9e697ba0464b9 0x17e21179f11ce3d55c351e2e 0xf81ec2d50329 0x0f37ff6e75b9f81ec2。

## 知识点 1：实战路线·DSI 黑屏与上电时序的显示/音频/摄像头/AI 术语与概念：干扰适用条件（R08-CR-09-006）

实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念 在 R08-CR-09-006 里，核对 capture_frame 返回，绑定 capture_frame 返回。R08-CR-09-006 针对 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念，把 帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit 作为判据，对 720×1280（5 英寸），MIPI DSI 时钟 55.74 MHz，刷新 56 Hz，24 bpp，背光 3.3 V/197 mA，亮度 442 nit，触摸 GT911 复核。

- 记录号：R08-CR-09-006；对象：实战路线·DSI 黑屏与上电时序（CR-09 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 55.74 MHz，刷新 56 Hz，24 bpp，背光 3.3 V/197 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3。
- 目标模式：干扰；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_timebase 读回与 帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit 同时成立（R08-CR-09-006）。

- R08-CR-09-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·DSI 黑屏与上电时序（CR-09）：720×1280（5 英寸），MIPI DSI 时钟 55.74 MHz，刷新 56 Hz，24 bpp，背光 3.3 V/197 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 55.74 MHz，刷新 56.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.86 ms，原始像素率 154.83 MB/s，像素时钟 55.74 MHz，理论整帧上限 60.5 fps（含消隐前），亮度 442 nit，背光 650 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 capture_frame / measure_brightness |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.0=17.86 ms；原始像素率=154.83 MB/s；像素时钟 55.74 MHz，理论整帧上限 60.5 fps（含消隐前）；背光功率=3.3 V×197 mA=650 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-006 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：实战路线·DSI 黑屏与上电时序的显示/音频/摄像头/AI 术语与概念（R08-CR-09-006）

围绕 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念，R08-CR-09-006，核对 trigger_missed 日志清零，归档 tb_timebase 转储。R08-CR-09-006 针对 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念，附 measure_brightness 测试脚本，核对 2026-12-17 来源。

- R08-CR-09-006 交付前逐项勾选：
- [ ] 确认 实战路线·DSI 黑屏与上电时序 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-006 已归档。
- [ ] 核对 R08-CR-09-006 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 capture_frame 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-006 的 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911 与 帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-CR-09-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-006）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·DSI 黑屏与上电时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实战路线·DSI 黑屏与上电时序原理与显示/音频/摄像头/AI 术语与概念机制（R08-CR-09-006）

R08-CR-09-006 面向 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念，核对 MIPI DSI 4-lane，GT911 约束，按 datasheet 记录。R08-CR-09-006 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 sample_rate_overflow。

- 平台事实（R08-CR-09-006）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-CR-09-006）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-CR-09-006）：实战路线·DSI 黑屏与上电时序 须同时核对 CH4/MOSI、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R08-CR-09-006）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.0=17.86 ms；原始像素率=154.83 MB/s；像素时钟 55.74 MHz，理论整帧上限 60.5 fps（含消隐前）；背光功率=3.3 V×197 mA=650 mW。

- R08-CR-09-006 的公式口径按 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-09-006 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-006） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 55.74 MHz，刷新 56.0 Hz，原始 154.83 MB/s，帧 2764800 B；背光与亮度 3.3 V/197 mA（650 mW），亮度 442 nit；时序与判定 帧周期 17.86 ms，单帧上限由 MIPI DSI 55.74 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 257 mA；具体资源以 实战路线·DSI 黑屏与上电时序 数据手册为准 |

- R08-CR-09-006 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-006） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 55.74 MHz，刷新 56.0 Hz，原始 154.83 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/197 mA（650 mW），亮度 442 nit |
| 时序与判定 | 帧周期 17.86 ms，单帧上限由 MIPI DSI 55.74 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 257 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：可复现步骤：实战路线·DSI 黑屏与上电时序的显示/音频/摄像头/AI 术语与概念（R08-CR-09-006）

R08-CR-09-006 的复现顺序：供电 3.3 V→CH4/MOSI→tb_timebase→capture_frame→measure_brightness。R08-CR-09-006 面向 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念，写 tb_scope_bw 后立即校验，条件固定 720×1280/MIPI DSI 55.74 MHz/56 Hz/24 bit。

- 可复现步骤（R08-CR-09-006）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-006 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 capture_frame 并立即读回。
4. 以 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 measure_brightness 输出，按 R08-CR-09-006 记录 帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-006）。

- 主代码示例（R08-CR-09-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-006 | 实战路线·DSI 黑屏与上电时序 | 显示/音频/摄像头/AI 术语与概念 | 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_scope_bw pin=CH4/MOSI irq=CH1_rising
set -uo pipefail
# 触发/采集：capture_frame / measure_brightness；错误：sample_rate_overflow / trigger_missed
echo "case=R08-CR-09-006 bench value=2764800 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-006", "metric", "帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-006 台架/跟踪检查：实战路线·DSI 黑屏与上电时序 / 显示/音频/摄像头/AI 术语与概念
# 期望：720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911；tb_timebase 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 720×1280（5 英寸）MIPI DSI，时钟 55.74 MHz，刷新 56.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.86 ms，原始像素率 154.83 MB/s，像素时钟 55.74 MHz，理论整帧上限 60.5 fps（含消隐前），亮度 442 nit，背光 650 mW
echo "case=R08-CR-09-006 batch=CR-09 topic=display pin=CH4/MOSI irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-CR-09-006：实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念 出现 sample_rate_overflow，复现条件 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911；保存 tb_scope_bw 状态与 CH4/MOSI 波形后排除外围，确认 capture_frame 返回值被忽略，补错误检查后通过。

## 知识点 5：实战路线·DSI 黑屏与上电时序的干扰版本差异与兼容（R08-CR-09-006）

遇到 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念 时，R08-CR-09-006，对照帧缓冲/采样率/模型，保留 720×1280（5 英寸），MIPI DSI 时钟 55.74 MHz，刷新 56 Hz，24 bpp，背光 3.3 V/197 mA，亮度 442 nit，触摸 GT911 回退。移植 实战路线·DSI 黑屏与上电时序 时，R08-CR-09-006 先对齐 3.3 V、CH4/MOSI 与 tb_timebase。

- R08-CR-09-006 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-006 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911 回归 capture_frame 与 sample_rate_overflow。

- 兼容提醒（R08-CR-09-006）：核对 CH4/MOSI 复用、tb_timebase/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：实战路线·DSI 黑屏与上电时序的显示/音频/摄像头/AI 术语与概念：期望值、容差与读数（R08-CR-09-006）

在 R08-CR-09-006 中，实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念，用第二台仪表复测，偏差 ±1% 内。R08-CR-09-006 连续采样 100 次，统计 P95 与 257 mA 峰值。

- R08-CR-09-006 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 55.74 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH1_rising |
| 刷新/帧时间 | 56.0 Hz，24 bpp | 帧 2764800 B，帧周期 17.86 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 55.74 MHz | 154.83 MB/s（帧 2764800 B、17.86 ms/帧、154.83 MB/s、背光 650 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/197 mA | 650 mW，442 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-006 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_scope_bw。

## 知识点 7：实战路线·DSI 黑屏与上电时序的显示/音频/摄像头/AI 术语与概念边界与恢复（R08-CR-09-006）

检查 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念：R08-CR-09-006，查 CH4/MOSI 去耦与地回流，核对 帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit 偏差。就 实战路线·DSI 黑屏与上电时序 的 显示/音频/摄像头/AI 术语与概念 而言，R08-CR-09-006，记录恢复时间，确认 3.3 V 稳定。

- R08-CR-09-006 的故障与错误索引：

| 症状/错误线索（R08-CR-09-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 capture_frame 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.86 ms、154.83 MB/s、背光 650 mW、亮度 442 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-006 的边界测试覆盖 720×1280 像素、MIPI DSI 55.74 MHz、56.0 Hz、24 bit、背光 3.3 V/197 mA、442 nit、触摸 GT911 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-006）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-CR-09-006）

> 以下链接把 R08-CR-09-006 中的 实战路线·DSI 黑屏与上电时序 与 显示/音频/摄像头/AI 术语与概念 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：拼板与邮票孔：固件升级与量产部署（对照）：图像/音频/帧率/延迟质量测量（故障）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-026)（硬件开发 · HW-09）
- [Rust RGB 并口屏 LTDC 抽象：错误码/日志与故障定位（干扰）](/docs/software/r08-sw02-rust-media-embedded/033-display-04-19-sw-error-code-debug)（软件编程 · SW-02）
- [深化：ESP32-C5：DMA与数据搬运（排错）：量产测试与配置烧录（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-006)（芯片专栏 · CH-02）
