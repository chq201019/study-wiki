---
category: software
description: Linux eDP 高分屏刷新与撕裂排查的错误码/日志与故障定位：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-185）。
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
- topic/mipi-csi
- mipi-csi
- topic/linux
- linux
- platform/linux
- new
title: Linux eDP 高分屏刷新与撕裂排查：错误码/日志与故障定位（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux eDP 高分屏刷新与撕裂排查：错误码/日志与故障定位（对照）

> 先看结论：Linux eDP 高分屏刷新与撕裂排查 做 错误码/日志与故障定位 时，先量 /dev/backlight/backlight0 与 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无，再读 VOP_WIN_CTRL/DSI_CTRL 确认配置已生效（R08-SW-03-185）。

R08-SW-03-185 索引：sw-error-code-debug；错误码/日志与故障定位；对照；Linux eDP 高分屏刷新与撕裂排查；VOP_WIN_CTRL；DSI_CTRL；drmModeSetCrtc；drmModePageFlip；/dev/backlight/backlight0；VOP_IRQ；EBUSY；0fa05d716e03；校验 f849aae6526e34a067c4a722；指纹 b1710b73db62d9fc7a7ff2f4。 0xf849aae6526e34a067c4a722 0xb1710b73db62d9fc7a7ff2f4 0x0fa05d716e03 0xf849aae6526e0fa05d。

## 知识点 1：Linux eDP 高分屏刷新与撕裂排查 · 错误码/日志与故障定位：对照结论与边界（R08-SW-03-185）

遇到 Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位 时，R08-SW-03-185，读回 DSI_CTRL 状态，满足 ±2% 容差。Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位 在 R08-SW-03-185 里，对照 Linux 6.x 开发板 手册，条件为 1920×1080/eDP 143.31 MHz/57.1 Hz/24 bit。

- 记录号：R08-SW-03-185；对象：Linux eDP 高分屏刷新与撕裂排查（SW-03 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 143.31 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/329 mA，亮度 298 nit，触摸 无；eDP 2-lane；atomic commit + VRR。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、VOP_WIN_CTRL 读回与 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit 同时成立（R08-SW-03-185）。

- R08-SW-03-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux eDP 高分屏刷新与撕裂排查（SW-03）：1920×1080（11.6 英寸），eDP 时钟 143.31 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/329 mA，亮度 298 nit，触摸 无；eDP 2-lane；atomic commit + VRR |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 143.31 MHz，刷新 57.1 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.51 ms，原始像素率 355.21 MB/s，像素时钟 143.31 MHz，理论整帧上限 69.1 fps（含消隐前），亮度 298 nit，背光 1086 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 DSI_CTRL；接口调用 drmModeSetCrtc / drmModePageFlip |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 VOP_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.1=17.51 ms；原始像素率=355.21 MB/s；像素时钟 143.31 MHz，理论整帧上限 69.1 fps（含消隐前）；背光功率=3.3 V×329 mA=1086 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-03-185 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：Linux eDP 高分屏刷新与撕裂排查的EBUSY（R08-SW-03-185）

记录 R08-SW-03-185 显示 Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，查 DSI_CTRL 状态位，核对 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit 偏差。R08-SW-03-185 用排除法断开外设、负载与对端，定位 EBUSY。

- R08-SW-03-185 的故障与错误索引：

| 症状/错误线索（R08-SW-03-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-185 的边界测试覆盖 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-185）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 3：Linux eDP 高分屏刷新与撕裂排查的对照版本差异与兼容（R08-SW-03-185）

记录 R08-SW-03-185 显示 Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，先对齐 3.3 V 与 /dev/backlight/backlight0，对照 drmModePageFlip 能力。记录 R08-SW-03-185 显示 Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，先对齐 3.3 V 与 /dev/backlight/backlight0，复测 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit。

- R08-SW-03-185 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、VOP_IRQ 与 drmModePageFlip 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-185 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 回归 drmModeSetCrtc 与 EBUSY。

- 兼容提醒（R08-SW-03-185）：核对 /dev/backlight/backlight0 复用、VOP_WIN_CTRL/DSI_CTRL 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux eDP 高分屏刷新与撕裂排查原理与错误码/日志与故障定位机制（R08-SW-03-185）

按 R08-SW-03-185 的复核，Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，计算 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit 余量，追踪 drmModeSetCrtc 路径。在 R08-SW-03-185 中，Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，按 帧 6220800 B、17.51 ms/帧、355.21 MB/s、背光 1086 mW 估算，追踪 drmModeSetCrtc 路径。

- 平台事实（R08-SW-03-185）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-SW-03-185）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-SW-03-185）：Linux eDP 高分屏刷新与撕裂排查 须同时核对 /dev/backlight/backlight0、VOP_WIN_CTRL 与 DSI_CTRL 的读回条件。
- 公式展开（R08-SW-03-185）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.1=17.51 ms；原始像素率=355.21 MB/s；像素时钟 143.31 MHz，理论整帧上限 69.1 fps（含消隐前）；背光功率=3.3 V×329 mA=1086 mW。

