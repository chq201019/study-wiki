---
category: chips
description: RK3588 EVB + HDMI 7 英寸屏的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-035）。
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
- topic/npu
- npu
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: RK3588 EVB + HDMI 7 英寸屏：Linux DRM/KMS/ALSA/V4L2/NPU（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 EVB + HDMI 7 英寸屏：Linux DRM/KMS/ALSA/V4L2/NPU（验收）

> 范围声明：R08-CH-07-035 只覆盖 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-CH-07-035 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；验收；RK3588 EVB + HDMI 7 英寸屏；VOP_WIN_CTRL；DSI_CTRL；drmModeSetCrtc；write(backlight, brightness)；/dev/backlight/backlight0；DMA_IRQ；ENODEV；8d2ed8c75a55；校验 07ac5d3f0d1fd696d210460d；指纹 0932fd277c295f8aeda82f7d。 0x07ac5d3f0d1fd696d210460d 0x0932fd277c295f8aeda82f7d 0x8d2ed8c75a55 0x07ac5d3f0d1f8d2ed8。

## 知识点 1：RK3588 EVB + HDMI 7 英寸屏的Linux DRM/KMS/ALSA/V4L2/NPU：验收适用条件（R08-CH-07-035）

检查 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU：R08-CH-07-035，先核对 /dev/backlight/backlight0 与 VOP_WIN_CTRL，避免 EBUSY 被掩盖。遇到 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-07-035，对照 Linux 6.x 开发板 手册，避免 EBUSY 被掩盖。

- 记录号：R08-CH-07-035；对象：RK3588 EVB + HDMI 7 英寸屏（CH-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 52.93 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/284 mA，亮度 351 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、VOP_WIN_CTRL 读回与 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit 同时成立（R08-CH-07-035）。

- R08-CH-07-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 EVB + HDMI 7 英寸屏（CH-07）：1024×600（7 英寸），HDMI 时钟 52.93 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/284 mA，亮度 351 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 52.93 MHz，刷新 59.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.78 ms，原始像素率 109.85 MB/s，像素时钟 52.93 MHz，理论整帧上限 86.1 fps（含消隐前），亮度 351 nit，背光 1420 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 DSI_CTRL；接口调用 drmModeSetCrtc / write(backlight, brightness) |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EBUSY |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.6=16.78 ms；原始像素率=109.85 MB/s；像素时钟 52.93 MHz，理论整帧上限 86.1 fps（含消隐前）；背光功率=5 V×284 mA=1420 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-035 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：Linux DRM/KMS/ALSA/V4L2/NPU与DSI_CTRL（R08-CH-07-035）

遇到 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-07-035，回到最小配置复现，补测 EBUSY 回归。在 R08-CH-07-035 中，RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，验证 ENODEV 修复效果，恢复约 1 s。

- R08-CH-07-035 的故障与错误索引：

| 症状/错误线索（R08-CH-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-07-035 的边界测试覆盖 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无 与 ENODEV / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-035）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EBUSY；修复前后写回复盘表。

## 知识点 3：RK3588 EVB + HDMI 7 英寸屏跨平台对照与选型（R08-CH-07-035）

跨平台时 R08-CH-07-035 先核对 write(backlight, brightness) 返回码与 DMA_IRQ 语义。R08-CH-07-035 评估替代料、驱动支持与 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit 余量。

- R08-CH-07-035 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、DMA_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-035 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无 回归 drmModeSetCrtc 与 ENODEV。

- 兼容提醒（R08-CH-07-035）：核对 /dev/backlight/backlight0 复用、VOP_WIN_CTRL/DSI_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux DRM/KMS/ALSA/V4L2/NPU实操：RK3588 EVB + HDMI 7 英寸屏接线与初始化（R08-CH-07-035）

在 R08-CH-07-035 中，RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，检查 5.0 V 与极性，校验 344 mA。R08-CH-07-035 处理 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，固定 1024×600（7 英寸），HDMI 时钟 52.93 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/284 mA，亮度 351 nit，触摸 无 参数，保存 Linux 6.x 输出。

- 可复现步骤（R08-CH-07-035）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-035 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、DSI_CTRL，调用 drmModeSetCrtc 并立即读回。
4. 以 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 write(backlight, brightness) 输出，按 R08-CH-07-035 记录 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-035）。

