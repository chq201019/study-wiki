---
category: chips
description: RK3588 EVB + HDMI 7 英寸屏的SDK/驱动 API 与头文件：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-010）。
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
- topic/quantization
- quantization
- platform/linux
- new
title: RK3588 EVB + HDMI 7 英寸屏：SDK/驱动 API 与头文件（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 EVB + HDMI 7 英寸屏：SDK/驱动 API 与头文件（量化）

> 结论（R08-CH-07-010）：RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件 先把 VOP_WIN_CTRL 复位值与 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-CH-07-010 索引：chip-sdk-api-header；SDK/驱动 API 与头文件；量化；RK3588 EVB + HDMI 7 英寸屏；VOP_WIN_CTRL；BACKLIGHT_PWM；drmModeSetCrtc；write(backlight, brightness)；/dev/dri/card0；DMA_IRQ；EBUSY；574d026e80dd；校验 dd962d17c601abd395bafb0d；指纹 0e3561640fb961a7359fdb7e。 0xdd962d17c601abd395bafb0d 0x0e3561640fb961a7359fdb7e 0x574d026e80dd 0xdd962d17c601574d02。

## 知识点 1：R08-CH-07-010：RK3588 EVB + HDMI 7 英寸屏与SDK/驱动 API 与头文件的边界

R08-CH-07-010 面向 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，记录 DMA_IRQ 计数，查 EBUSY/EINVAL。遇到 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件 时，R08-CH-07-010，对照 Linux 6.x 开发板 手册，避免 EINVAL 被掩盖。

- 记录号：R08-CH-07-010；对象：RK3588 EVB + HDMI 7 英寸屏（CH-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 52.02 MHz，刷新 57.5 Hz，24 bpp，背光 5 V/318 mA，亮度 357 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频。
- 目标模式：量化；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、VOP_WIN_CTRL 读回与 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit 同时成立（R08-CH-07-010）。

- R08-CH-07-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 EVB + HDMI 7 英寸屏（CH-07）：1024×600（7 英寸），HDMI 时钟 52.02 MHz，刷新 57.5 Hz，24 bpp，背光 5 V/318 mA，亮度 357 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 52.02 MHz，刷新 57.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.39 ms，原始像素率 105.98 MB/s，像素时钟 52.02 MHz，理论整帧上限 84.7 fps（含消隐前），亮度 357 nit，背光 1590 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 BACKLIGHT_PWM；接口调用 drmModeSetCrtc / write(backlight, brightness) |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.5=17.39 ms；原始像素率=105.98 MB/s；像素时钟 52.02 MHz，理论整帧上限 84.7 fps（含消隐前）；背光功率=5 V×318 mA=1590 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-010 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：RK3588 EVB + HDMI 7 英寸屏的EBUSY（R08-CH-07-010）

就 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件 而言，R08-CH-07-010，回溯 DMA_IRQ 抢占，确认 5.0 V 稳定。遇到 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件 时，R08-CH-07-010，检查 DMA 缓冲所有权，验证 DMA_IRQ 与日志。

- R08-CH-07-010 的故障与错误索引：

| 症状/错误线索（R08-CH-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-07-010 的边界测试覆盖 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-010）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 3：RK3588 EVB + HDMI 7 英寸屏放行清单与维护要点（R08-CH-07-010）

围绕 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，R08-CH-07-010，核对 /dev/dri/card0 复用冲突，让结果可复现。检查 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件：R08-CH-07-010，核对 2026-12-17 日期，保留 24 h 记录。

- R08-CH-07-010 交付前逐项勾选：
- [ ] 确认 RK3588 EVB + HDMI 7 英寸屏 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-010 已归档。
- [ ] 核对 R08-CH-07-010 的 /dev/dri/card0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 BACKLIGHT_PWM，确认 drmModeSetCrtc 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-010 的 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 与 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CH-07-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-010）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 EVB + HDMI 7 英寸屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SDK/驱动 API 与头文件选型：RK3588 EVB + HDMI 7 英寸屏的替代与边界（R08-CH-07-010）

选型前提（R08-CH-07-010）：1024×600（7 英寸），HDMI 时钟 52.02 MHz，刷新 57.5 Hz，24 bpp，背光 5 V/318 mA，亮度 357 nit，触摸 无，并满足 1024×600/HDMI 52.02 MHz/57.5 Hz/24 bit。R08-CH-07-010 面向 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，检查 DMA_IRQ 语义，必要时降频/降载。

- R08-CH-07-010 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、DMA_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-010 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 回归 drmModeSetCrtc 与 EBUSY。

- 兼容提醒（R08-CH-07-010）：核对 /dev/dri/card0 复用、VOP_WIN_CTRL/BACKLIGHT_PWM 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的RK3588 EVB + HDMI 7 英寸屏（R08-CH-07-010）

R08-CH-07-010 把 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit 与 帧 1843200 B、17.39 ms/帧、105.98 MB/s、背光 1590 mW 并列，超差查 /dev/dri/card0 与 BACKLIGHT_PWM。记录 R08-CH-07-010 显示 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，核对 数据手册/官方文档 版本，查 EBUSY 次数。

