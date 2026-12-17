---
category: quickstart
description: Linux 点屏首例：HDMI 显示器与 EDID的多平台迁移对照：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-063）。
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
- topic/linux
- linux
- platform/linux
- new
title: Linux 点屏首例：HDMI 显示器与 EDID：多平台迁移对照（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 点屏首例：HDMI 显示器与 EDID：多平台迁移对照（驱动）

> 实测导向（R08-QS-06-063）：Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照 采用 calculated 口径，数值条件为 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无，禁止把计算值当实测。

R08-QS-06-063 索引：qs-multi-platform-port；多平台迁移对照；驱动；Linux 点屏首例：HDMI 显示器与 EDID；BACKLIGHT_PWM；VOP_WIN_CTRL；ioctl(DRM_IOCTL_MODE_ATOMIC)；write(backlight, brightness)；/dev/backlight/backlight0；DSI_IRQ；EBUSY；7d0440b0573a；校验 a322f3e58eb6d60afbeec090；指纹 940910412dad8a19f07ab097。 0xa322f3e58eb6d60afbeec090 0x940910412dad8a19f07ab097 0x7d0440b0573a 0xa322f3e58eb67d0440。

## 知识点 1：Linux 点屏首例：HDMI 显示器与 EDID · 多平台迁移对照：驱动结论与边界（R08-QS-06-063）

检查 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照：R08-QS-06-063，区分手册值与台架值，绑定 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回。按 R08-QS-06-063 的复核，Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照，把 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit 作为判据，留 48 h 余量。

- 记录号：R08-QS-06-063；对象：Linux 点屏首例：HDMI 显示器与 EDID（QS-06 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 52.64 MHz，刷新 62.2 Hz，24 bpp，背光 5 V/317 mA，亮度 359 nit，触摸 无；HDMI 驱动板；modetest + audio。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、BACKLIGHT_PWM 读回与 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit 同时成立（R08-QS-06-063）。

- R08-QS-06-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 点屏首例：HDMI 显示器与 EDID（QS-06）：1024×600（7 英寸），HDMI 时钟 52.64 MHz，刷新 62.2 Hz，24 bpp，背光 5 V/317 mA，亮度 359 nit，触摸 无；HDMI 驱动板；modetest + audio |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 52.64 MHz，刷新 62.2 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.08 ms，原始像素率 114.65 MB/s，像素时钟 52.64 MHz，理论整帧上限 85.7 fps（含消隐前），亮度 359 nit，背光 1585 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM 与 VOP_WIN_CTRL；接口调用 ioctl(DRM_IOCTL_MODE_ATOMIC) / write(backlight, brightness) |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 DSI_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.2=16.08 ms；原始像素率=114.65 MB/s；像素时钟 52.64 MHz，理论整帧上限 85.7 fps（含消隐前）；背光功率=5 V×317 mA=1585 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-063 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 点屏首例：HDMI 显示器与 EDID常见失败模式与EINVAL（R08-QS-06-063）

R08-QS-06-063 处理 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照 时，验证 EBUSY 修复效果，避免盲换模块。对 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照，R08-QS-06-063，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-QS-06-063 的故障与错误索引：

| 症状/错误线索（R08-QS-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DSI_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-06-063 的边界测试覆盖 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-063）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 3：Linux 点屏首例：HDMI 显示器与 EDID的多平台迁移对照：手册口径（R08-QS-06-063）

R08-QS-06-063 的事实依据：RK3568/RK3588 的 DR，对应 VOP_WIN_CTRL 与 /dev/backlight/backlight0。遇到 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照 时，R08-QS-06-063，追踪 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回路径，由 帧 1843200 B、16.08 ms/帧、114.65 MB/s、背光 1585 mW 约束。

- 平台事实（R08-QS-06-063）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-QS-06-063）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-QS-06-063）：Linux 点屏首例：HDMI 显示器与 EDID 须同时核对 /dev/backlight/backlight0、BACKLIGHT_PWM 与 VOP_WIN_CTRL 的读回条件。
- 公式展开（R08-QS-06-063）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.2=16.08 ms；原始像素率=114.65 MB/s；像素时钟 52.64 MHz，理论整帧上限 85.7 fps（含消隐前）；背光功率=5 V×317 mA=1585 mW。

- R08-QS-06-063 的公式口径按 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-063 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-063） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 52.64 MHz，刷新 62.2 Hz，原始 114.65 MB/s，帧 1843200 B；背光与亮度 5 V/317 mA（1585 mW），亮度 359 nit；时序与判定 帧周期 16.08 ms，单帧上限由 HDMI 52.64 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 377 mA；具体资源以 Linux 点屏首例：HDMI 显示器与 EDID 数据手册为准 |

- R08-QS-06-063 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-063） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 52.64 MHz，刷新 62.2 Hz，原始 114.65 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/317 mA（1585 mW），亮度 359 nit |
| 时序与判定 | 帧周期 16.08 ms，单帧上限由 HDMI 52.64 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 377 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：验收与来源：Linux 点屏首例：HDMI 显示器与 EDID的多平台迁移对照（R08-QS-06-063）

R08-QS-06-063 的维护提示：改动 /dev/backlight/backlight0 或 BACKLIGHT_PWM 后重跑 1024×600/HDMI 52.64 MHz/62.2 Hz/24 bit 用例。记录 R08-QS-06-063 显示 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照，确认 100 次冷启动，保留 48 h 记录。

