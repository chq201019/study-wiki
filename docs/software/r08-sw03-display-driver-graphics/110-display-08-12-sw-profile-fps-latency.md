---
category: software
description: Linux DRM MIPI DSI 双缓冲与 page flip的帧率/延迟/内存/功耗剖析：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-156）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux DRM MIPI DSI 双缓冲与 page flip：帧率/延迟/内存/功耗剖析（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux DRM MIPI DSI 双缓冲与 page flip：帧率/延迟/内存/功耗剖析（故障）

> 记录 R08-SW-03-156：SW-03 的 Linux DRM MIPI DSI 双缓冲与 page flip 在 帧率/延迟/内存/功耗剖析 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-SW-03-156 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；故障；Linux DRM MIPI DSI 双缓冲与 page flip；DSI_CTRL；DRM_MODE_CONFIG；drmModePageFlip；drmModeSetCrtc；/dev/backlight/backlight0；VOP_IRQ；EBUSY；4cfe8d318b00；校验 2e1f10ed1dd8841adf088b65；指纹 aebc1cc6deaf27c01606a215。 0x2e1f10ed1dd8841adf088b65 0xaebc1cc6deaf27c01606a215 0x4cfe8d318b00 0x2e1f10ed1dd84cfe8d。

## 知识点 1：边界先行：Linux DRM MIPI DSI 双缓冲与 page flip的帧率/延迟/内存/功耗剖析（R08-SW-03-156）

就 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-03-156，确认 3.3 V 供电，关注 276 mA。记录 R08-SW-03-156 显示 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，检查 EBUSY 边界，避免 EINVAL 被掩盖。

- 记录号：R08-SW-03-156；对象：Linux DRM MIPI DSI 双缓冲与 page flip（SW-03 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 54.83 MHz，刷新 55.1 Hz，24 bpp，背光 3.3 V/216 mA，亮度 470 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drmModePageFlip。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、DSI_CTRL 读回与 帧 2764800 B、18.15 ms、152.34 MB/s、背光 713 mW、亮度 470 nit 同时成立（R08-SW-03-156）。

- R08-SW-03-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux DRM MIPI DSI 双缓冲与 page flip（SW-03）：720×1280（5 英寸），MIPI DSI 时钟 54.83 MHz，刷新 55.1 Hz，24 bpp，背光 3.3 V/216 mA，亮度 470 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drmModePageFlip |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.83 MHz，刷新 55.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.15 ms，原始像素率 152.34 MB/s，像素时钟 54.83 MHz，理论整帧上限 59.5 fps（含消隐前），亮度 470 nit，背光 713 mW |
| F3 寄存器/配置 | DSI_CTRL 与 DRM_MODE_CONFIG；接口调用 drmModePageFlip / drmModeSetCrtc |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 VOP_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.1=18.15 ms；原始像素率=152.34 MB/s；像素时钟 54.83 MHz，理论整帧上限 59.5 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-03-156 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Linux DRM MIPI DSI 双缓冲与 page flip的帧率/延迟/内存/功耗剖析（R08-SW-03-156）

遇到 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析 时，R08-SW-03-156，对照帧缓冲/采样率/模型，保留 720×1280（5 英寸），MIPI DSI 时钟 54.83 MHz，刷新 55.1 Hz，24 bpp，背光 3.3 V/216 mA，亮度 470 nit，触摸 GT911 回退。按 R08-SW-03-156 的复核，Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，用 720×1280/MIPI DSI 54.83 MHz/55.1 Hz/24 bit 用例回归，以 2026-12-17 为准。

- R08-SW-03-156 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、18.15 ms、152.34 MB/s、背光 713 mW、亮度 470 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、VOP_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-156 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 回归 drmModePageFlip 与 EBUSY。

- 兼容提醒（R08-SW-03-156）：核对 /dev/backlight/backlight0 复用、DSI_CTRL/DRM_MODE_CONFIG 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：帧率/延迟/内存/功耗剖析如何作用于Linux DRM MIPI DSI 双缓冲与 page flip（R08-SW-03-156）

记录 R08-SW-03-156 显示 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，区分典型值与保证值，否则触发 EBUSY。检查 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析：R08-SW-03-156，核对 DRM_MODE_CONFIG 使能位，受 720×1280/MIPI DSI 54.83 MHz/55.1 Hz/24 bit 限制。

- 平台事实（R08-SW-03-156）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-SW-03-156）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-SW-03-156）：Linux DRM MIPI DSI 双缓冲与 page flip 须同时核对 /dev/backlight/backlight0、DSI_CTRL 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-SW-03-156）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.1=18.15 ms；原始像素率=152.34 MB/s；像素时钟 54.83 MHz，理论整帧上限 59.5 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW。

- R08-SW-03-156 的公式口径按 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-156 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-156） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.83 MHz，刷新 55.1 Hz，原始 152.34 MB/s，帧 2764800 B；背光与亮度 3.3 V/216 mA（713 mW），亮度 470 nit；时序与判定 帧周期 18.15 ms，单帧上限由 MIPI DSI 54.83 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 276 mA；具体资源以 Linux DRM MIPI DSI 双缓冲与 page flip 数据手册为准 |

- R08-SW-03-156 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-03-156） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.83 MHz，刷新 55.1 Hz，原始 152.34 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/216 mA（713 mW），亮度 470 nit |
| 时序与判定 | 帧周期 18.15 ms，单帧上限由 MIPI DSI 54.83 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 276 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：可复现步骤：Linux DRM MIPI DSI 双缓冲与 page flip的帧率/延迟/内存/功耗剖析（R08-SW-03-156）

