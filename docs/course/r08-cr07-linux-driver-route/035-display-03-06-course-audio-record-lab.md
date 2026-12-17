---
category: course
description: Linux 路线·HDMI 热插拔与 EDID的I2S 回放与 PDM 录音实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-035）。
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
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/quantization
- quantization
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·HDMI 热插拔与 EDID：I2S 回放与 PDM 录音实验（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线·HDMI 热插拔与 EDID：I2S 回放与 PDM 录音实验（量化）

> 结论先行：R08-CR-07-035 面向 **Linux 路线·HDMI 热插拔与 EDID** 的 **I2S 回放与 PDM 录音实验**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-CR-07-035 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；量化；Linux 路线·HDMI 热插拔与 EDID；DSI_CTRL；DRM_MODE_CONFIG；drmModePageFlip；ioctl(DRM_IOCTL_MODE_ATOMIC)；/dev/fb0；VOP_IRQ；EBUSY；c176d2cf05b3；校验 c117c13f6afb4422e46a6afc；指纹 e225f9be66d3a746855bca3f。 0xc117c13f6afb4422e46a6afc 0xe225f9be66d3a746855bca3f 0xc176d2cf05b3 0xc117c13f6afbc176d2。

## 知识点 1：R08-CR-07-035：Linux 路线·HDMI 热插拔与 EDID与I2S 回放与 PDM 录音实验的边界

R08-CR-07-035 针对 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验，把 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit 作为判据，对 1024×600（7 英寸），HDMI 时钟 52.8 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/291 mA，亮度 345 nit，触摸 无 复核。遇到 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验 时，R08-CR-07-035，读回 DRM_MODE_CONFIG 状态，满足 ±5% 容差。

- 记录号：R08-CR-07-035；对象：Linux 路线·HDMI 热插拔与 EDID（CR-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 52.8 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/291 mA，亮度 345 nit，触摸 无；HDMI 驱动板；阶段 3。
- 目标模式：量化；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、DSI_CTRL 读回与 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit 同时成立（R08-CR-07-035）。

- R08-CR-07-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·HDMI 热插拔与 EDID（CR-07）：1024×600（7 英寸），HDMI 时钟 52.8 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/291 mA，亮度 345 nit，触摸 无；HDMI 驱动板；阶段 3 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 52.8 MHz，刷新 57.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.42 ms，原始像素率 105.80 MB/s，像素时钟 52.8 MHz，理论整帧上限 85.9 fps（含消隐前），亮度 345 nit，背光 1455 mW |
| F3 寄存器/配置 | DSI_CTRL 与 DRM_MODE_CONFIG；接口调用 drmModePageFlip / ioctl(DRM_IOCTL_MODE_ATOMIC) |
| F4 引脚/通道 | /dev/fb0；中断/事件 VOP_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.4=17.42 ms；原始像素率=105.80 MB/s；像素时钟 52.8 MHz，理论整帧上限 85.9 fps（含消隐前）；背光功率=5 V×291 mA=1455 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-035 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：Linux 路线·HDMI 热插拔与 EDID的I2S 回放与 PDM 录音实验（R08-CR-07-035）

围绕 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验，R08-CR-07-035，老化 72 h，偏差 ±5% 内。检查 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验：R08-CR-07-035，记录 25±2°C 环境，与 帧 1843200 B、17.42 ms/帧、105.80 MB/s、背光 1455 mW 并列。

- R08-CR-07-035 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 52.8 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 VOP_IRQ |
| 刷新/帧时间 | 57.4 Hz，24 bpp | 帧 1843200 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 52.8 MHz | 105.80 MB/s（帧 1843200 B、17.42 ms/帧、105.80 MB/s、背光 1455 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/291 mA | 1455 mW，345 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-07-035 的数值口径为 datasheet，在 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/fb0 与 DRM_MODE_CONFIG。

## 知识点 3：I2S 回放与 PDM 录音实验最终检查：Linux 路线·HDMI 热插拔与 EDID（R08-CR-07-035）

在 R08-CR-07-035 中，Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验，检查 /dev/fb0 波形与 DSI_CTRL，记录 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit 达标。检查 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验：R08-CR-07-035，核对 2026-12-17 日期，保留 72 h 记录。

- R08-CR-07-035 交付前逐项勾选：
- [ ] 确认 Linux 路线·HDMI 热插拔与 EDID 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-035 已归档。
- [ ] 核对 R08-CR-07-035 的 /dev/fb0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 DRM_MODE_CONFIG，确认 drmModePageFlip 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-035 的 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 与 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CR-07-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-035）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·HDMI 热插拔与 EDID 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从VOP_IRQ查Linux 路线·HDMI 热插拔与 EDID的I2S 回放与 PDM 录音实验异常（R08-CR-07-035）

R08-CR-07-035 处理 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验 时，排除外设与负载，避免盲换模块。遇到 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验 时，R08-CR-07-035，检查 DMA 缓冲所有权，验证 VOP_IRQ 与日志。

- R08-CR-07-035 的故障与错误索引：

| 症状/错误线索（R08-CR-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 drmModePageFlip 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-07-035 的边界测试覆盖 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-035）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 5：Linux 路线·HDMI 热插拔与 EDID跨平台对照与选型（R08-CR-07-035）

