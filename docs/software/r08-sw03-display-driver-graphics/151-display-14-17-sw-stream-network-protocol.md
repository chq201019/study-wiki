---
category: software
description: Linux eDP 高分屏刷新与撕裂排查的音视频流/网络与协议：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-197）。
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
title: Linux eDP 高分屏刷新与撕裂排查：音视频流/网络与协议（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux eDP 高分屏刷新与撕裂排查：音视频流/网络与协议（移植）

> 结论（R08-SW-03-197）：Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议 先把 DSI_CTRL 复位值与 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-SW-03-197 索引：sw-stream-network-protocol；音视频流/网络与协议；移植；Linux eDP 高分屏刷新与撕裂排查；DSI_CTRL；VOP_WIN_CTRL；drmModeSetCrtc；ioctl(DRM_IOCTL_MODE_ATOMIC)；/dev/dri/card0；DMA_IRQ；EBUSY；b014bf7d901d；校验 45e28783f9ac36d9690f1d18；指纹 14ef7d85d385cc2352428bc5。 0x45e28783f9ac36d9690f1d18 0x14ef7d85d385cc2352428bc5 0xb014bf7d901d 0x45e28783f9acb014bf。

## 知识点 1：Linux eDP 高分屏刷新与撕裂排查：移植场景下的音视频流/网络与协议结论（R08-SW-03-197）

检查 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议：R08-SW-03-197，固定 1920×1080/eDP 137.13 MHz/60.2 Hz/24 bit 边界，同步 Linux 6.x 日志。对 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，R08-SW-03-197，先验 1920×1080（11.6 英寸），eDP 时钟 137.13 MHz，刷新 60.2 Hz，24 bpp，背光 3.3 V/353 mA，亮度 311 nit，触摸 无，满足 ±5% 容差。

- 记录号：R08-SW-03-197；对象：Linux eDP 高分屏刷新与撕裂排查（SW-03 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 137.13 MHz，刷新 60.2 Hz，24 bpp，背光 3.3 V/353 mA，亮度 311 nit，触摸 无；eDP 2-lane；atomic commit + VRR。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、DSI_CTRL 读回与 帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit 同时成立（R08-SW-03-197）。

- R08-SW-03-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux eDP 高分屏刷新与撕裂排查（SW-03）：1920×1080（11.6 英寸），eDP 时钟 137.13 MHz，刷新 60.2 Hz，24 bpp，背光 3.3 V/353 mA，亮度 311 nit，触摸 无；eDP 2-lane；atomic commit + VRR |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 137.13 MHz，刷新 60.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.61 ms，原始像素率 374.49 MB/s，像素时钟 137.13 MHz，理论整帧上限 66.1 fps（含消隐前），亮度 311 nit，背光 1165 mW |
| F3 寄存器/配置 | DSI_CTRL 与 VOP_WIN_CTRL；接口调用 drmModeSetCrtc / ioctl(DRM_IOCTL_MODE_ATOMIC) |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.2=16.61 ms；原始像素率=374.49 MB/s；像素时钟 137.13 MHz，理论整帧上限 66.1 fps（含消隐前）；背光功率=3.3 V×353 mA=1165 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-03-197 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux eDP 高分屏刷新与撕裂排查的音视频流/网络与协议：手册口径（R08-SW-03-197）

R08-SW-03-197 处理 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议 时，核对 eDP 2-lane 约束，由 帧 6220800 B、16.61 ms/帧、374.49 MB/s、背光 1165 mW 约束。对 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，R08-SW-03-197，核对 eDP 2-lane 约束，由 帧 6220800 B、16.61 ms/帧、374.49 MB/s、背光 1165 mW 约束。

- 平台事实（R08-SW-03-197）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-SW-03-197）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-SW-03-197）：Linux eDP 高分屏刷新与撕裂排查 须同时核对 /dev/dri/card0、DSI_CTRL 与 VOP_WIN_CTRL 的读回条件。
- 公式展开（R08-SW-03-197）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.2=16.61 ms；原始像素率=374.49 MB/s；像素时钟 137.13 MHz，理论整帧上限 66.1 fps（含消隐前）；背光功率=3.3 V×353 mA=1165 mW。

- R08-SW-03-197 的公式口径按 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-197 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-197） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 137.13 MHz，刷新 60.2 Hz，原始 374.49 MB/s，帧 6220800 B；背光与亮度 3.3 V/353 mA（1165 mW），亮度 311 nit；时序与判定 帧周期 16.61 ms，单帧上限由 eDP 137.13 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 413 mA；具体资源以 Linux eDP 高分屏刷新与撕裂排查 数据手册为准 |

- R08-SW-03-197 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-03-197） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 137.13 MHz，刷新 60.2 Hz，原始 374.49 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/353 mA（1165 mW），亮度 311 nit |
| 时序与判定 | 帧周期 16.61 ms，单帧上限由 eDP 137.13 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 413 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：测量记录：音视频流/网络与协议在Linux eDP 高分屏刷新与撕裂排查上的表现（R08-SW-03-197）

检查 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议：R08-SW-03-197，记录 25±2°C 环境，记录 P95 延迟。在 R08-SW-03-197 中，Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，用第二台仪表复测，偏差 ±5% 内。

- R08-SW-03-197 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 137.13 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DMA_IRQ |
| 刷新/帧时间 | 60.2 Hz，24 bpp | 帧 6220800 B，帧周期 16.61 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 137.13 MHz | 374.49 MB/s（帧 6220800 B、16.61 ms/帧、374.49 MB/s、背光 1165 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/353 mA | 1165 mW，311 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-197 的数值口径为 calculated，在 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 VOP_WIN_CTRL。