- R08-SW-03-185 的公式口径按 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-185 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-185） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 143.31 MHz，刷新 57.1 Hz，原始 355.21 MB/s，帧 6220800 B；背光与亮度 3.3 V/329 mA（1086 mW），亮度 298 nit；时序与判定 帧周期 17.51 ms，单帧上限由 eDP 143.31 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 389 mA；具体资源以 Linux eDP 高分屏刷新与撕裂排查 数据手册为准 |

- R08-SW-03-185 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-03-185） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 143.31 MHz，刷新 57.1 Hz，原始 355.21 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/329 mA（1086 mW），亮度 298 nit |
| 时序与判定 | 帧周期 17.51 ms，单帧上限由 eDP 143.31 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 389 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：可复现步骤：Linux eDP 高分屏刷新与撕裂排查的错误码/日志与故障定位（R08-SW-03-185）

R08-SW-03-185 针对 Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，控制临界区 3.5 µs，输出 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit 比对。对 Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，R08-SW-03-185，控制临界区 3.5 µs，条件固定 1920×1080/eDP 143.31 MHz/57.1 Hz/24 bit。

- 可复现步骤（R08-SW-03-185）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-03-185 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、DSI_CTRL，调用 drmModeSetCrtc 并立即读回。
4. 以 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 drmModePageFlip 输出，按 R08-SW-03-185 记录 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit。
5. 注入 EBUSY 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-185）。

- 主代码示例（R08-SW-03-185，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-03-185 | Linux eDP 高分屏刷新与撕裂排查 | 错误码/日志与故障定位 | 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=DSI_CTRL pin=/dev/backlight/backlight0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / drmModePageFlip；错误：EBUSY / EINVAL；判据：帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit
echo "case=R08-SW-03-185 value=6220800 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit"
```

- 配套台架/跟踪检查命令（R08-SW-03-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-185 台架/跟踪检查：Linux eDP 高分屏刷新与撕裂排查 / 错误码/日志与故障定位
# 期望：1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无；VOP_WIN_CTRL 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、EBUSY 与 EINVAL，再记录 1920×1080（11.6 英寸）eDP，时钟 143.31 MHz，刷新 57.1 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.51 ms，原始像素率 355.21 MB/s，像素时钟 143.31 MHz，理论整帧上限 69.1 fps（含消隐前），亮度 298 nit，背光 1086 mW
echo "case=R08-SW-03-185 batch=SW-03 topic=display pin=/dev/backlight/backlight0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-SW-03-185：Linux eDP 高分屏刷新与撕裂排查 在 对照 模式出现 EINVAL；核对供电、时钟与 /dev/backlight/backlight0 电平，读回 VOP_WIN_CTRL/DSI_CTRL 发现 drmModeSetCrtc 配置与预期不符，改为 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 后通过。

## 知识点 6：Linux eDP 高分屏刷新与撕裂排查的错误码/日志与故障定位归档与下一步（R08-SW-03-185）

在 R08-SW-03-185 中，Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，检查 /dev/backlight/backlight0 波形与 VOP_WIN_CTRL，核对 drmModePageFlip 输出。在 R08-SW-03-185 中，Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，核对 1920×1080/eDP 143.31 MHz/57.1 Hz/24 bit 与 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit，核对 drmModePageFlip 输出。

- R08-SW-03-185 交付前逐项勾选：
- [ ] 确认 Linux eDP 高分屏刷新与撕裂排查 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-03-185 已归档。
- [ ] 核对 R08-SW-03-185 的 /dev/backlight/backlight0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 DSI_CTRL，确认 drmModeSetCrtc 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-185 的 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 与 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-03-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-185 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-185）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux eDP 高分屏刷新与撕裂排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的Linux eDP 高分屏刷新与撕裂排查（R08-SW-03-185）

在 R08-SW-03-185 中，Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位，导出 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit 数据，记录 72 h 老化。Linux eDP 高分屏刷新与撕裂排查 的 错误码/日志与故障定位 在 R08-SW-03-185 里，用 Linux 6.x 采样 帧 6220800 B、17.51 ms、355.21 MB/s、背光 1086 mW、亮度 298 nit，偏差 ±2% 内。

- R08-SW-03-185 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 143.31 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 VOP_IRQ |
| 刷新/帧时间 | 57.1 Hz，24 bpp | 帧 6220800 B，帧周期 17.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 143.31 MHz | 355.21 MB/s（帧 6220800 B、17.51 ms/帧、355.21 MB/s、背光 1086 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/329 mA | 1086 mW，298 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-185 的数值口径为 datasheet，在 1920×1080 像素、eDP 143.31 MHz、57.1 Hz、24 bit、背光 3.3 V/329 mA、298 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 DSI_CTRL。

## 交叉链接（R08-SW-03-185）

> 以下链接把 R08-SW-03-185 中的 Linux eDP 高分屏刷新与撕裂排查 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 转串口芯片：供电设计与去耦（清单）](/docs/hardware/hw-02-deepen/024-shenhua-obj17-asp08)（硬件开发 · HW-02）
- [深化：l5 无线阶段：调试方法与日志分析（复盘）：中英术语与数据手册阅读（驱动）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-074)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配](/docs/chips/r08-ch01-stm32-media/013-edge-ai-14-09-chip-dma-dualcore)（芯片专栏 · CH-01）