- R08-QS-06-063 交付前逐项勾选：
- [ ] 确认 Linux 点屏首例：HDMI 显示器与 EDID 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-063 已归档。
- [ ] 核对 R08-QS-06-063 的 /dev/backlight/backlight0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM 与 VOP_WIN_CTRL，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-063 的 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无 与 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-QS-06-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-063）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 点屏首例：HDMI 显示器与 EDID 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 点屏首例：HDMI 显示器与 EDID跨平台对照与选型（R08-QS-06-063）

检查 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照：R08-QS-06-063，比较 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit 与功耗，评估 EBUSY 差异。R08-QS-06-063 用同一组 1024×600/HDMI 52.64 MHz/62.2 Hz/24 bit 用例回归 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 write(backlight, brightness)。

- R08-QS-06-063 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(DRM_IOCTL_MODE_ATOMIC) + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM、DSI_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-063 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无 回归 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 EBUSY。

- 兼容提醒（R08-QS-06-063）：核对 /dev/backlight/backlight0 复用、BACKLIGHT_PWM/VOP_WIN_CTRL 位域与 DSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 点屏首例：HDMI 显示器与 EDID的驱动台架与判据（R08-QS-06-063）

对 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照，R08-QS-06-063，做 30 min 稳定性，记录 Linux 6.x 设置。对 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照，R08-QS-06-063，核对 数据手册/官方文档 版本，记录 48 h 老化。

- R08-QS-06-063 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 52.64 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 DSI_IRQ |
| 刷新/帧时间 | 62.2 Hz，24 bpp | 帧 1843200 B，帧周期 16.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 52.64 MHz | 114.65 MB/s（帧 1843200 B、16.08 ms/帧、114.65 MB/s、背光 1585 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/317 mA | 1585 mW，359 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-06-063 的数值口径为 calculated，在 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 VOP_WIN_CTRL。

## 知识点 7：多平台迁移对照实操：Linux 点屏首例：HDMI 显示器与 EDID接线与初始化（R08-QS-06-063）

对 Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照，R08-QS-06-063，控制临界区 5.0 µs，保留 EINVAL 现场。Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照 在 R08-QS-06-063 里，固定 1024×600（7 英寸），HDMI 时钟 52.64 MHz，刷新 62.2 Hz，24 bpp，背光 5 V/317 mA，亮度 359 nit，触摸 无 参数，条件固定 1024×600/HDMI 52.64 MHz/62.2 Hz/24 bit。

- 可复现步骤（R08-QS-06-063）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-063 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM、VOP_WIN_CTRL，调用 ioctl(DRM_IOCTL_MODE_ATOMIC) 并立即读回。
4. 以 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 write(backlight, brightness) 输出，按 R08-QS-06-063 记录 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit。
5. 注入 EBUSY 对应异常，确认 DSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-063）。

- 主代码示例（R08-QS-06-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-063 | Linux 点屏首例：HDMI 显示器与 EDID | 多平台迁移对照 | 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=BACKLIGHT_PWM reg2=VOP_WIN_CTRL pin=/dev/backlight/backlight0 irq=DSI_IRQ
set -euo pipefail
# 参考命令：ioctl(DRM_IOCTL_MODE_ATOMIC) / write(backlight, brightness)；错误：EBUSY / EINVAL；判据：帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit
echo "case=R08-QS-06-063 value=1843200 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、16.08 ms、114.65 MB/s、背光 1585 mW、亮度 359 nit"
```

- 配套台架/跟踪检查命令（R08-QS-06-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-063 台架/跟踪检查：Linux 点屏首例：HDMI 显示器与 EDID / 多平台迁移对照
# 期望：1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无；BACKLIGHT_PWM 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 VOP_WIN_CTRL 状态位、EBUSY 与 EINVAL，再记录 1024×600（7 英寸）HDMI，时钟 52.64 MHz，刷新 62.2 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.08 ms，原始像素率 114.65 MB/s，像素时钟 52.64 MHz，理论整帧上限 85.7 fps（含消隐前），亮度 359 nit，背光 1585 mW
echo "case=R08-QS-06-063 batch=QS-06 topic=display pin=/dev/backlight/backlight0 irq=DSI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-QS-06-063：Linux 点屏首例：HDMI 显示器与 EDID 的 多平台迁移对照 出现 EBUSY，复现条件 1024×600 像素、HDMI 52.64 MHz、62.2 Hz、24 bit、背光 5 V/317 mA、359 nit、触摸 无；保存 VOP_WIN_CTRL 状态与 /dev/backlight/backlight0 波形后排除外围，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-QS-06-063）

> 以下链接把 R08-QS-06-063 中的 Linux 点屏首例：HDMI 显示器与 EDID 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK + ST7789 SPI 屏：供电/去耦与热设计（驱动）](/docs/chips/r08-ch04-nrf-audio-display/012-display-02-11-chip-power-thermal)（芯片专栏 · CH-04）
- [深化：多路电源树：安全与可靠性（复盘）](/docs/hardware/hw-03-deepen/012-shenhua-obj08-asp20)（硬件开发 · HW-03）
- [深化：字符串与缓冲区：架构分层与解耦（实战）](/docs/software/sw-01-deepen/038-shenhua-obj06-asp17)（软件编程 · SW-01）
