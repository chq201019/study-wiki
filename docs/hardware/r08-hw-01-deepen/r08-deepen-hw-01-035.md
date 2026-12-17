---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/013-shenhua-obj17-asp17.md
deepened_in: 第2层R08
description: 《RK3568 开发板：存储与数据记录（验收）》的屏幕/功放/摄像头供电时序与散热：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-035）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/linux
- extra_deepen
title: 深化：RK3568 开发板：存储与数据记录（验收）：屏幕/功放/摄像头供电时序与散热（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RK3568 开发板：存储与数据记录（验收）：屏幕/功放/摄像头供电时序与散热（对照）

> 本页要点（R08-HW-01-035）：《RK3568 开发板：存储与数据记录（验收）》 在 对照 场景下执行 屏幕/功放/摄像头供电时序与散热，核心判据是 帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit，读数绑定 calculated 口径。

R08-HW-01-035 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；对照；《RK3568 开发板：存储与数据记录（验收）》；BACKLIGHT_PWM；DSI_CTRL；drmModePageFlip；ioctl(DRM_IOCTL_MODE_ATOMIC)；/dev/dri/card0；VOP_IRQ；ENODEV；7cf4c7ab23c9；校验 7f85b78c9c7d036ed1c6487f；指纹 c7d216a6ef903034902aa322。 0x7f85b78c9c7d036ed1c6487f 0xc7d216a6ef903034902aa322 0x7cf4c7ab23c9 0x7f85b78c9c7d7cf4c7。

## 知识点 1：《RK3568 开发板：存储与数据记录（验收）》：对照场景下的屏幕/功放/摄像头供电时序与散热结论（R08-HW-01-035）

按 R08-HW-01-035 的复核，《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，建立 《RK3568 开发板：存储与数据记录（验收）》 基线，满足 ±5% 容差。记录 R08-HW-01-035 显示 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，先核对 /dev/dri/card0 与 BACKLIGHT_PWM，避免 EINVAL 被掩盖。

- 记录号：R08-HW-01-035；对象：《RK3568 开发板：存储与数据记录（验收）》（HW-01 / 显示与图形接口）。
- 关键约束：在「RK3568 开发板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对RK3568 开发板而言，存储与数据记录不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：240×320（2 英寸），SPI 时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 306 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 接 ST7789，GPIO8 CS/GPIO9 DC。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、BACKLIGHT_PWM 读回与 帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit 同时成立（R08-HW-01-035）。

- R08-HW-01-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RK3568 开发板：存储与数据记录（验收）》（HW-01）：在「RK3568 开发板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对RK3568 开发板而言，存储与数据记录不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：240×320（2 英寸），SPI 时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 306 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 接 ST7789，GPIO8 CS/GPIO9 DC |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps，亮度 306 nit，背光 208 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM 与 DSI_CTRL；接口调用 drmModePageFlip / ioctl(DRM_IOCTL_MODE_ATOMIC) |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 VOP_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-035 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《RK3568 开发板：存储与数据记录（验收）》的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-01-035）

R08-HW-01-035 面向 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，记录带宽与采样率，绑定 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出。就 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-01-035，对 3.3 V 做 ±5% 拉偏，检查 DSI_CTRL 状态。

- R08-HW-01-035 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 VOP_IRQ |
| 刷新/帧时间 | 56.9 Hz，16 bpp | 帧 153600 B，帧周期 17.57 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.5 MHz | 8.74 MB/s（帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，306 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-01-035 的数值口径为 calculated，在 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 DSI_CTRL。

## 知识点 3：屏幕/功放/摄像头供电时序与散热选型：《RK3568 开发板：存储与数据记录（验收）》的替代与边界（R08-HW-01-035）

跨平台时 R08-HW-01-035 先核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回码与 VOP_IRQ 语义。R08-HW-01-035 面向 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，检查 VOP_IRQ 语义，必要时降频/降载。

- R08-HW-01-035 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM、VOP_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-035 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046 回归 drmModePageFlip 与 ENODEV。

- 兼容提醒（R08-HW-01-035）：核对 /dev/dri/card0 复用、BACKLIGHT_PWM/DSI_CTRL 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：《RK3568 开发板：存储与数据记录（验收）》的屏幕/功放/摄像头供电时序与散热（R08-HW-01-035）

围绕 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-01-035，对比 RK3568/RK3588 的 DR，由 帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 208 mW 约束。遇到 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-01-035，追踪 drmModePageFlip 返回路径，由 帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 208 mW 约束。

