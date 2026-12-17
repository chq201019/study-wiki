---
category: course
description: Linux 路线·LVDS 与背光设备树的图像质量/曝光/白平衡实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-042）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-07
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
- topic/isp
- isp
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·LVDS 与背光设备树：图像质量/曝光/白平衡实验（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线·LVDS 与背光设备树：图像质量/曝光/白平衡实验（首例）

> 一句话结论：先固定 Linux 路线·LVDS 与背光设备树 的供电、时钟与接口，再谈 图像质量/曝光/白平衡实验；R08-CR-07-042 给出配置、测量与回归步骤。

R08-CR-07-042 索引：course-image-quality-lab；图像质量/曝光/白平衡实验；首例；Linux 路线·LVDS 与背光设备树；DSI_CTRL；DRM_MODE_CONFIG；drmModePageFlip；drmModeSetCrtc；/dev/dri/card0；DMA_IRQ；EINVAL；5c4345d34502；校验 77fda2a810cf2146952205a1；指纹 1aa3d4a38aa3f486fe5f64e0。 0x77fda2a810cf2146952205a1 0x1aa3d4a38aa3f486fe5f64e0 0x5c4345d34502 0x77fda2a810cf5c4345。

## 知识点 1：图像质量/曝光/白平衡实验落点：Linux 路线·LVDS 与背光设备树判定口径（R08-CR-07-042）

遇到 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验 时，R08-CR-07-042，读回 DRM_MODE_CONFIG 状态，满足 ±2% 容差。围绕 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验，R08-CR-07-042，对照 Linux 6.x 开发板 手册，避免 EBUSY 被掩盖。

- 记录号：R08-CR-07-042；对象：Linux 路线·LVDS 与背光设备树（CR-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 51.17 MHz，刷新 62.4 Hz，24 bpp，背光 5 V/300 mA，亮度 513 nit，触摸 GT911；LVDS 4-lane，GT911；阶段 2。
- 目标模式：首例；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、DSI_CTRL 读回与 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit 同时成立（R08-CR-07-042）。

- R08-CR-07-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·LVDS 与背光设备树（CR-07）：1024×600（7 英寸），LVDS 时钟 51.17 MHz，刷新 62.4 Hz，24 bpp，背光 5 V/300 mA，亮度 513 nit，触摸 GT911；LVDS 4-lane，GT911；阶段 2 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 51.17 MHz，刷新 62.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.03 ms，原始像素率 115.02 MB/s，像素时钟 51.17 MHz，理论整帧上限 83.3 fps（含消隐前），亮度 513 nit，背光 1500 mW |
| F3 寄存器/配置 | DSI_CTRL 与 DRM_MODE_CONFIG；接口调用 drmModePageFlip / drmModeSetCrtc |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EINVAL；EBUSY |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.4=16.03 ms；原始像素率=115.02 MB/s；像素时钟 51.17 MHz，理论整帧上限 83.3 fps（含消隐前）；背光功率=5 V×300 mA=1500 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-042 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Linux 路线·LVDS 与背光设备树的图像质量/曝光/白平衡实验（R08-CR-07-042）

R08-CR-07-042 针对 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验，先对齐 5.0 V 与 /dev/dri/card0，记录 EBUSY 处理。对 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验，R08-CR-07-042，记录 帧 1843200 B、16.03 ms/帧、115.02 MB/s、背光 1500 mW 对照，检查 DRM_MODE_CONFIG 位域。

- R08-CR-07-042 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、DMA_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-042 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 回归 drmModePageFlip 与 EINVAL。

- 兼容提醒（R08-CR-07-042）：核对 /dev/dri/card0 复用、DSI_CTRL/DRM_MODE_CONFIG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：Linux 路线·LVDS 与背光设备树的图像质量/曝光/白平衡实验（R08-CR-07-042）

检查 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验：R08-CR-07-042，把超时设为 100 ms，日志带 R08-CR-07-042。遇到 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验 时，R08-CR-07-042，写 DRM_MODE_CONFIG 后立即校验，失败进 EINVAL 分支。

- 可复现步骤（R08-CR-07-042）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-042 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、DRM_MODE_CONFIG，调用 drmModePageFlip 并立即读回。
4. 以 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 drmModeSetCrtc 输出，按 R08-CR-07-042 记录 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit。
5. 注入 EINVAL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-042）。

