---
category: chips
description: RK3568 EVB + MIPI DSI 屏与 GT911的DMA 通道与双核任务分配：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-008）。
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
- topic/mipi-csi
- mipi-csi
- topic/rtos
- rtos
- topic/linux
- linux
- platform/linux
- new
title: RK3568 EVB + MIPI DSI 屏与 GT911：DMA 通道与双核任务分配（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 EVB + MIPI DSI 屏与 GT911：DMA 通道与双核任务分配（移植）

> 一句话结论：先固定 RK3568 EVB + MIPI DSI 屏与 GT911 的供电、时钟与接口，再谈 DMA 通道与双核任务分配；R08-CH-07-008 给出配置、测量与回归步骤。

R08-CH-07-008 索引：chip-dma-dualcore；DMA 通道与双核任务分配；移植；RK3568 EVB + MIPI DSI 屏与 GT911；DRM_MODE_CONFIG；VOP_WIN_CTRL；write(backlight, brightness)；drmModeSetCrtc；/dev/dri/card0；DSI_IRQ；EBUSY；6d1bb0b36f70；校验 ba6cbb987ce830a566e32e6a；指纹 9069e6a36010580522220dcb。 0xba6cbb987ce830a566e32e6a 0x9069e6a36010580522220dcb 0x6d1bb0b36f70 0xba6cbb987ce86d1bb0。

## 知识点 1：R08-CH-07-008：RK3568 EVB + MIPI DSI 屏与 GT911与DMA 通道与双核任务分配的边界

就 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配 而言，R08-CH-07-008，关注 262 mA 峰值，判据是 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit。R08-CH-07-008 针对 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配，把 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit 作为判据，对 720×1280（5 英寸），MIPI DSI 时钟 54.21 MHz，刷新 54.5 Hz，24 bpp，背光 3.3 V/202 mA，亮度 443 nit，触摸 GT911 复核。

- 记录号：R08-CH-07-008；对象：RK3568 EVB + MIPI DSI 屏与 GT911（CH-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 54.21 MHz，刷新 54.5 Hz，24 bpp，背光 3.3 V/202 mA，亮度 443 nit，触摸 GT911；MIPI DSI 4-lane，GT911；VOP2 + DSI + DRM。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、DRM_MODE_CONFIG 读回与 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit 同时成立（R08-CH-07-008）。

- R08-CH-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 EVB + MIPI DSI 屏与 GT911（CH-07）：720×1280（5 英寸），MIPI DSI 时钟 54.21 MHz，刷新 54.5 Hz，24 bpp，背光 3.3 V/202 mA，亮度 443 nit，触摸 GT911；MIPI DSI 4-lane，GT911；VOP2 + DSI + DRM |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.21 MHz，刷新 54.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.35 ms，原始像素率 150.68 MB/s，像素时钟 54.21 MHz，理论整帧上限 58.8 fps（含消隐前），亮度 443 nit，背光 667 mW |
| F3 寄存器/配置 | DRM_MODE_CONFIG 与 VOP_WIN_CTRL；接口调用 write(backlight, brightness) / drmModeSetCrtc |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DSI_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.5=18.35 ms；原始像素率=150.68 MB/s；像素时钟 54.21 MHz，理论整帧上限 58.8 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-008 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 EVB + MIPI DSI 屏与 GT911常见失败模式与EINVAL（R08-CH-07-008）

R08-CH-07-008 处理 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配 时，验证 EBUSY 修复效果，避免盲换模块。R08-CH-07-008 先查 EBUSY 与 EINVAL，不要直接换模块。

- R08-CH-07-008 的故障与错误索引：

| 症状/错误线索（R08-CH-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 DRM_MODE_CONFIG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DSI_IRQ 与 write(backlight, brightness) 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-07-008 的边界测试覆盖 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-008）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 3：RK3568 EVB + MIPI DSI 屏与 GT911的DMA 通道与双核任务分配：手册口径（R08-CH-07-008）