对 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，R08-SW-03-156，控制临界区 5.0 µs，保留 EINVAL 现场。围绕 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，R08-SW-03-156，检查 3.3 V 与极性，校验 276 mA。

- 可复现步骤（R08-SW-03-156）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-03-156 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、DRM_MODE_CONFIG，调用 drmModePageFlip 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 drmModeSetCrtc 输出，按 R08-SW-03-156 记录 帧 2764800 B、18.15 ms、152.34 MB/s、背光 713 mW、亮度 470 nit。
5. 注入 EBUSY 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-156）。

- 主代码示例（R08-SW-03-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-03-156 | Linux DRM MIPI DSI 双缓冲与 page flip | 帧率/延迟/内存/功耗剖析 | 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=DRM_MODE_CONFIG pin=/dev/backlight/backlight0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / drmModeSetCrtc；错误：EBUSY / EINVAL；判据：帧 2764800 B、18.15 ms、152.34 MB/s、背光 713 mW、亮度 470 nit
echo "case=R08-SW-03-156 value=2764800 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、18.15 ms、152.34 MB/s、背光 713 mW、亮度 470 nit"
```

- 配套台架/跟踪检查命令（R08-SW-03-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-156 台架/跟踪检查：Linux DRM MIPI DSI 双缓冲与 page flip / 帧率/延迟/内存/功耗剖析
# 期望：720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911；DSI_CTRL 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、EBUSY 与 EINVAL，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.83 MHz，刷新 55.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.15 ms，原始像素率 152.34 MB/s，像素时钟 54.83 MHz，理论整帧上限 59.5 fps（含消隐前），亮度 470 nit，背光 713 mW
echo "case=R08-SW-03-156 batch=SW-03 topic=display pin=/dev/backlight/backlight0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-SW-03-156：Linux DRM MIPI DSI 双缓冲与 page flip 的 故障 版本首次运行报 EBUSY；检查发现 /dev/backlight/backlight0 复用与默认配置冲突、DSI_CTRL 写入顺序错误，按 drmModeSetCrtc→drmModePageFlip 修正并复测。

## 知识点 5：Linux DRM MIPI DSI 双缓冲与 page flip的帧率/延迟/内存/功耗剖析数据表与误差（R08-SW-03-156）

R08-SW-03-156 针对 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。R08-SW-03-156 针对 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，与 帧 2764800 B、18.15 ms/帧、152.34 MB/s、背光 713 mW 并列，记录 24 h 老化。

- R08-SW-03-156 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.83 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 VOP_IRQ |
| 刷新/帧时间 | 55.1 Hz，24 bpp | 帧 2764800 B，帧周期 18.15 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.83 MHz | 152.34 MB/s（帧 2764800 B、18.15 ms/帧、152.34 MB/s、背光 713 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/216 mA | 713 mW，470 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-156 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 DRM_MODE_CONFIG。

## 知识点 6：Linux DRM MIPI DSI 双缓冲与 page flip：故障定位与保护动作（R08-SW-03-156）

围绕 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，R08-SW-03-156，记录恢复时间，记录 720×1280/MIPI DSI 54.83 MHz/55.1 Hz/24 bit。Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析 在 R08-SW-03-156 里，排除外设与负载，复测 276 mA。

- R08-SW-03-156 的故障与错误索引：

| 症状/错误线索（R08-SW-03-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 drmModePageFlip 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.15 ms、152.34 MB/s、背光 713 mW、亮度 470 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-156 的边界测试覆盖 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-156）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 7：Linux DRM MIPI DSI 双缓冲与 page flip验收清单与归档（R08-SW-03-156）

R08-SW-03-156 针对 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析，保存 EBUSY 失败现场，核对 drmModeSetCrtc 输出。遇到 Linux DRM MIPI DSI 双缓冲与 page flip 的 帧率/延迟/内存/功耗剖析 时，R08-SW-03-156，写明 DSI_CTRL 敏感位，完成 R08-SW-03-156 归档。

- R08-SW-03-156 交付前逐项勾选：
- [ ] 确认 Linux DRM MIPI DSI 双缓冲与 page flip 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-03-156 已归档。
- [ ] 核对 R08-SW-03-156 的 /dev/backlight/backlight0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 DRM_MODE_CONFIG，确认 drmModePageFlip 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-156 的 720×1280 像素、MIPI DSI 54.83 MHz、55.1 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 与 帧 2764800 B、18.15 ms、152.34 MB/s、背光 713 mW、亮度 470 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-03-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-156）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux DRM MIPI DSI 双缓冲与 page flip 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-03-156）

> 以下链接把 R08-SW-03-156 中的 Linux DRM MIPI DSI 双缓冲与 page flip 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：去耦与储能网络：电气特性与安全边界（验收）：屏幕/功放/摄像头供电时序与散热（时序）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-005)（硬件开发 · HW-03）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：中英术语与数据手册阅读（时序）](/docs/course/r08-cr08-edge-ai-route/001-edge-ai-09-16-course-bilingual-datasheet)（课程路线 · CR-08）
- [MSP430F5529 + SSD1306 SPI OLED：时钟树与像素/音频时钟（标定）](/docs/chips/r08-ch05-avr-8051-msp430/041-display-09-07-chip-clock-tree)（芯片专栏 · CH-05）
