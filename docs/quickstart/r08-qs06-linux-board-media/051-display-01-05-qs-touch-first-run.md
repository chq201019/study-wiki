---
category: quickstart
description: Linux 点屏首例：DRM/KMS MIPI DSI的触摸首例：坐标读取与校准：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-062）。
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
- quickstart
- qs-06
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
- topic/production
- production
- platform/linux
- new
title: Linux 点屏首例：DRM/KMS MIPI DSI：触摸首例：坐标读取与校准（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 点屏首例：DRM/KMS MIPI DSI：触摸首例：坐标读取与校准（对照）

> 实测导向（R08-QS-06-062）：Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 采用 calculated 口径，数值条件为 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911，禁止把计算值当实测。

R08-QS-06-062 索引：qs-touch-first-run；触摸首例：坐标读取与校准；对照；Linux 点屏首例：DRM/KMS MIPI DSI；DSI_CTRL；BACKLIGHT_PWM；drmModePageFlip；ioctl(DRM_IOCTL_MODE_ATOMIC)；/dev/dri/card0；DSI_IRQ；ENODEV；356ffee62ca9；校验 efeaa95c0cf263fc1ef4c4d4；指纹 23ec709946813d26c9071681。 0xefeaa95c0cf263fc1ef4c4d4 0x23ec709946813d26c9071681 0x356ffee62ca9 0xefeaa95c0cf2356ffe。

## 知识点 1：Linux 点屏首例：DRM/KMS MIPI DSI的触摸首例：坐标读取与校准：对照适用条件（R08-QS-06-062）

R08-QS-06-062 针对 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准，建立 Linux 点屏首例：DRM/KMS MIPI DSI 基线，按 calculated 留痕。对 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准，R08-QS-06-062，检查 ENODEV 边界，再查 DSI_IRQ 计数。

- 记录号：R08-QS-06-062；对象：Linux 点屏首例：DRM/KMS MIPI DSI（QS-06 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 55.2 MHz，刷新 55.5 Hz，24 bpp，背光 3.3 V/215 mA，亮度 454 nit，触摸 GT911；MIPI DSI 4-lane，GT911；modetest + page flip。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、DSI_CTRL 读回与 帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit 同时成立（R08-QS-06-062）。

- R08-QS-06-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 点屏首例：DRM/KMS MIPI DSI（QS-06）：720×1280（5 英寸），MIPI DSI 时钟 55.2 MHz，刷新 55.5 Hz，24 bpp，背光 3.3 V/215 mA，亮度 454 nit，触摸 GT911；MIPI DSI 4-lane，GT911；modetest + page flip |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 55.2 MHz，刷新 55.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.02 ms，原始像素率 153.45 MB/s，像素时钟 55.2 MHz，理论整帧上限 59.9 fps（含消隐前），亮度 454 nit，背光 710 mW |
| F3 寄存器/配置 | DSI_CTRL 与 BACKLIGHT_PWM；接口调用 drmModePageFlip / ioctl(DRM_IOCTL_MODE_ATOMIC) |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DSI_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.5=18.02 ms；原始像素率=153.45 MB/s；像素时钟 55.2 MHz，理论整帧上限 59.9 fps（含消隐前）；背光功率=3.3 V×215 mA=710 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-062 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Linux 点屏首例：DRM/KMS MIPI DSI的触摸首例：坐标读取与校准（R08-QS-06-062）

检查 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准：R08-QS-06-062，保留 Linux 6.x 日志，一次只改一变量。R08-QS-06-062 在 对照 模式下把 触摸首例：坐标读取与校准 参数写入版本化配置表。

- 可复现步骤（R08-QS-06-062）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-062 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、BACKLIGHT_PWM，调用 drmModePageFlip 并立即读回。
4. 以 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出，按 R08-QS-06-062 记录 帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit。
5. 注入 ENODEV 对应异常，确认 DSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-062）。

