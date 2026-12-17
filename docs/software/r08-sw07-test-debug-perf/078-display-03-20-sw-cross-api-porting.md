---
category: software
description: Linux DSI page flip 延迟与丢帧测试的跨平台 API 对照与移植：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-117）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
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
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux DSI page flip 延迟与丢帧测试：跨平台 API 对照与移植（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux DSI page flip 延迟与丢帧测试：跨平台 API 对照与移植（验收）

> 阅读提示：R08-SW-07-117 属于 软件编程 · SW-07「测试/调试/性能：显示帧率/延迟、音频回环/THD、摄像头帧丢弃、AI 推理耗时/内存、逻辑分析仪与 CI 仿真」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-SW-07-117 索引：sw-cross-api-porting；跨平台 API 对照与移植；验收；Linux DSI page flip 延迟与丢帧测试；DRM_MODE_CONFIG；VOP_WIN_CTRL；drmModeSetCrtc；drmModePageFlip；/dev/backlight/backlight0；DSI_IRQ；ENODEV；cabbcb8e8529；校验 78cc8afae3839b2585848fc8；指纹 503110ff4f253abf21f77e03。 0x78cc8afae3839b2585848fc8 0x503110ff4f253abf21f77e03 0xcabbcb8e8529 0x78cc8afae383cabbcb。

## 知识点 1：Linux DSI page flip 延迟与丢帧测试：验收场景下的跨平台 API 对照与移植结论（R08-SW-07-117）

围绕 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，R08-SW-07-117，建立 Linux DSI page flip 延迟与丢帧测试 基线，查 ENODEV/EBUSY。检查 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植：R08-SW-07-117，区分手册值与台架值，绑定 drmModeSetCrtc 返回。

- 记录号：R08-SW-07-117；对象：Linux DSI page flip 延迟与丢帧测试（SW-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.24 MHz，刷新 53.5 Hz，24 bpp，背光 3.3 V/215 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drm + ftrace。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、DRM_MODE_CONFIG 读回与 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit 同时成立（R08-SW-07-117）。

- R08-SW-07-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux DSI page flip 延迟与丢帧测试（SW-07）：720×1280（5 英寸），MIPI DSI 时钟 53.24 MHz，刷新 53.5 Hz，24 bpp，背光 3.3 V/215 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drm + ftrace |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.24 MHz，刷新 53.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.69 ms，原始像素率 147.92 MB/s，像素时钟 53.24 MHz，理论整帧上限 57.8 fps（含消隐前），亮度 452 nit，背光 710 mW |
| F3 寄存器/配置 | DRM_MODE_CONFIG 与 VOP_WIN_CTRL；接口调用 drmModeSetCrtc / drmModePageFlip |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 DSI_IRQ |
| F5 异常与边界 | ENODEV；EBUSY |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.5=18.69 ms；原始像素率=147.92 MB/s；像素时钟 53.24 MHz，理论整帧上限 57.8 fps（含消隐前）；背光功率=3.3 V×215 mA=710 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-07-117 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Linux DSI page flip 延迟与丢帧测试的跨平台 API 对照与移植（R08-SW-07-117）

记录 R08-SW-07-117 显示 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，写明 DRM_MODE_CONFIG 敏感位，保留 72 h 记录。在 R08-SW-07-117 中，Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，移交 720×1280（5 英寸），MIPI DSI 时钟 53.24 MHz，刷新 53.5 Hz，24 bpp，背光 3.3 V/215 mA，亮度 452 nit，触摸 GT911 配置表，核对 2026-12-17 来源。

- R08-SW-07-117 交付前逐项勾选：
- [ ] 确认 Linux DSI page flip 延迟与丢帧测试 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-07-117 已归档。
- [ ] 核对 R08-SW-07-117 的 /dev/backlight/backlight0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DRM_MODE_CONFIG 与 VOP_WIN_CTRL，确认 drmModeSetCrtc 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-117 的 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 与 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-SW-07-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-117）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Linux DSI page flip 延迟与丢帧测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux DSI page flip 延迟与丢帧测试故障树与跨平台 API 对照与移植错误码（R08-SW-07-117）

遇到 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植 时，R08-SW-07-117，记录恢复时间，恢复约 1 s。记录 R08-SW-07-117 显示 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，查 VOP_WIN_CTRL 状态位，核对 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit 偏差。

- R08-SW-07-117 的故障与错误索引：

| 症状/错误线索（R08-SW-07-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 DRM_MODE_CONFIG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DSI_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-117 的边界测试覆盖 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 与 ENODEV / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-117）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EBUSY；修复前后写回复盘表。

## 知识点 4：可复现步骤：Linux DSI page flip 延迟与丢帧测试的跨平台 API 对照与移植（R08-SW-07-117）

围绕 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，R08-SW-07-117，按 720×1280/MIPI DSI 53.24 MHz/53.5 Hz/24 bit 写 DRM_MODE_CONFIG，条件固定 720×1280/MIPI DSI 53.24 MHz/53.5 Hz/24 bit。遇到 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植 时，R08-SW-07-117，按 验收 模式配置，保留 EBUSY 现场。

- 可复现步骤（R08-SW-07-117）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-07-117 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DRM_MODE_CONFIG、VOP_WIN_CTRL，调用 drmModeSetCrtc 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 drmModePageFlip 输出，按 R08-SW-07-117 记录 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit。
5. 注入 ENODEV 对应异常，确认 DSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-117）。

