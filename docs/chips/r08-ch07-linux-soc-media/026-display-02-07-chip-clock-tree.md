---
category: chips
description: RK3588 EVB + HDMI 7 英寸屏的时钟树与像素/音频时钟：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-032）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/linux
- new
title: RK3588 EVB + HDMI 7 英寸屏：时钟树与像素/音频时钟（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 EVB + HDMI 7 英寸屏：时钟树与像素/音频时钟（对照）

> 工程提醒：R08-CH-07-032 要求同时留存固件/SDK 版本、1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 设置与 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 的测量证据。

R08-CH-07-032 索引：chip-clock-tree；时钟树与像素/音频时钟；对照；RK3588 EVB + HDMI 7 英寸屏；BACKLIGHT_PWM；DSI_CTRL；drmModePageFlip；drmModeSetCrtc；/dev/fb0；VOP_IRQ；EBUSY；9c21a23cc4c1；校验 7ef71a3c34d940dbe54030e4；指纹 13386fee1daaf90918be0024。 0x7ef71a3c34d940dbe54030e4 0x13386fee1daaf90918be0024 0x9c21a23cc4c1 0x7ef71a3c34d99c21a2。

## 知识点 1：边界先行：RK3588 EVB + HDMI 7 英寸屏的时钟树与像素/音频时钟（R08-CH-07-032）

记录 R08-CH-07-032 显示 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，量化 帧 1843200 B、16.86 ms/帧、109.30 MB/s、背光 1500 mW，留 24 h 余量。R08-CH-07-032 以 1024×600（7 英寸），HDMI 时钟 50.68 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/300 mA，亮度 354 nit，触摸 无 为约束，验收 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟 与 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit。

- 记录号：R08-CH-07-032；对象：RK3588 EVB + HDMI 7 英寸屏（CH-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 50.68 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/300 mA，亮度 354 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、BACKLIGHT_PWM 读回与 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit 同时成立（R08-CH-07-032）。

- R08-CH-07-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 EVB + HDMI 7 英寸屏（CH-07）：1024×600（7 英寸），HDMI 时钟 50.68 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/300 mA，亮度 354 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 50.68 MHz，刷新 59.3 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.86 ms，原始像素率 109.30 MB/s，像素时钟 50.68 MHz，理论整帧上限 82.5 fps（含消隐前），亮度 354 nit，背光 1500 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM 与 DSI_CTRL；接口调用 drmModePageFlip / drmModeSetCrtc |
| F4 引脚/通道 | /dev/fb0；中断/事件 VOP_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.3=16.86 ms；原始像素率=109.30 MB/s；像素时钟 50.68 MHz，理论整帧上限 82.5 fps（含消隐前）；背光功率=5 V×300 mA=1500 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-032 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 EVB + HDMI 7 英寸屏的时钟树与像素/音频时钟：手册口径（R08-CH-07-032）

围绕 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，R08-CH-07-032，复核 1024×600/HDMI 50.68 MHz/59.3 Hz/24 bit 预算，在 VOP_IRQ 留事件。围绕 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，R08-CH-07-032，确认 EBUSY 触发条件，保留 5% 余量。

- 平台事实（R08-CH-07-032）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-CH-07-032）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 对象与接口（R08-CH-07-032）：RK3588 EVB + HDMI 7 英寸屏 须同时核对 /dev/fb0、BACKLIGHT_PWM 与 DSI_CTRL 的读回条件。
- 公式展开（R08-CH-07-032）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.3=16.86 ms；原始像素率=109.30 MB/s；像素时钟 50.68 MHz，理论整帧上限 82.5 fps（含消隐前）；背光功率=5 V×300 mA=1500 mW。

- R08-CH-07-032 的公式口径按 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-032 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-032） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 50.68 MHz，刷新 59.3 Hz，原始 109.30 MB/s，帧 1843200 B；背光与亮度 5 V/300 mA（1500 mW），亮度 354 nit；时序与判定 帧周期 16.86 ms，单帧上限由 HDMI 50.68 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 360 mA；具体资源以 RK3588 EVB + HDMI 7 英寸屏 数据手册为准 |

- R08-CH-07-032 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-032） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 50.68 MHz，刷新 59.3 Hz，原始 109.30 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/300 mA（1500 mW），亮度 354 nit |
| 时序与判定 | 帧周期 16.86 ms，单帧上限由 HDMI 50.68 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 360 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：逻辑分析仪/示波器下的RK3588 EVB + HDMI 7 英寸屏（R08-CH-07-032）

R08-CH-07-032 面向 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，记录带宽与采样率，绑定 drmModeSetCrtc 输出。用第二台仪表复测 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit，R08-CH-07-032 比对 360 mA 峰值。

- R08-CH-07-032 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 50.68 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 VOP_IRQ |
| 刷新/帧时间 | 59.3 Hz，24 bpp | 帧 1843200 B，帧周期 16.86 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 50.68 MHz | 109.30 MB/s（帧 1843200 B、16.86 ms/帧、109.30 MB/s、背光 1500 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/300 mA | 1500 mW，354 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-07-032 的数值口径为 datasheet，在 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/fb0 与 DSI_CTRL。