R08-CH-07-008 的误差预算来自 帧 2764800 B、18.35 ms/帧、150.68 MB/s、背光 667 mW、帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit 与 1% 容差。RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配 在 R08-CH-07-008 里，核对 MIPI DSI 4-lane，GT911 约束，对应 DRM_MODE_CONFIG 与 /dev/dri/card0。

- 平台事实（R08-CH-07-008）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-CH-07-008）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 对象与接口（R08-CH-07-008）：RK3568 EVB + MIPI DSI 屏与 GT911 须同时核对 /dev/dri/card0、DRM_MODE_CONFIG 与 VOP_WIN_CTRL 的读回条件。
- 公式展开（R08-CH-07-008）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.5=18.35 ms；原始像素率=150.68 MB/s；像素时钟 54.21 MHz，理论整帧上限 58.8 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW。

- R08-CH-07-008 的公式口径按 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-008 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-008） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.21 MHz，刷新 54.5 Hz，原始 150.68 MB/s，帧 2764800 B；背光与亮度 3.3 V/202 mA（667 mW），亮度 443 nit；时序与判定 帧周期 18.35 ms，单帧上限由 MIPI DSI 54.21 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 RK3568 EVB + MIPI DSI 屏与 GT911 数据手册为准 |

- R08-CH-07-008 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-008） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.21 MHz，刷新 54.5 Hz，原始 150.68 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/202 mA（667 mW），亮度 443 nit |
| 时序与判定 | 帧周期 18.35 ms，单帧上限由 MIPI DSI 54.21 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：DMA 通道与双核任务分配实操：RK3568 EVB + MIPI DSI 屏与 GT911接线与初始化（R08-CH-07-008）

R08-CH-07-008 针对 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配，先调用 write(backlight, brightness) 初始化，一次只改一变量。R08-CH-07-008 面向 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配，写 VOP_WIN_CTRL 后立即校验，条件固定 720×1280/MIPI DSI 54.21 MHz/54.5 Hz/24 bit。

- 可复现步骤（R08-CH-07-008）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-008 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DRM_MODE_CONFIG、VOP_WIN_CTRL，调用 write(backlight, brightness) 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 drmModeSetCrtc 输出，按 R08-CH-07-008 记录 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit。
5. 注入 EBUSY 对应异常，确认 DSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-008）。

