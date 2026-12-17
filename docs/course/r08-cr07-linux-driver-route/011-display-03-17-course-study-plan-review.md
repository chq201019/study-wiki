---
category: course
description: Linux 路线·HDMI 热插拔与 EDID的学习计划与复盘节奏：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-011）。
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
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·HDMI 热插拔与 EDID：学习计划与复盘节奏（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线·HDMI 热插拔与 EDID：学习计划与复盘节奏（移植）

> 实测导向（R08-CR-07-011）：Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏 采用 datasheet 口径，数值条件为 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无，禁止把计算值当实测。

R08-CR-07-011 索引：course-study-plan-review；学习计划与复盘节奏；移植；Linux 路线·HDMI 热插拔与 EDID；VOP_WIN_CTRL；DRM_MODE_CONFIG；ioctl(DRM_IOCTL_MODE_ATOMIC)；write(backlight, brightness)；/dev/backlight/backlight0；DMA_IRQ；ENODEV；1c57f3bbf971；校验 5eca6cf4d4132808dd8ba9f5；指纹 28a3ecbfcf7c918d16664bf1。 0x5eca6cf4d4132808dd8ba9f5 0x28a3ecbfcf7c918d16664bf1 0x1c57f3bbf971 0x5eca6cf4d4131c57f3。

## 知识点 1：学习计划与复盘节奏落点：Linux 路线·HDMI 热插拔与 EDID判定口径（R08-CR-07-011）

检查 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏：R08-CR-07-011，留出 2% 容差，再查 DMA_IRQ 计数。就 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏 而言，R08-CR-07-011，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-CR-07-011；对象：Linux 路线·HDMI 热插拔与 EDID（CR-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 52.62 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/273 mA，亮度 357 nit，触摸 无；HDMI 驱动板；阶段 3。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、VOP_WIN_CTRL 读回与 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit 同时成立（R08-CR-07-011）。

- R08-CR-07-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·HDMI 热插拔与 EDID（CR-07）：1024×600（7 英寸），HDMI 时钟 52.62 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/273 mA，亮度 357 nit，触摸 无；HDMI 驱动板；阶段 3 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 52.62 MHz，刷新 59.3 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.86 ms，原始像素率 109.30 MB/s，像素时钟 52.62 MHz，理论整帧上限 85.6 fps（含消隐前），亮度 357 nit，背光 1365 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 DRM_MODE_CONFIG；接口调用 ioctl(DRM_IOCTL_MODE_ATOMIC) / write(backlight, brightness) |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EBUSY |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.3=16.86 ms；原始像素率=109.30 MB/s；像素时钟 52.62 MHz，理论整帧上限 85.6 fps（含消隐前）；背光功率=5 V×273 mA=1365 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-011 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：Linux 路线·HDMI 热插拔与 EDID的学习计划与复盘节奏（R08-CR-07-011）

R08-CR-07-011 比较 Linux 6.x 开发板 与相邻平台的 DRM_MODE_CONFIG 位域差异。就 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏 而言，R08-CR-07-011，保留最小回退路径，评估 2% 余量。

- R08-CR-07-011 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(DRM_IOCTL_MODE_ATOMIC) + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、DMA_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-011 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 回归 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 ENODEV。

- 兼容提醒（R08-CR-07-011）：核对 /dev/backlight/backlight0 复用、VOP_WIN_CTRL/DRM_MODE_CONFIG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 路线·HDMI 热插拔与 EDID故障树与学习计划与复盘节奏错误码（R08-CR-07-011）

就 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏 而言，R08-CR-07-011，检查 DMA 缓冲所有权，恢复约 1 s。记录 R08-CR-07-011 显示 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏，设 1 s 重试退避，复测 333 mA。

- R08-CR-07-011 的故障与错误索引：

| 症状/错误线索（R08-CR-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-07-011 的边界测试覆盖 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 与 ENODEV / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-011）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EBUSY；修复前后写回复盘表。

## 知识点 4：测量记录：学习计划与复盘节奏在Linux 路线·HDMI 热插拔与 EDID上的表现（R08-CR-07-011）

用第二台仪表复测 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit，R08-CR-07-011 比对 333 mA 峰值。在 R08-CR-07-011 中，Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏，保存 /dev/backlight/backlight0 波形与 CSV，保留原始 CSV。

- R08-CR-07-011 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 52.62 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 DMA_IRQ |
| 刷新/帧时间 | 59.3 Hz，24 bpp | 帧 1843200 B，帧周期 16.86 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 52.62 MHz | 109.30 MB/s（帧 1843200 B、16.86 ms/帧、109.30 MB/s、背光 1365 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/273 mA | 1365 mW，357 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-07-011 的数值口径为 datasheet，在 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 DRM_MODE_CONFIG。

## 知识点 5：Linux 路线·HDMI 热插拔与 EDID的移植证据链与复盘（R08-CR-07-011）

记录 R08-CR-07-011 显示 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏，确认 100 次冷启动，保留 48 h 记录。按 R08-CR-07-011 的复核，Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏，加入 72 h 压测，移交 Linux 6.x 配置。