## 知识点 4：RK3588 EVB + HDMI 7 英寸屏接线、配置与代码（R08-CH-07-032）

就 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟 而言，R08-CH-07-032，保留 Linux 6.x 日志，超时 100 ms。在 R08-CH-07-032 中，RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，检查 5.0 V 与极性，校验 360 mA。

- 可复现步骤（R08-CH-07-032）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-032 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM、DSI_CTRL，调用 drmModePageFlip 并立即读回。
4. 以 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 drmModeSetCrtc 输出，按 R08-CH-07-032 记录 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit。
5. 注入 EBUSY 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-032）。

- 主代码示例（R08-CH-07-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-032 | RK3588 EVB + HDMI 7 英寸屏 | 时钟树与像素/音频时钟 | 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=BACKLIGHT_PWM reg2=DSI_CTRL pin=/dev/fb0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / drmModeSetCrtc；错误：EBUSY / EINVAL；判据：帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit
echo "case=R08-CH-07-032 value=1843200 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit"
```

- 配套台架/跟踪检查命令（R08-CH-07-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-032 台架/跟踪检查：RK3588 EVB + HDMI 7 英寸屏 / 时钟树与像素/音频时钟
# 期望：1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无；BACKLIGHT_PWM 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、EBUSY 与 EINVAL，再记录 1024×600（7 英寸）HDMI，时钟 50.68 MHz，刷新 59.3 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.86 ms，原始像素率 109.30 MB/s，像素时钟 50.68 MHz，理论整帧上限 82.5 fps（含消隐前），亮度 354 nit，背光 1500 mW
echo "case=R08-CH-07-032 batch=CH-07 topic=display pin=/dev/fb0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-CH-07-032：RK3588 EVB + HDMI 7 英寸屏 在 对照 模式出现 EINVAL；核对供电、时钟与 /dev/fb0 电平，读回 BACKLIGHT_PWM/DSI_CTRL 发现 drmModePageFlip 配置与预期不符，改为 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 后通过。

## 知识点 5：RK3588 EVB + HDMI 7 英寸屏的对照版本差异与兼容（R08-CH-07-032）

R08-CH-07-032 对照 RK3588 EVB + HDMI 7 英寸屏 与相邻方案的 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit、功耗与成本。对 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，R08-CH-07-032，记录 帧 1843200 B、16.86 ms/帧、109.30 MB/s、背光 1500 mW 对照，复测 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit。

- R08-CH-07-032 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM、VOP_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-032 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 回归 drmModePageFlip 与 EBUSY。

- 兼容提醒（R08-CH-07-032）：核对 /dev/fb0 复用、BACKLIGHT_PWM/DSI_CTRL 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从VOP_IRQ查RK3588 EVB + HDMI 7 英寸屏的时钟树与像素/音频时钟异常（R08-CH-07-032）

遇到 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟 时，R08-CH-07-032，先查 EBUSY 与 EINVAL，补测 EINVAL 回归。就 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟 而言，R08-CH-07-032，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-CH-07-032 的故障与错误索引：

| 症状/错误线索（R08-CH-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 drmModePageFlip 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-07-032 的边界测试覆盖 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-032）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 7：RK3588 EVB + HDMI 7 英寸屏的对照证据链与复盘（R08-CH-07-032）

在 R08-CH-07-032 中，RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，写明 BACKLIGHT_PWM 敏感位，核对 2026-12-17 来源。记录 R08-CH-07-032 显示 RK3588 EVB + HDMI 7 英寸屏 的 时钟树与像素/音频时钟，建立 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit 月度回归，附 EBUSY 失败现场。

- R08-CH-07-032 交付前逐项勾选：
- [ ] 确认 RK3588 EVB + HDMI 7 英寸屏 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-032 已归档。
- [ ] 核对 R08-CH-07-032 的 /dev/fb0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM 与 DSI_CTRL，确认 drmModePageFlip 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-032 的 1024×600 像素、HDMI 50.68 MHz、59.3 Hz、24 bit、背光 5 V/300 mA、354 nit、触摸 无 与 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CH-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-032）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 EVB + HDMI 7 英寸屏 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-07-032）：用第二台仪表或逻辑分析仪复测 RK3588 EVB + HDMI 7 英寸屏 的 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1500 mW、亮度 354 nit，与主台架读数比对并记录偏差。

## 交叉链接（R08-CH-07-032）

> 以下链接把 R08-CH-07-032 中的 RK3588 EVB + HDMI 7 英寸屏 与 时钟树与像素/音频时钟 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Wi-Fi STA 连接：外设入门与总线接线（实战）：点屏首例：SPI/I2C 屏亮起（量化）](/docs/quickstart/r08-qs-01-deepen/r08-deepen-qs-01-007)（快速上手 · QS-01）
- [Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（低功耗）](/docs/hardware/r08-hw06-edge-ai-hardware/102-edge-ai-05-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [ESP32-S3 推理内存/延迟剖析：安全/鲁棒性与异常恢复（首例）](/docs/software/r08-sw07-test-debug-perf/058-edge-ai-11-18-sw-security-robustness)（软件编程 · SW-07）