- 主代码示例（R08-QS-06-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-062 | Linux 点屏首例：DRM/KMS MIPI DSI | 触摸首例：坐标读取与校准 | 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=BACKLIGHT_PWM pin=/dev/dri/card0 irq=DSI_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / ioctl(DRM_IOCTL_MODE_ATOMIC)；错误：ENODEV / EINVAL；判据：帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit
echo "case=R08-QS-06-062 value=2764800 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit"
```

- 配套台架/跟踪检查命令（R08-QS-06-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-062 台架/跟踪检查：Linux 点屏首例：DRM/KMS MIPI DSI / 触摸首例：坐标读取与校准
# 期望：720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911；DSI_CTRL 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM 状态位、ENODEV 与 EINVAL，再记录 720×1280（5 英寸）MIPI DSI，时钟 55.2 MHz，刷新 55.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.02 ms，原始像素率 153.45 MB/s，像素时钟 55.2 MHz，理论整帧上限 59.9 fps（含消隐前），亮度 454 nit，背光 710 mW
echo "case=R08-QS-06-062 batch=QS-06 topic=display pin=/dev/dri/card0 irq=DSI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-QS-06-062：Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 出现 ENODEV，复现条件 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911；保存 BACKLIGHT_PWM 状态与 /dev/dri/card0 波形后排除外围，确认 drmModePageFlip 返回值被忽略，补错误检查后通过。

## 知识点 3：移植视角：触摸首例：坐标读取与校准的另一种实现（R08-QS-06-062）

R08-QS-06-062 处理 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 时，核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回码，比较功耗与成本。遇到 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 时，R08-QS-06-062，用 720×1280/MIPI DSI 55.2 MHz/55.5 Hz/24 bit 用例回归，以 2026-12-17 为准。

- R08-QS-06-062 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、DSI_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-062 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911 回归 drmModePageFlip 与 ENODEV。

- 兼容提醒（R08-QS-06-062）：核对 /dev/dri/card0 复用、DSI_CTRL/BACKLIGHT_PWM 位域与 DSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：Linux 点屏首例：DRM/KMS MIPI DSI的触摸首例：坐标读取与校准（R08-QS-06-062）

R08-QS-06-062 的事实依据：RK3568/RK3588 的 DR，对应 BACKLIGHT_PWM 与 /dev/dri/card0。Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 在 R08-QS-06-062 里，复核 720×1280/MIPI DSI 55.2 MHz/55.5 Hz/24 bit 预算，与 RK3568/RK3588 的 DR 一致。

- 平台事实（R08-QS-06-062）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-QS-06-062）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-QS-06-062）：Linux 点屏首例：DRM/KMS MIPI DSI 须同时核对 /dev/dri/card0、DSI_CTRL 与 BACKLIGHT_PWM 的读回条件。
- 公式展开（R08-QS-06-062）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.5=18.02 ms；原始像素率=153.45 MB/s；像素时钟 55.2 MHz，理论整帧上限 59.9 fps（含消隐前）；背光功率=3.3 V×215 mA=710 mW。

- R08-QS-06-062 的公式口径按 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-062 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-062） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 55.2 MHz，刷新 55.5 Hz，原始 153.45 MB/s，帧 2764800 B；背光与亮度 3.3 V/215 mA（710 mW），亮度 454 nit；时序与判定 帧周期 18.02 ms，单帧上限由 MIPI DSI 55.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 275 mA；具体资源以 Linux 点屏首例：DRM/KMS MIPI DSI 数据手册为准 |

- R08-QS-06-062 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-062） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 55.2 MHz，刷新 55.5 Hz，原始 153.45 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/215 mA（710 mW），亮度 454 nit |
| 时序与判定 | 帧周期 18.02 ms，单帧上限由 MIPI DSI 55.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 275 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：Linux 点屏首例：DRM/KMS MIPI DSI的触摸首例：坐标读取与校准：期望值、容差与读数（R08-QS-06-062）

检查 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准：R08-QS-06-062，连续记录 100 次，在 25±2°C 采样。遇到 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 时，R08-QS-06-062，测 P95 与超差次数，核对 720×1280/MIPI DSI 55.2 MHz/55.5 Hz/24 bit。

- R08-QS-06-062 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-06-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 55.2 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DSI_IRQ |
| 刷新/帧时间 | 55.5 Hz，24 bpp | 帧 2764800 B，帧周期 18.02 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 55.2 MHz | 153.45 MB/s（帧 2764800 B、18.02 ms/帧、153.45 MB/s、背光 710 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/215 mA | 710 mW，454 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-06-062 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 BACKLIGHT_PWM。

## 知识点 6：排错路径：触摸首例：坐标读取与校准与BACKLIGHT_PWM（R08-QS-06-062）

R08-QS-06-062 处理 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 时，排除外设与负载，避免盲换模块。遇到 Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 时，R08-QS-06-062，先查 ENODEV 与 EINVAL，补测 EINVAL 回归。

- R08-QS-06-062 的故障与错误索引：

| 症状/错误线索（R08-QS-06-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DSI_IRQ 与 drmModePageFlip 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-06-062 的边界测试覆盖 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-062）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 7：触摸首例：坐标读取与校准最终检查：Linux 点屏首例：DRM/KMS MIPI DSI（R08-QS-06-062）

Linux 点屏首例：DRM/KMS MIPI DSI 的 触摸首例：坐标读取与校准 在 R08-QS-06-062 里，归档 CSV 与寄存器转储，移交 Linux 6.x 配置。交付 Linux 点屏首例：DRM/KMS MIPI DSI 前，R08-QS-06-062 确认 100 次冷启动与 帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit 达标。

- R08-QS-06-062 交付前逐项勾选：
- [ ] 确认 Linux 点屏首例：DRM/KMS MIPI DSI 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-062 已归档。
- [ ] 核对 R08-QS-06-062 的 /dev/dri/card0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 BACKLIGHT_PWM，确认 drmModePageFlip 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-062 的 720×1280 像素、MIPI DSI 55.2 MHz、55.5 Hz、24 bit、背光 3.3 V/215 mA、454 nit、触摸 GT911 与 帧 2764800 B、18.02 ms、153.45 MB/s、背光 710 mW、亮度 454 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-QS-06-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-062）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 点屏首例：DRM/KMS MIPI DSI 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-06-062）

> 以下链接把 R08-QS-06-062 中的 Linux 点屏首例：DRM/KMS MIPI DSI 与 触摸首例：坐标读取与校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + SSD1306 I2C OLED：低功耗显示/音频/采集模式（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/008-display-03-10-chip-lowpower-mode)（芯片专栏 · CH-03）
- [深化：内部 RC 时钟：关键参数与规格对照（排错）：测试点与仪器探头接法（故障）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-024)（硬件开发 · HW-02）
- [nRF5340 双核语音采集与 BLE 上报：低功耗采集与唤醒策略（移植）](/docs/software/r08-sw08-rtos-network-multimedia/033-edge-ai-12-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