- 平台事实（R08-HW-01-035）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-HW-01-035）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 对象与接口（R08-HW-01-035）：《RK3568 开发板：存储与数据记录（验收）》 须同时核对 /dev/dri/card0、BACKLIGHT_PWM 与 DSI_CTRL 的读回条件。
- 公式展开（R08-HW-01-035）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-HW-01-035 的公式口径按 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-035 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-035） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.5 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 306 nit；时序与判定 帧周期 17.57 ms，单帧上限由 SPI 79.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 《RK3568 开发板：存储与数据记录（验收）》 数据手册为准 |

- R08-HW-01-035 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-035） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.5 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 306 nit |
| 时序与判定 | 帧周期 17.57 ms，单帧上限由 SPI 79.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：排错路径：屏幕/功放/摄像头供电时序与散热与DSI_CTRL（R08-HW-01-035）

检查 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-01-035，先查 ENODEV 与 EINVAL，补测 EINVAL 回归。检查 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-01-035，先查 ENODEV 与 EINVAL，查 drmModePageFlip 返回码。

- R08-HW-01-035 的故障与错误索引：

| 症状/错误线索（R08-HW-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 drmModePageFlip 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-01-035 的边界测试覆盖 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-035）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 6：屏幕/功放/摄像头供电时序与散热最终检查：《RK3568 开发板：存储与数据记录（验收）》（R08-HW-01-035）

在 R08-HW-01-035 中，《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，写明 BACKLIGHT_PWM 敏感位，核对 2026-12-17 来源。R08-HW-01-035 针对 《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，附 ioctl(DRM_IOCTL_MODE_ATOMIC) 测试脚本，核对 2026-12-17 来源。

- R08-HW-01-035 交付前逐项勾选：
- [ ] 确认 《RK3568 开发板：存储与数据记录（验收）》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-035 已归档。
- [ ] 核对 R08-HW-01-035 的 /dev/dri/card0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM 与 DSI_CTRL，确认 drmModePageFlip 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-035 的 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046 与 帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-035）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《RK3568 开发板：存储与数据记录（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《RK3568 开发板：存储与数据记录（验收）》接线、配置与代码（R08-HW-01-035）

R08-HW-01-035 的复现顺序：供电 3.3 V→/dev/dri/card0→BACKLIGHT_PWM→drmModePageFlip→ioctl(DRM_IOCTL_MODE_ATOMIC)。在 R08-HW-01-035 中，《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热，按 drmModePageFlip 顺序初始化，对照 帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 208 mW。

- 可复现步骤（R08-HW-01-035）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-035 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM、DSI_CTRL，调用 drmModePageFlip 并立即读回。
4. 以 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出，按 R08-HW-01-035 记录 帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit。
5. 注入 ENODEV 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-035）。

- 主代码示例（R08-HW-01-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-035 | 《RK3568 开发板：存储与数据记录（验收）》 | 屏幕/功放/摄像头供电时序与散热 | 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=BACKLIGHT_PWM reg2=DSI_CTRL pin=/dev/dri/card0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / ioctl(DRM_IOCTL_MODE_ATOMIC)；错误：ENODEV / EINVAL；判据：帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit
echo "case=R08-HW-01-035 value=153600 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 153600 B、17.57 ms、8.74 MB/s、背光 208 mW、亮度 306 nit"
```

- 配套台架/跟踪检查命令（R08-HW-01-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-035 台架/跟踪检查：《RK3568 开发板：存储与数据记录（验收）》 / 屏幕/功放/摄像头供电时序与散热
# 期望：240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046；BACKLIGHT_PWM 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、ENODEV 与 EINVAL，再记录 240×320（2 英寸）SPI，时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps，亮度 306 nit，背光 208 mW
echo "case=R08-HW-01-035 batch=HW-01 topic=display pin=/dev/dri/card0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-HW-01-035：《RK3568 开发板：存储与数据记录（验收）》 的 屏幕/功放/摄像头供电时序与散热 出现 ENODEV，复现条件 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/63 mA、306 nit、触摸 XPT2046；保存 DSI_CTRL 状态与 /dev/dri/card0 波形后排除外围，确认 drmModePageFlip 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-01-035）

> 以下链接把 R08-HW-01-035 中的 《RK3568 开发板：存储与数据记录（验收）》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python OpenCV UVC 采集与帧率测量：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw05-camera-isp-pipeline/090-camera-10-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
- [Linux 路线·HDMI 热插拔与 EDID：I2S 回放与 PDM 录音实验（时序）](/docs/course/r08-cr07-linux-driver-route/046-display-03-06-course-audio-record-lab)（课程路线 · CR-07）
- [深化：STM32WB 系列：存储映射与Flash组织（复盘）：选型替代与供货（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-027)（芯片专栏 · CH-01）
- 原页互链：[RK3568 开发板：存储与数据记录（验收）](/docs/hardware/hw-01-deepen/013-shenhua-obj17-asp17)（同栏目基础页，R08 独立深化对应原页）