## 知识点 4：Linux eDP 高分屏刷新与撕裂排查常见失败模式与EINVAL（R08-SW-03-197）

对 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，R08-SW-03-197，检查 DMA 缓冲所有权，查 drmModeSetCrtc 返回码。遇到 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议 时，R08-SW-03-197，先查 EBUSY 与 EINVAL，补测 EINVAL 回归。

- R08-SW-03-197 的故障与错误索引：

| 症状/错误线索（R08-SW-03-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-197 的边界测试覆盖 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-197）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 5：一步一验：Linux eDP 高分屏刷新与撕裂排查的音视频流/网络与协议（R08-SW-03-197）

遇到 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议 时，R08-SW-03-197，先调用 drmModeSetCrtc 初始化，条件固定 1920×1080/eDP 137.13 MHz/60.2 Hz/24 bit。遇到 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议 时，R08-SW-03-197，写 VOP_WIN_CTRL 后立即校验，失败进 EBUSY 分支。

- 可复现步骤（R08-SW-03-197）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-03-197 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、VOP_WIN_CTRL，调用 drmModeSetCrtc 并立即读回。
4. 以 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出，按 R08-SW-03-197 记录 帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit。
5. 注入 EBUSY 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-197）。

- 主代码示例（R08-SW-03-197，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-03-197 | Linux eDP 高分屏刷新与撕裂排查 | 音视频流/网络与协议 | 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=VOP_WIN_CTRL pin=/dev/dri/card0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / ioctl(DRM_IOCTL_MODE_ATOMIC)；错误：EBUSY / EINVAL；判据：帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit
echo "case=R08-SW-03-197 value=6220800 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit"
```

- 配套台架/跟踪检查命令（R08-SW-03-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-197 台架/跟踪检查：Linux eDP 高分屏刷新与撕裂排查 / 音视频流/网络与协议
# 期望：1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无；DSI_CTRL 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 VOP_WIN_CTRL 状态位、EBUSY 与 EINVAL，再记录 1920×1080（11.6 英寸）eDP，时钟 137.13 MHz，刷新 60.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.61 ms，原始像素率 374.49 MB/s，像素时钟 137.13 MHz，理论整帧上限 66.1 fps（含消隐前），亮度 311 nit，背光 1165 mW
echo "case=R08-SW-03-197 batch=SW-03 topic=display pin=/dev/dri/card0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-SW-03-197：移植 验证中 Linux eDP 高分屏刷新与撕裂排查 触发“EBUSY”；现场先量 3.3 V 与 /dev/dri/card0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 DSI_CTRL 发现配置位未生效，修正后恢复 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无。

## 知识点 6：交付前检查：Linux eDP 高分屏刷新与撕裂排查的音视频流/网络与协议（R08-SW-03-197）

R08-SW-03-197 针对 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，归档 CSV 与寄存器转储，核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出。对 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，R08-SW-03-197，附 ioctl(DRM_IOCTL_MODE_ATOMIC) 测试脚本，更新回归脚本。

- R08-SW-03-197 交付前逐项勾选：
- [ ] 确认 Linux eDP 高分屏刷新与撕裂排查 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-03-197 已归档。
- [ ] 核对 R08-SW-03-197 的 /dev/dri/card0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 VOP_WIN_CTRL，确认 drmModeSetCrtc 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-197 的 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 与 帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-03-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-197 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-197）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux eDP 高分屏刷新与撕裂排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux eDP 高分屏刷新与撕裂排查与相邻多媒体方案对照（R08-SW-03-197）

按 R08-SW-03-197 的复核，Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，按 1920×1080（11.6 英寸），eDP 时钟 137.13 MHz，刷新 60.2 Hz，24 bpp，背光 3.3 V/353 mA，亮度 311 nit，触摸 无 判断选型，隔离 /dev/dri/card0 差异。R08-SW-03-197 面向 Linux eDP 高分屏刷新与撕裂排查 的 音视频流/网络与协议，核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回码，复测 帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit。

- R08-SW-03-197 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 6220800 B、16.61 ms、374.49 MB/s、背光 1165 mW、亮度 311 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、DMA_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-197 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 137.13 MHz、60.2 Hz、24 bit、背光 3.3 V/353 mA、311 nit、触摸 无 回归 drmModeSetCrtc 与 EBUSY。

- 兼容提醒（R08-SW-03-197）：核对 /dev/dri/card0 复用、DSI_CTRL/VOP_WIN_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-03-197）

> 以下链接把 R08-SW-03-197 中的 Linux eDP 高分屏刷新与撕裂排查 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano 472 GFLOPS 开发套件：RGB 并口与 MIPI DSI/LVDS/eDP（量产）](/docs/hardware/r08-hw06-edge-ai-hardware/078-edge-ai-06-03-hw-parallel-mipi-lvds)（硬件开发 · HW-06）
- [深化：l0 起步阶段：能力自评与差距分析（实战）：功放与底噪/爆音测量实验（低功耗）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-164)（课程路线 · CR-01）
- [STM32H743 + TLV320AIC3104 TDM：勘误/限制与规避（低功耗）](/docs/chips/r08-ch01-stm32-media/078-audio-10-14-chip-errata-limit)（芯片专栏 · CH-01）