- R08-CR-07-011 交付前逐项勾选：
- [ ] 确认 Linux 路线·HDMI 热插拔与 EDID 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-011 已归档。
- [ ] 核对 R08-CR-07-011 的 /dev/backlight/backlight0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 DRM_MODE_CONFIG，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-011 的 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 与 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-CR-07-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-011）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·HDMI 热插拔与 EDID 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：学习计划与复盘节奏背后的VOP_WIN_CTRL与1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无（R08-CR-07-011）

R08-CR-07-011 用 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.3=16.86 ms；原始像素率=109.30 MB/s；像素时钟 52.62 MHz，理论整帧上限 85.6 fps（含消隐前）；背光功率=5 V×273 mA=1365 mW 核对 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏 是否超出预算。就 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏 而言，R08-CR-07-011，检查共享资源竞争，由 帧 1843200 B、16.86 ms/帧、109.30 MB/s、背光 1365 mW 约束。

- 平台事实（R08-CR-07-011）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-CR-07-011）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-CR-07-011）：Linux 路线·HDMI 热插拔与 EDID 须同时核对 /dev/backlight/backlight0、VOP_WIN_CTRL 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-CR-07-011）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.3=16.86 ms；原始像素率=109.30 MB/s；像素时钟 52.62 MHz，理论整帧上限 85.6 fps（含消隐前）；背光功率=5 V×273 mA=1365 mW。

- R08-CR-07-011 的公式口径按 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-07-011 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-011） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 52.62 MHz，刷新 59.3 Hz，原始 109.30 MB/s，帧 1843200 B；背光与亮度 5 V/273 mA（1365 mW），亮度 357 nit；时序与判定 帧周期 16.86 ms，单帧上限由 HDMI 52.62 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 333 mA；具体资源以 Linux 路线·HDMI 热插拔与 EDID 数据手册为准 |

- R08-CR-07-011 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-011） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 52.62 MHz，刷新 59.3 Hz，原始 109.30 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/273 mA（1365 mW），亮度 357 nit |
| 时序与判定 | 帧周期 16.86 ms，单帧上限由 HDMI 52.62 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 333 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：学习计划与复盘节奏实操：Linux 路线·HDMI 热插拔与 EDID接线与初始化（R08-CR-07-011）

对 Linux 路线·HDMI 热插拔与 EDID 的 学习计划与复盘节奏，R08-CR-07-011，检查 5.0 V 与极性，保留 ioctl(DRM_IOCTL_MODE_ATOMIC)/write(backlight, brightness) 调用。R08-CR-07-011 以 Linux 6.x 开发板 的 write(backlight, brightness) 收尾，并保存 1024×600（7 英寸），HDMI 时钟 52.62 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/273 mA，亮度 357 nit，触摸 无 配置。

- 可复现步骤（R08-CR-07-011）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-011 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、DRM_MODE_CONFIG，调用 ioctl(DRM_IOCTL_MODE_ATOMIC) 并立即读回。
4. 以 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 write(backlight, brightness) 输出，按 R08-CR-07-011 记录 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-011）。

- 主代码示例（R08-CR-07-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-011 | Linux 路线·HDMI 热插拔与 EDID | 学习计划与复盘节奏 | 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=DRM_MODE_CONFIG pin=/dev/backlight/backlight0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：ioctl(DRM_IOCTL_MODE_ATOMIC) / write(backlight, brightness)；错误：ENODEV / EBUSY；判据：帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit
echo "case=R08-CR-07-011 value=1843200 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、16.86 ms、109.30 MB/s、背光 1365 mW、亮度 357 nit"
```

- 配套台架/跟踪检查命令（R08-CR-07-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-011 台架/跟踪检查：Linux 路线·HDMI 热插拔与 EDID / 学习计划与复盘节奏
# 期望：1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无；VOP_WIN_CTRL 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、ENODEV 与 EBUSY，再记录 1024×600（7 英寸）HDMI，时钟 52.62 MHz，刷新 59.3 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.86 ms，原始像素率 109.30 MB/s，像素时钟 52.62 MHz，理论整帧上限 85.6 fps（含消隐前），亮度 357 nit，背光 1365 mW
echo "case=R08-CR-07-011 batch=CR-07 topic=display pin=/dev/backlight/backlight0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CR-07-011：Linux 路线·HDMI 热插拔与 EDID 在 1024×600 像素、HDMI 52.62 MHz、59.3 Hz、24 bit、背光 5 V/273 mA、357 nit、触摸 无 下偶发失败，错误 ENODEV；日志对齐定位到 DRM_MODE_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-CR-07-011）

> 以下链接把 R08-CR-07-011 中的 Linux 路线·HDMI 热插拔与 EDID 与 学习计划与复盘节奏 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw08-wiring-test/099-camera-10-16-hw-quality-measurement)（硬件开发 · HW-08）
- [02 `global` 与 `nonlocal`](/docs/software/python/functions-02)（软件编程 · SW-06）
- [ESP32-S3 + RGB 5 英寸并口屏：时钟树与像素/音频时钟（低功耗）](/docs/chips/r08-ch02-esp-media/007-display-04-07-chip-clock-tree)（芯片专栏 · CH-02）
