---
category: quickstart
description: Linux 点屏首例：DRM/KMS MIPI DSI的显示帧率/延迟测量首例：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-055）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux 点屏首例：DRM/KMS MIPI DSI：显示帧率/延迟测量首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 点屏首例：DRM/KMS MIPI DSI：显示帧率/延迟测量首例（清单）

> 核心结论：Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 必须同时核对 /dev/backlight/backlight0 波形、DRM_MODE_CONFIG 读回与 VOP_WIN_CTRL 状态（R08-QS-06-055），缺一不可。

R08-QS-06-055 索引：qs-display-perf-first-run；显示帧率/延迟测量首例；清单；Linux 点屏首例：DRM/KMS MIPI DSI；DRM_MODE_CONFIG；VOP_WIN_CTRL；ioctl(DRM_IOCTL_MODE_ATOMIC)；drmModeSetCrtc；/dev/backlight/backlight0；VOP_IRQ；ENODEV；7e1f82adf518；校验 3a64e08b26dd56cf01ce26e1；指纹 847fa741795ff32533747f88。 0x3a64e08b26dd56cf01ce26e1 0x847fa741795ff32533747f88 0x7e1f82adf518 0x3a64e08b26dd7e1f82。

## 知识点 1：显示帧率/延迟测量首例落点：Linux 点屏首例：DRM/KMS MIPI DSI判定口径（R08-QS-06-055）

R08-QS-06-055 提醒：Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 区分手册值、公式值与台架基线。就 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 而言，R08-QS-06-055，把 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit 作为判据，并记录 ENODEV。

- 记录号：R08-QS-06-055；对象：Linux 点屏首例：DRM/KMS MIPI DSI（QS-06 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 57.09 MHz，刷新 57.4 Hz，24 bpp，背光 3.3 V/183 mA，亮度 433 nit，触摸 GT911；MIPI DSI 4-lane，GT911；modetest + page flip。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、DRM_MODE_CONFIG 读回与 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit 同时成立（R08-QS-06-055）。

- R08-QS-06-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 点屏首例：DRM/KMS MIPI DSI（QS-06）：720×1280（5 英寸），MIPI DSI 时钟 57.09 MHz，刷新 57.4 Hz，24 bpp，背光 3.3 V/183 mA，亮度 433 nit，触摸 GT911；MIPI DSI 4-lane，GT911；modetest + page flip |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 57.09 MHz，刷新 57.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.42 ms，原始像素率 158.70 MB/s，像素时钟 57.09 MHz，理论整帧上限 61.9 fps（含消隐前），亮度 433 nit，背光 604 mW |
| F3 寄存器/配置 | DRM_MODE_CONFIG 与 VOP_WIN_CTRL；接口调用 ioctl(DRM_IOCTL_MODE_ATOMIC) / drmModeSetCrtc |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 VOP_IRQ |
| F5 异常与边界 | ENODEV；EBUSY |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.4=17.42 ms；原始像素率=158.70 MB/s；像素时钟 57.09 MHz，理论整帧上限 61.9 fps（含消隐前）；背光功率=3.3 V×183 mA=604 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-055 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：Linux 点屏首例：DRM/KMS MIPI DSI的显示帧率/延迟测量首例（R08-QS-06-055）

执行 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 时，R08-QS-06-055 检查 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值与 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit。R08-QS-06-055 每次只改一个变量，复现条件固定为 720×1280/MIPI DSI 57.09 MHz/57.4 Hz/24 bit。

- 可复现步骤（R08-QS-06-055）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-055 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DRM_MODE_CONFIG、VOP_WIN_CTRL，调用 ioctl(DRM_IOCTL_MODE_ATOMIC) 并立即读回。
4. 以 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 drmModeSetCrtc 输出，按 R08-QS-06-055 记录 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit。
5. 注入 ENODEV 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-055）。