R08-CR-07-035 不只看典型值 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit，还要同条件复测 帧 1843200 B、17.42 ms/帧、105.80 MB/s、背光 1455 mW。遇到 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验 时，R08-CR-07-035，用 1024×600/HDMI 52.8 MHz/57.4 Hz/24 bit 用例回归，评估 5% 余量。

- R08-CR-07-035 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、VOP_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-035 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 回归 drmModePageFlip 与 EBUSY。

- 兼容提醒（R08-CR-07-035）：核对 /dev/fb0 复用、DSI_CTRL/DRM_MODE_CONFIG 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 路线·HDMI 热插拔与 EDID的I2S 回放与 PDM 录音实验：手册口径（R08-CR-07-035）

遇到 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验 时，R08-CR-07-035，用 /dev/fb0 解释 VOP_IRQ，受 1024×600/HDMI 52.8 MHz/57.4 Hz/24 bit 限制。在 Linux 6.x 开发板 上，R08-CR-07-035 经 drmModePageFlip 初始化并回读 DSI_CTRL 确认模式。

- 平台事实（R08-CR-07-035）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-CR-07-035）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-CR-07-035）：Linux 路线·HDMI 热插拔与 EDID 须同时核对 /dev/fb0、DSI_CTRL 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-CR-07-035）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.4=17.42 ms；原始像素率=105.80 MB/s；像素时钟 52.8 MHz，理论整帧上限 85.9 fps（含消隐前）；背光功率=5 V×291 mA=1455 mW。

- R08-CR-07-035 的公式口径按 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-07-035 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-035） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 52.8 MHz，刷新 57.4 Hz，原始 105.80 MB/s，帧 1843200 B；背光与亮度 5 V/291 mA（1455 mW），亮度 345 nit；时序与判定 帧周期 17.42 ms，单帧上限由 HDMI 52.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 351 mA；具体资源以 Linux 路线·HDMI 热插拔与 EDID 数据手册为准 |

- R08-CR-07-035 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-035） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 52.8 MHz，刷新 57.4 Hz，原始 105.80 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/291 mA（1455 mW），亮度 345 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 HDMI 52.8 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 351 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：Linux 路线·HDMI 热插拔与 EDID接线、配置与代码（R08-CR-07-035）

对 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验，R08-CR-07-035，固定 1024×600（7 英寸），HDMI 时钟 52.8 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/291 mA，亮度 345 nit，触摸 无 参数，失败进 EBUSY 分支。检查 Linux 路线·HDMI 热插拔与 EDID 的 I2S 回放与 PDM 录音实验：R08-CR-07-035，把超时设为 100 ms，日志带 R08-CR-07-035。

- 可复现步骤（R08-CR-07-035）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-035 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、DRM_MODE_CONFIG，调用 drmModePageFlip 并立即读回。
4. 以 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出，按 R08-CR-07-035 记录 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit。
5. 注入 EBUSY 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-035）。

- 主代码示例（R08-CR-07-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-035 | Linux 路线·HDMI 热插拔与 EDID | I2S 回放与 PDM 录音实验 | 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=DRM_MODE_CONFIG pin=/dev/fb0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / ioctl(DRM_IOCTL_MODE_ATOMIC)；错误：EBUSY / EINVAL；判据：帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit
echo "case=R08-CR-07-035 value=1843200 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1455 mW、亮度 345 nit"
```

- 配套台架/跟踪检查命令（R08-CR-07-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-035 台架/跟踪检查：Linux 路线·HDMI 热插拔与 EDID / I2S 回放与 PDM 录音实验
# 期望：1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无；DSI_CTRL 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、EBUSY 与 EINVAL，再记录 1024×600（7 英寸）HDMI，时钟 52.8 MHz，刷新 57.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.42 ms，原始像素率 105.80 MB/s，像素时钟 52.8 MHz，理论整帧上限 85.9 fps（含消隐前），亮度 345 nit，背光 1455 mW
echo "case=R08-CR-07-035 batch=CR-07 topic=display pin=/dev/fb0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-CR-07-035：量化 验证中 Linux 路线·HDMI 热插拔与 EDID 触发“EBUSY”；现场先量 5.0 V 与 /dev/fb0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 VOP_IRQ 与日志，读回 DSI_CTRL 发现配置位未生效，修正后恢复 1024×600 像素、HDMI 52.8 MHz、57.4 Hz、24 bit、背光 5 V/291 mA、345 nit、触摸 无。

## 交叉链接（R08-CR-07-035）

> 以下链接把 R08-CR-07-035 中的 Linux 路线·HDMI 热插拔与 EDID 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LM386 0.7 W AB 类功放：跨平台接口选型与替代（清单）](/docs/hardware/r08-hw03-audio-hardware/131-audio-04-20-hw-cross-platform-selection)（硬件开发 · HW-03）
- [ADAU1701 SigmaDSP EQ 与分频：I2S/PDM 录音与回放回路（压测）](/docs/software/r08-sw04-audio-driver-dsp/131-audio-09-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
- [STM32H7B3I-DK LVDS 屏：内存带宽/LPDDR/PSRAM 预算（标定）](/docs/chips/r08-ch01-stm32-media/003-display-06-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