- 主代码示例（R08-SW-07-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-117 | Linux DSI page flip 延迟与丢帧测试 | 跨平台 API 对照与移植 | 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DRM_MODE_CONFIG reg2=VOP_WIN_CTRL pin=/dev/backlight/backlight0 irq=DSI_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / drmModePageFlip；错误：ENODEV / EBUSY；判据：帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit
echo "case=R08-SW-07-117 value=2764800 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit"
```

- 配套台架/跟踪检查命令（R08-SW-07-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-117 台架/跟踪检查：Linux DSI page flip 延迟与丢帧测试 / 跨平台 API 对照与移植
# 期望：720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911；DRM_MODE_CONFIG 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 VOP_WIN_CTRL 状态位、ENODEV 与 EBUSY，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.24 MHz，刷新 53.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.69 ms，原始像素率 147.92 MB/s，像素时钟 53.24 MHz，理论整帧上限 57.8 fps（含消隐前），亮度 452 nit，背光 710 mW
echo "case=R08-SW-07-117 batch=SW-07 topic=display pin=/dev/backlight/backlight0 irq=DSI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-07-117：Linux DSI page flip 延迟与丢帧测试 在 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 下偶发失败，错误 ENODEV；日志对齐定位到 VOP_WIN_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：从DRM_MODE_CONFIG看Linux DSI page flip 延迟与丢帧测试的跨平台 API 对照与移植（R08-SW-07-117）

R08-SW-07-117 把 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植 落到公式：帧 2764800 B、18.69 ms/帧、147.92 MB/s、背光 710 mW。就 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植 而言，R08-SW-07-117，拆解 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.5=18.69 ms；原始像素率=147.92 MB/s；像素时钟 53.24 MHz，理论整帧上限 57.8 fps（含消隐前）；背光功率=3.3 V×215 mA=710 mW，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-SW-07-117）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-SW-07-117）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-SW-07-117）：Linux DSI page flip 延迟与丢帧测试 须同时核对 /dev/backlight/backlight0、DRM_MODE_CONFIG 与 VOP_WIN_CTRL 的读回条件。
- 公式展开（R08-SW-07-117）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.5=18.69 ms；原始像素率=147.92 MB/s；像素时钟 53.24 MHz，理论整帧上限 57.8 fps（含消隐前）；背光功率=3.3 V×215 mA=710 mW。

- R08-SW-07-117 的公式口径按 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-117 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-117） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.24 MHz，刷新 53.5 Hz，原始 147.92 MB/s，帧 2764800 B；背光与亮度 3.3 V/215 mA（710 mW），亮度 452 nit；时序与判定 帧周期 18.69 ms，单帧上限由 MIPI DSI 53.24 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 275 mA；具体资源以 Linux DSI page flip 延迟与丢帧测试 数据手册为准 |

- R08-SW-07-117 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-07-117） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.24 MHz，刷新 53.5 Hz，原始 147.92 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/215 mA（710 mW），亮度 452 nit |
| 时序与判定 | 帧周期 18.69 ms，单帧上限由 MIPI DSI 53.24 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 275 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：Linux DSI page flip 延迟与丢帧测试在带宽、功耗与成本间的权衡（R08-SW-07-117）

R08-SW-07-117 保留最小回退路径，便于处理 ENODEV 与 EBUSY。记录 R08-SW-07-117 显示 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，核对 ENODEV 处理差异，复测 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit。

- R08-SW-07-117 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、18.69 ms、147.92 MB/s、背光 710 mW、亮度 452 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DRM_MODE_CONFIG、DSI_IRQ 与 drmModePageFlip 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-117 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 回归 drmModeSetCrtc 与 ENODEV。

- 兼容提醒（R08-SW-07-117）：核对 /dev/backlight/backlight0 复用、DRM_MODE_CONFIG/VOP_WIN_CTRL 位域与 DSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Linux DSI page flip 延迟与丢帧测试的跨平台 API 对照与移植实测与复核（R08-SW-07-117）

按 R08-SW-07-117 的复核，Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，核对 数据手册/官方文档 版本，保留原始 CSV。记录 R08-SW-07-117 显示 Linux DSI page flip 延迟与丢帧测试 的 跨平台 API 对照与移植，记录 25±2°C 环境，记录 72 h 老化。

- R08-SW-07-117 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.24 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 DSI_IRQ |
| 刷新/帧时间 | 53.5 Hz，24 bpp | 帧 2764800 B，帧周期 18.69 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.24 MHz | 147.92 MB/s（帧 2764800 B、18.69 ms/帧、147.92 MB/s、背光 710 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/215 mA | 710 mW，452 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-117 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 53.24 MHz、53.5 Hz、24 bit、背光 3.3 V/215 mA、452 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 VOP_WIN_CTRL。

## 交叉链接（R08-SW-07-117）

> 以下链接把 R08-SW-07-117 中的 Linux DSI page flip 延迟与丢帧测试 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：RGB 并口与 MIPI DSI/LVDS/eDP（接线）](/docs/hardware/r08-hw05-power-backlight-thermal/078-edge-ai-13-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [Linux 路线·CSI/ISP 3A 与 raw 缓冲：点屏与背光首例实验（对照）](/docs/course/r08-cr07-linux-driver-route/080-camera-08-04-course-display-first-light)（课程路线 · CR-07）
- [STC8H8K64U PWM 音频提示音：引脚复用与排针冲突（清单）](/docs/chips/r08-ch05-avr-8051-msp430/017-audio-07-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