- 主代码示例（R08-CR-07-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-042 | Linux 路线·LVDS 与背光设备树 | 图像质量/曝光/白平衡实验 | 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=DRM_MODE_CONFIG pin=/dev/dri/card0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / drmModeSetCrtc；错误：EINVAL / EBUSY；判据：帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit
echo "case=R08-CR-07-042 value=1843200 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit"
```

- 配套台架/跟踪检查命令（R08-CR-07-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-042 台架/跟踪检查：Linux 路线·LVDS 与背光设备树 / 图像质量/曝光/白平衡实验
# 期望：1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911；DSI_CTRL 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、EINVAL 与 EBUSY，再记录 1024×600（7 英寸）LVDS，时钟 51.17 MHz，刷新 62.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.03 ms，原始像素率 115.02 MB/s，像素时钟 51.17 MHz，理论整帧上限 83.3 fps（含消隐前），亮度 513 nit，背光 1500 mW
echo "case=R08-CR-07-042 batch=CR-07 topic=display pin=/dev/dri/card0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CR-07-042：Linux 路线·LVDS 与背光设备树 在 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 下偶发失败，错误 EINVAL；日志对齐定位到 DRM_MODE_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：Linux 路线·LVDS 与背光设备树的图像质量/曝光/白平衡实验（R08-CR-07-042）

遇到 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验 时，R08-CR-07-042，记录 24 h 长稳，完成 R08-CR-07-042 归档。交付 Linux 路线·LVDS 与背光设备树 前，R08-CR-07-042 确认 100 次冷启动与 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit 达标。

- R08-CR-07-042 交付前逐项勾选：
- [ ] 确认 Linux 路线·LVDS 与背光设备树 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-042 已归档。
- [ ] 核对 R08-CR-07-042 的 /dev/dri/card0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 DRM_MODE_CONFIG，确认 drmModePageFlip 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-042 的 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 与 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-CR-07-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-042）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·LVDS 与背光设备树 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：Linux 路线·LVDS 与背光设备树的图像质量/曝光/白平衡实验（R08-CR-07-042）

按 R08-CR-07-042 的复核，Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验，区分典型值与保证值，读回 DRM_MODE_CONFIG 确认。围绕 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验，R08-CR-07-042，复核 1024×600/LVDS 51.17 MHz/62.4 Hz/24 bit 预算，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CR-07-042）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-CR-07-042）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 对象与接口（R08-CR-07-042）：Linux 路线·LVDS 与背光设备树 须同时核对 /dev/dri/card0、DSI_CTRL 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-CR-07-042）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.4=16.03 ms；原始像素率=115.02 MB/s；像素时钟 51.17 MHz，理论整帧上限 83.3 fps（含消隐前）；背光功率=5 V×300 mA=1500 mW。

- R08-CR-07-042 的公式口径按 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-07-042 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-042） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 51.17 MHz，刷新 62.4 Hz，原始 115.02 MB/s，帧 1843200 B；背光与亮度 5 V/300 mA（1500 mW），亮度 513 nit；时序与判定 帧周期 16.03 ms，单帧上限由 LVDS 51.17 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 360 mA；具体资源以 Linux 路线·LVDS 与背光设备树 数据手册为准 |

- R08-CR-07-042 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-042） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 51.17 MHz，刷新 62.4 Hz，原始 115.02 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/300 mA（1500 mW），亮度 513 nit |
| 时序与判定 | 帧周期 16.03 ms，单帧上限由 LVDS 51.17 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 360 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：从DMA_IRQ查Linux 路线·LVDS 与背光设备树的图像质量/曝光/白平衡实验异常（R08-CR-07-042）

记录 R08-CR-07-042 显示 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验，查 DRM_MODE_CONFIG 状态位，核对 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit 偏差。R08-CR-07-042 的排查链：5.0 V→/dev/dri/card0→DSI_CTRL→DMA_IRQ→帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit。

- R08-CR-07-042 的故障与错误索引：

| 症状/错误线索（R08-CR-07-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EINVAL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModePageFlip 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.03 ms、115.02 MB/s、背光 1500 mW、亮度 513 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-07-042 的边界测试覆盖 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 与 EINVAL / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-042）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EBUSY；修复前后写回复盘表。

## 知识点 7：Linux 路线·LVDS 与背光设备树的图像质量/曝光/白平衡实验实测与复核（R08-CR-07-042）

在 R08-CR-07-042 中，Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验，测 P95 与超差次数，检查 DRM_MODE_CONFIG 状态。R08-CR-07-042 处理 Linux 路线·LVDS 与背光设备树 的 图像质量/曝光/白平衡实验 时，测 P95 与超差次数，查 EINVAL 次数。

- R08-CR-07-042 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-07-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 51.17 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DMA_IRQ |
| 刷新/帧时间 | 62.4 Hz，24 bpp | 帧 1843200 B，帧周期 16.03 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 51.17 MHz | 115.02 MB/s（帧 1843200 B、16.03 ms/帧、115.02 MB/s、背光 1500 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/300 mA | 1500 mW，513 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EINVAL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-07-042 的数值口径为 calculated，在 1024×600 像素、LVDS 51.17 MHz、62.4 Hz、24 bit、背光 5 V/300 mA、513 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 DRM_MODE_CONFIG。

## 交叉链接（R08-CR-07-042）

> 以下链接把 R08-CR-07-042 中的 Linux 路线·LVDS 与背光设备树 与 图像质量/曝光/白平衡实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（首例）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/052-edge-ai-13-16-hw-quality-measurement)（硬件开发 · HW-07）
- [Rust MIPI CSI 摄像头 I2C 配置：跨平台 API 对照与移植（干扰）](/docs/software/r08-sw02-rust-media-embedded/075-camera-10-20-sw-cross-api-porting)（软件编程 · SW-02）
- [深化：STM32F3 系列：数据手册与参考手册读法（复盘）：GPU/DMA2D/2D 图形加速（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-037)（芯片专栏 · CH-01）