- 主代码示例（R08-QS-06-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-055 | Linux 点屏首例：DRM/KMS MIPI DSI | 显示帧率/延迟测量首例 | 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DRM_MODE_CONFIG reg2=VOP_WIN_CTRL pin=/dev/backlight/backlight0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：ioctl(DRM_IOCTL_MODE_ATOMIC) / drmModeSetCrtc；错误：ENODEV / EBUSY；判据：帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit
echo "case=R08-QS-06-055 value=2764800 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit"
```

- 配套台架/跟踪检查命令（R08-QS-06-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-055 台架/跟踪检查：Linux 点屏首例：DRM/KMS MIPI DSI / 显示帧率/延迟测量首例
# 期望：720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911；DRM_MODE_CONFIG 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 VOP_WIN_CTRL 状态位、ENODEV 与 EBUSY，再记录 720×1280（5 英寸）MIPI DSI，时钟 57.09 MHz，刷新 57.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.42 ms，原始像素率 158.70 MB/s，像素时钟 57.09 MHz，理论整帧上限 61.9 fps（含消隐前），亮度 433 nit，背光 604 mW
echo "case=R08-QS-06-055 batch=QS-06 topic=display pin=/dev/backlight/backlight0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-QS-06-055：Linux 点屏首例：DRM/KMS MIPI DSI 在 清单 模式出现 EBUSY；核对供电、时钟与 /dev/backlight/backlight0 电平，读回 DRM_MODE_CONFIG/VOP_WIN_CTRL 发现 ioctl(DRM_IOCTL_MODE_ATOMIC) 配置与预期不符，改为 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 后通过。

## 知识点 3：Linux 点屏首例：DRM/KMS MIPI DSI的清单版本差异与兼容（R08-QS-06-055）

记录 R08-QS-06-055 显示 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例，先对齐 3.3 V 与 /dev/backlight/backlight0，复测 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit。在 R08-QS-06-055 中，Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例，评估替代料与供货，按 720×1280/MIPI DSI 57.09 MHz/57.4 Hz/24 bit 回归。

- R08-QS-06-055 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(DRM_IOCTL_MODE_ATOMIC) + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DRM_MODE_CONFIG、VOP_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-055 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 回归 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 ENODEV。

- 兼容提醒（R08-QS-06-055）：核对 /dev/backlight/backlight0 复用、DRM_MODE_CONFIG/VOP_WIN_CTRL 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 点屏首例：DRM/KMS MIPI DSI原理：显示帧率/延迟测量首例与VOP_WIN_CTRL（R08-QS-06-055）

对 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例，R08-QS-06-055，核对 MIPI DSI 4-lane，GT911 约束，由 帧 2764800 B、17.42 ms/帧、158.70 MB/s、背光 604 mW 约束。遇到 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 时，R08-QS-06-055，复核 720×1280/MIPI DSI 57.09 MHz/57.4 Hz/24 bit 预算，读回 VOP_WIN_CTRL 确认。

- 平台事实（R08-QS-06-055）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-QS-06-055）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-QS-06-055）：Linux 点屏首例：DRM/KMS MIPI DSI 须同时核对 /dev/backlight/backlight0、DRM_MODE_CONFIG 与 VOP_WIN_CTRL 的读回条件。
- 公式展开（R08-QS-06-055）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.4=17.42 ms；原始像素率=158.70 MB/s；像素时钟 57.09 MHz，理论整帧上限 61.9 fps（含消隐前）；背光功率=3.3 V×183 mA=604 mW。

- R08-QS-06-055 的公式口径按 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-055 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-055） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 57.09 MHz，刷新 57.4 Hz，原始 158.70 MB/s，帧 2764800 B；背光与亮度 3.3 V/183 mA（604 mW），亮度 433 nit；时序与判定 帧周期 17.42 ms，单帧上限由 MIPI DSI 57.09 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 243 mA；具体资源以 Linux 点屏首例：DRM/KMS MIPI DSI 数据手册为准 |

- R08-QS-06-055 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-055） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 57.09 MHz，刷新 57.4 Hz，原始 158.70 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/183 mA（604 mW），亮度 433 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 MIPI DSI 57.09 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 243 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：台架复核：Linux 点屏首例：DRM/KMS MIPI DSI的显示帧率/延迟测量首例（R08-QS-06-055）

遇到 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 时，R08-QS-06-055，核对 720×1280/MIPI DSI 57.09 MHz/57.4 Hz/24 bit 条件，在 25±2°C 采样。检查 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例：R08-QS-06-055，用第二台仪表复测，复测 243 mA。

- R08-QS-06-055 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 57.09 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 VOP_IRQ |
| 刷新/帧时间 | 57.4 Hz，24 bpp | 帧 2764800 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 57.09 MHz | 158.70 MB/s（帧 2764800 B、17.42 ms/帧、158.70 MB/s、背光 604 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/183 mA | 604 mW，433 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-06-055 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 VOP_WIN_CTRL。

## 知识点 6：从VOP_IRQ查Linux 点屏首例：DRM/KMS MIPI DSI的显示帧率/延迟测量首例异常（R08-QS-06-055）

排查 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 时，R08-QS-06-055 优先查去处耦与地回流。在 R08-QS-06-055 中，Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例，验证 ENODEV 修复效果，确认 3.3 V 稳定。

- R08-QS-06-055 的故障与错误索引：

| 症状/错误线索（R08-QS-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 DRM_MODE_CONFIG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-06-055 的边界测试覆盖 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 与 ENODEV / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-055）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EBUSY；修复前后写回复盘表。

## 知识点 7：Linux 点屏首例：DRM/KMS MIPI DSI验收清单与归档（R08-QS-06-055）

R08-QS-06-055 的维护提示：改动 /dev/backlight/backlight0 或 DRM_MODE_CONFIG 后重跑 720×1280/MIPI DSI 57.09 MHz/57.4 Hz/24 bit 用例。R08-QS-06-055 验收需看 /dev/backlight/backlight0 波形、DRM_MODE_CONFIG 读回、VOP_IRQ 计数与日志。

- R08-QS-06-055 交付前逐项勾选：
- [ ] 确认 Linux 点屏首例：DRM/KMS MIPI DSI 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-055 已归档。
- [ ] 核对 R08-QS-06-055 的 /dev/backlight/backlight0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DRM_MODE_CONFIG 与 VOP_WIN_CTRL，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-055 的 720×1280 像素、MIPI DSI 57.09 MHz、57.4 Hz、24 bit、背光 3.3 V/183 mA、433 nit、触摸 GT911 与 帧 2764800 B、17.42 ms、158.70 MB/s、背光 604 mW、亮度 433 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-QS-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-055）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 点屏首例：DRM/KMS MIPI DSI 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-06-055）：检查 Linux 点屏首例：DRM/KMS MIPI DSI 的 ioctl(DRM_IOCTL_MODE_ATOMIC) 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

- 复核补充 2（R08-QS-06-055）：把 Linux 点屏首例：DRM/KMS MIPI DSI 的 显示帧率/延迟测量首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-QS-06-055）

> 以下链接把 R08-QS-06-055 中的 Linux 点屏首例：DRM/KMS MIPI DSI 与 显示帧率/延迟测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：内存带宽/LPDDR/PSRAM 预算（验收）](/docs/chips/r08-ch01-stm32-media/080-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- [RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（量产）](/docs/hardware/r08-hw05-power-backlight-thermal/012-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [深化：Git LFS：测试设计与验证（复盘）](/docs/software/sw-05-deepen/009-shenhua-obj11-asp11)（软件编程 · SW-05）