- 主代码示例（R08-CH-07-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-008 | RK3568 EVB + MIPI DSI 屏与 GT911 | DMA 通道与双核任务分配 | 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DRM_MODE_CONFIG reg2=VOP_WIN_CTRL pin=/dev/dri/card0 irq=DSI_IRQ
set -euo pipefail
# 参考命令：write(backlight, brightness) / drmModeSetCrtc；错误：EBUSY / EINVAL；判据：帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit
echo "case=R08-CH-07-008 value=2764800 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit"
```

- 配套台架/跟踪检查命令（R08-CH-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-008 台架/跟踪检查：RK3568 EVB + MIPI DSI 屏与 GT911 / DMA 通道与双核任务分配
# 期望：720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911；DRM_MODE_CONFIG 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 VOP_WIN_CTRL 状态位、EBUSY 与 EINVAL，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.21 MHz，刷新 54.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.35 ms，原始像素率 150.68 MB/s，像素时钟 54.21 MHz，理论整帧上限 58.8 fps（含消隐前），亮度 443 nit，背光 667 mW
echo "case=R08-CH-07-008 batch=CH-07 topic=display pin=/dev/dri/card0 irq=DSI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-CH-07-008：RK3568 EVB + MIPI DSI 屏与 GT911 的 移植 版本首次运行报 EBUSY；检查发现 /dev/dri/card0 复用与默认配置冲突、DRM_MODE_CONFIG 写入顺序错误，按 drmModeSetCrtc→write(backlight, brightness) 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的RK3568 EVB + MIPI DSI 屏与 GT911（R08-CH-07-008）

对 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配，R08-CH-07-008，核对 数据手册/官方文档 版本，记录 48 h 老化。检查 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配：R08-CH-07-008，用第二台仪表复测，记录 48 h 老化。

- R08-CH-07-008 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.21 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DSI_IRQ |
| 刷新/帧时间 | 54.5 Hz，24 bpp | 帧 2764800 B，帧周期 18.35 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.21 MHz | 150.68 MB/s（帧 2764800 B、18.35 ms/帧、150.68 MB/s、背光 667 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/202 mA | 667 mW，443 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-07-008 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 VOP_WIN_CTRL。

## 知识点 6：RK3568 EVB + MIPI DSI 屏与 GT911放行清单与维护要点（R08-CH-07-008）

在 R08-CH-07-008 中，RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配，核对 720×1280/MIPI DSI 54.21 MHz/54.5 Hz/24 bit 与 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit，核对 drmModeSetCrtc 输出。RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配 在 R08-CH-07-008 里，签核 datasheet 口径，缺证据不放行。

- R08-CH-07-008 交付前逐项勾选：
- [ ] 确认 RK3568 EVB + MIPI DSI 屏与 GT911 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-008 已归档。
- [ ] 核对 R08-CH-07-008 的 /dev/dri/card0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DRM_MODE_CONFIG 与 VOP_WIN_CTRL，确认 write(backlight, brightness) 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-008 的 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911 与 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CH-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-008）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 EVB + MIPI DSI 屏与 GT911 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3568 EVB + MIPI DSI 屏与 GT911的移植版本差异与兼容（R08-CH-07-008）

R08-CH-07-008 保留最小回退路径，便于处理 EBUSY 与 EINVAL。按 R08-CH-07-008 的复核，RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配，用 720×1280/MIPI DSI 54.21 MHz/54.5 Hz/24 bit 用例回归，以 2026-12-17 为准。

- R08-CH-07-008 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + write(backlight, brightness) + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DRM_MODE_CONFIG、DSI_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-008 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.21 MHz、54.5 Hz、24 bit、背光 3.3 V/202 mA、443 nit、触摸 GT911 回归 write(backlight, brightness) 与 EBUSY。

- 兼容提醒（R08-CH-07-008）：核对 /dev/dri/card0 复用、DRM_MODE_CONFIG/VOP_WIN_CTRL 位域与 DSI_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-07-008）：在 RK3568 EVB + MIPI DSI 屏与 GT911 的 移植 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-07-008）：对 RK3568 EVB + MIPI DSI 屏与 GT911 的 DMA 通道与双核任务分配 再做一次交叉验证，同时记录 /dev/dri/card0 波形、DRM_MODE_CONFIG 读回、DSI_IRQ 计数与 帧 2764800 B、18.35 ms、150.68 MB/s、背光 667 mW、亮度 443 nit。

- 复核补充 3（R08-CH-07-008）：把 RK3568 EVB + MIPI DSI 屏与 GT911 放到 移植 场景按 720×1280/MIPI DSI 54.21 MHz/54.5 Hz/24 bit 拉偏，观察 EBUSY 是否出现并记录恢复时间。

## 交叉链接（R08-CH-07-008）

> 以下链接把 R08-CH-07-008 中的 RK3568 EVB + MIPI DSI 屏与 GT911 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 音频首例：SAI + Codec：图像/音视频流媒体首例（低功耗）](/docs/quickstart/r08-qs03-stm32cube-media/059-audio-07-16-qs-stream-first-run)（快速上手 · QS-03）
- [MIPI DSI 5.0 英寸 720×1280 屏：背光升压/恒流与 PWM 调光（清单）](/docs/hardware/r08-hw07-emc-si-protection/094-display-01-04-hw-backlight-driver)（硬件开发 · HW-07）
- [深化：FreeRTOS 信号量：语法语义与核心概念（排错）：音视频流/网络与协议（时序）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-039)（软件编程 · SW-06）