- 主代码示例（R08-CH-07-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-035 | RK3588 EVB + HDMI 7 英寸屏 | Linux DRM/KMS/ALSA/V4L2/NPU | 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=DSI_CTRL pin=/dev/backlight/backlight0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / write(backlight, brightness)；错误：ENODEV / EBUSY；判据：帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit
echo "case=R08-CH-07-035 value=1843200 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit"
```

- 配套台架/跟踪检查命令（R08-CH-07-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-035 台架/跟踪检查：RK3588 EVB + HDMI 7 英寸屏 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无；VOP_WIN_CTRL 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、ENODEV 与 EBUSY，再记录 1024×600（7 英寸）HDMI，时钟 52.93 MHz，刷新 59.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.78 ms，原始像素率 109.85 MB/s，像素时钟 52.93 MHz，理论整帧上限 86.1 fps（含消隐前），亮度 351 nit，背光 1420 mW
echo "case=R08-CH-07-035 batch=CH-07 topic=display pin=/dev/backlight/backlight0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-CH-07-035：验收 验证中 RK3588 EVB + HDMI 7 英寸屏 触发“ENODEV”；现场先量 5.0 V 与 /dev/backlight/backlight0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 VOP_WIN_CTRL 发现配置位未生效，修正后恢复 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无。

## 知识点 5：RK3588 EVB + HDMI 7 英寸屏验收清单与归档（R08-CH-07-035）

RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 在 R08-CH-07-035 里，建立 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit 月度回归，附 ENODEV 失败现场。在 R08-CH-07-035 中，RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，检查 /dev/backlight/backlight0 波形与 VOP_WIN_CTRL，记录 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit 达标。

- R08-CH-07-035 交付前逐项勾选：
- [ ] 确认 RK3588 EVB + HDMI 7 英寸屏 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-035 已归档。
- [ ] 核对 R08-CH-07-035 的 /dev/backlight/backlight0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 DSI_CTRL，确认 drmModeSetCrtc 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-035 的 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无 与 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-CH-07-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-035）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 EVB + HDMI 7 英寸屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3588 EVB + HDMI 7 英寸屏的验收台架与判据（R08-CH-07-035）

就 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-07-035，复核 344 mA 峰值，保存 /dev/backlight/backlight0 波形。围绕 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-035，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CH-07-035 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 52.93 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 DMA_IRQ |
| 刷新/帧时间 | 59.6 Hz，24 bpp | 帧 1843200 B，帧周期 16.78 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 52.93 MHz | 109.85 MB/s（帧 1843200 B、16.78 ms/帧、109.85 MB/s、背光 1420 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/284 mA | 1420 mW，351 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-07-035 的数值口径为 calculated，在 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 DSI_CTRL。

## 知识点 7：RK3588 EVB + HDMI 7 英寸屏原理与Linux DRM/KMS/ALSA/V4L2/NPU机制（R08-CH-07-035）

R08-CH-07-035 处理 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，核对 HDMI 驱动板 约束，由 帧 1843200 B、16.78 ms/帧、109.85 MB/s、背光 1420 mW 约束。就 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-07-035，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-CH-07-035）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-CH-07-035）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-CH-07-035）：RK3588 EVB + HDMI 7 英寸屏 须同时核对 /dev/backlight/backlight0、VOP_WIN_CTRL 与 DSI_CTRL 的读回条件。
- 公式展开（R08-CH-07-035）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.6=16.78 ms；原始像素率=109.85 MB/s；像素时钟 52.93 MHz，理论整帧上限 86.1 fps（含消隐前）；背光功率=5 V×284 mA=1420 mW。

- R08-CH-07-035 的公式口径按 1024×600 像素、HDMI 52.93 MHz、59.6 Hz、24 bit、背光 5 V/284 mA、351 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-07-035 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-035） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 52.93 MHz，刷新 59.6 Hz，原始 109.85 MB/s，帧 1843200 B；背光与亮度 5 V/284 mA（1420 mW），亮度 351 nit；时序与判定 帧周期 16.78 ms，单帧上限由 HDMI 52.93 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 344 mA；具体资源以 RK3588 EVB + HDMI 7 英寸屏 数据手册为准 |

- R08-CH-07-035 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-035） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 52.93 MHz，刷新 59.6 Hz，原始 109.85 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/284 mA（1420 mW），亮度 351 nit |
| 时序与判定 | 帧周期 16.78 ms，单帧上限由 HDMI 52.93 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 344 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R08-CH-07-035）：检查 RK3588 EVB + HDMI 7 英寸屏 的 drmModeSetCrtc 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

- 复核补充 2（R08-CH-07-035）：把 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-CH-07-035）：在 RK3588 EVB + HDMI 7 英寸屏 的 验收 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-CH-07-035）：对 RK3588 EVB + HDMI 7 英寸屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 再做一次交叉验证，同时记录 /dev/backlight/backlight0 波形、VOP_WIN_CTRL 读回、DMA_IRQ 计数与 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1420 mW、亮度 351 nit。

- 复核补充 5（R08-CH-07-035）：把 RK3588 EVB + HDMI 7 英寸屏 放到 验收 场景按 1024×600/HDMI 52.93 MHz/59.6 Hz/24 bit 拉偏，观察 ENODEV 是否出现并记录恢复时间。

- 复核补充 6（R08-CH-07-035）：核对 RK3588 EVB + HDMI 7 英寸屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 VOP_WIN_CTRL 位域在手中修订版一致。

## 交叉链接（R08-CH-07-035）

> 以下链接把 R08-CH-07-035 中的 RK3588 EVB + HDMI 7 英寸屏 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 音频首例：SAI + Codec：图像/音视频流媒体首例（低功耗）](/docs/quickstart/r08-qs03-stm32cube-media/059-audio-07-16-qs-stream-first-run)（快速上手 · QS-03）
- [深化：总线终端电阻：最小系统与初始化（排错）：排线连接器与整机装配（时序）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-026)（硬件开发 · HW-06）
- [深化：时间复杂度直觉：数据处理与持久化（清单）](/docs/software/sw-03-deepen/013-shenhua-obj01-asp27)（软件编程 · SW-03）