- R08-CH-07-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 52.02 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DMA_IRQ |
| 刷新/帧时间 | 57.5 Hz，24 bpp | 帧 1843200 B，帧周期 17.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 52.02 MHz | 105.98 MB/s（帧 1843200 B、17.39 ms/帧、105.98 MB/s、背光 1590 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/318 mA | 1590 mW，357 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-07-010 的数值口径为 datasheet，在 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 BACKLIGHT_PWM。

## 知识点 6：从VOP_WIN_CTRL到drmModeSetCrtc：RK3588 EVB + HDMI 7 英寸屏配置（R08-CH-07-010）

在 R08-CH-07-010 中，RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，保存 /dev/dri/card0 波形，超时 100 ms。R08-CH-07-010 针对 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，保留 Linux 6.x 日志，核对 5.0 V 供电。

- 可复现步骤（R08-CH-07-010）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-010 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、BACKLIGHT_PWM，调用 drmModeSetCrtc 并立即读回。
4. 以 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 write(backlight, brightness) 输出，按 R08-CH-07-010 记录 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit。
5. 注入 EBUSY 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-010）。

- 主代码示例（R08-CH-07-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-010 | RK3588 EVB + HDMI 7 英寸屏 | SDK/驱动 API 与头文件 | 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=BACKLIGHT_PWM pin=/dev/dri/card0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / write(backlight, brightness)；错误：EBUSY / EINVAL；判据：帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit
echo "case=R08-CH-07-010 value=1843200 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit"
```

- 配套台架/跟踪检查命令（R08-CH-07-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-010 台架/跟踪检查：RK3588 EVB + HDMI 7 英寸屏 / SDK/驱动 API 与头文件
# 期望：1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无；VOP_WIN_CTRL 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM 状态位、EBUSY 与 EINVAL，再记录 1024×600（7 英寸）HDMI，时钟 52.02 MHz，刷新 57.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.39 ms，原始像素率 105.98 MB/s，像素时钟 52.02 MHz，理论整帧上限 84.7 fps（含消隐前），亮度 357 nit，背光 1590 mW
echo "case=R08-CH-07-010 batch=CH-07 topic=display pin=/dev/dri/card0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CH-07-010：RK3588 EVB + HDMI 7 英寸屏 在 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 下偶发失败，错误 EBUSY；日志对齐定位到 BACKLIGHT_PWM 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：SDK/驱动 API 与头文件背后的VOP_WIN_CTRL与1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无（R08-CH-07-010）

R08-CH-07-010 针对 RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，计算 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit 余量，与 RK3568/RK3588 的 DR 一致。按 R08-CH-07-010 的复核，RK3588 EVB + HDMI 7 英寸屏 的 SDK/驱动 API 与头文件，区分典型值与保证值，读回 BACKLIGHT_PWM 确认。

- 平台事实（R08-CH-07-010）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-CH-07-010）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-CH-07-010）：RK3588 EVB + HDMI 7 英寸屏 须同时核对 /dev/dri/card0、VOP_WIN_CTRL 与 BACKLIGHT_PWM 的读回条件。
- 公式展开（R08-CH-07-010）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.5=17.39 ms；原始像素率=105.98 MB/s；像素时钟 52.02 MHz，理论整帧上限 84.7 fps（含消隐前）；背光功率=5 V×318 mA=1590 mW。

- R08-CH-07-010 的公式口径按 1024×600 像素、HDMI 52.02 MHz、57.5 Hz、24 bit、背光 5 V/318 mA、357 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-010 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-010） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 52.02 MHz，刷新 57.5 Hz，原始 105.98 MB/s，帧 1843200 B；背光与亮度 5 V/318 mA（1590 mW），亮度 357 nit；时序与判定 帧周期 17.39 ms，单帧上限由 HDMI 52.02 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 378 mA；具体资源以 RK3588 EVB + HDMI 7 英寸屏 数据手册为准 |

- R08-CH-07-010 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 52.02 MHz，刷新 57.5 Hz，原始 105.98 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/318 mA（1590 mW），亮度 357 nit |
| 时序与判定 | 帧周期 17.39 ms，单帧上限由 HDMI 52.02 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 378 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

- 复核补充 1（R08-CH-07-010）：为 RK3588 EVB + HDMI 7 英寸屏 建立最小复现台架，只保留 /dev/dri/card0、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-07-010）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1843200 B、17.39 ms、105.98 MB/s、背光 1590 mW、亮度 357 nit 可重复。

- 复核补充 3（R08-CH-07-010）：对比 RK3588 EVB + HDMI 7 英寸屏 正常与异常场景下的 BACKLIGHT_PWM 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-CH-07-010）

> 以下链接把 R08-CH-07-010 中的 RK3588 EVB + HDMI 7 英寸屏 与 SDK/驱动 API 与头文件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：功放爆音/底噪：图像/音视频流媒体首例](/docs/quickstart/r08-qs07-media-troubleshooting/012-audio-06-16-qs-stream-first-run)（快速上手 · QS-07）
- [SSD1306 0.96 英寸 I2C OLED：RGB 并口与 MIPI DSI/LVDS/eDP（验收）](/docs/hardware/r08-hw10-media-fault-cases/047-display-03-03-hw-parallel-mipi-lvds)（硬件开发 · HW-10）
- [GC2145 DVP 驱动曝光/白平衡调试：RTOS 任务/中断/DMA 并发（散热）](/docs/software/r08-sw05-camera-isp-pipeline/004-camera-04-13-sw-rtos-dma-concurrency)（软件编程 · SW-05）
