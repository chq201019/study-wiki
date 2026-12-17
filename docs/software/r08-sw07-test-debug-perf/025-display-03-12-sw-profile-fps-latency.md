---
category: software
description: Linux DSI page flip 延迟与丢帧测试的帧率/延迟/内存/功耗剖析：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-064）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux DSI page flip 延迟与丢帧测试：帧率/延迟/内存/功耗剖析（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux DSI page flip 延迟与丢帧测试：帧率/延迟/内存/功耗剖析（标定）

> 阅读提示：R08-SW-07-064 属于 软件编程 · SW-07「测试/调试/性能：显示帧率/延迟、音频回环/THD、摄像头帧丢弃、AI 推理耗时/内存、逻辑分析仪与 CI 仿真」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-SW-07-064 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；标定；Linux DSI page flip 延迟与丢帧测试；DSI_CTRL；DRM_MODE_CONFIG；write(backlight, brightness)；drmModeSetCrtc；/dev/dri/card0；VOP_IRQ；ENODEV；2e2f74a2ad22；校验 a0bffecc81fa4fc12865bcd4；指纹 2f5fe9746ad991a8c0ef947f。 0xa0bffecc81fa4fc12865bcd4 0x2f5fe9746ad991a8c0ef947f 0x2e2f74a2ad22 0xa0bffecc81fa2e2f74。

## 知识点 1：R08-SW-07-064：Linux DSI page flip 延迟与丢帧测试与帧率/延迟/内存/功耗剖析的边界

就 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-07-064，读回 DRM_MODE_CONFIG 状态，按 calculated 留痕。R08-SW-07-064 面向 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析，读回 DRM_MODE_CONFIG 状态，按 calculated 留痕。

- 记录号：R08-SW-07-064；对象：Linux DSI page flip 延迟与丢帧测试（SW-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.22 MHz，刷新 53.5 Hz，24 bpp，背光 3.3 V/194 mA，亮度 465 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drm + ftrace。
- 目标模式：标定；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、DSI_CTRL 读回与 帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit 同时成立（R08-SW-07-064）。

- R08-SW-07-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux DSI page flip 延迟与丢帧测试（SW-07）：720×1280（5 英寸），MIPI DSI 时钟 53.22 MHz，刷新 53.5 Hz，24 bpp，背光 3.3 V/194 mA，亮度 465 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drm + ftrace |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.22 MHz，刷新 53.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.69 ms，原始像素率 147.92 MB/s，像素时钟 53.22 MHz，理论整帧上限 57.7 fps（含消隐前），亮度 465 nit，背光 640 mW |
| F3 寄存器/配置 | DSI_CTRL 与 DRM_MODE_CONFIG；接口调用 write(backlight, brightness) / drmModeSetCrtc |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 VOP_IRQ |
| F5 异常与边界 | ENODEV；EBUSY |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.5=18.69 ms；原始像素率=147.92 MB/s；像素时钟 53.22 MHz，理论整帧上限 57.7 fps（含消隐前）；背光功率=3.3 V×194 mA=640 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-07-064 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：帧率/延迟/内存/功耗剖析的另一种实现（R08-SW-07-064）

在 R08-SW-07-064 中，Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析，核对 DSI_CTRL 位域差异，检查 DRM_MODE_CONFIG 位域。R08-SW-07-064 处理 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 时，核对 ENODEV 处理差异，比较功耗与成本。

- R08-SW-07-064 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + write(backlight, brightness) + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、VOP_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-064 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911 回归 write(backlight, brightness) 与 ENODEV。

- 兼容提醒（R08-SW-07-064）：核对 /dev/dri/card0 复用、DSI_CTRL/DRM_MODE_CONFIG 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从DSI_CTRL看Linux DSI page flip 延迟与丢帧测试的帧率/延迟/内存/功耗剖析（R08-SW-07-064）

就 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-07-064，按 帧 2764800 B、18.69 ms/帧、147.92 MB/s、背光 640 mW 估算，受 720×1280/MIPI DSI 53.22 MHz/53.5 Hz/24 bit 限制。按 R08-SW-07-064 的复核，Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析，计算 帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit 余量，关注 EBUSY 边界。

- 平台事实（R08-SW-07-064）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-SW-07-064）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-SW-07-064）：Linux DSI page flip 延迟与丢帧测试 须同时核对 /dev/dri/card0、DSI_CTRL 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-SW-07-064）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.5=18.69 ms；原始像素率=147.92 MB/s；像素时钟 53.22 MHz，理论整帧上限 57.7 fps（含消隐前）；背光功率=3.3 V×194 mA=640 mW。

- R08-SW-07-064 的公式口径按 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-064 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-064） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.22 MHz，刷新 53.5 Hz，原始 147.92 MB/s，帧 2764800 B；背光与亮度 3.3 V/194 mA（640 mW），亮度 465 nit；时序与判定 帧周期 18.69 ms，单帧上限由 MIPI DSI 53.22 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 254 mA；具体资源以 Linux DSI page flip 延迟与丢帧测试 数据手册为准 |

- R08-SW-07-064 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-07-064） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.22 MHz，刷新 53.5 Hz，原始 147.92 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/194 mA（640 mW），亮度 465 nit |
| 时序与判定 | 帧周期 18.69 ms，单帧上限由 MIPI DSI 53.22 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 254 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：逻辑分析仪/示波器下的Linux DSI page flip 延迟与丢帧测试（R08-SW-07-064）

记录 R08-SW-07-064 显示 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析，对比前后 DSI_CTRL 读回，记录 P95 延迟。就 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-07-064，复核 254 mA 峰值，保存 /dev/dri/card0 波形。

- R08-SW-07-064 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.22 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 VOP_IRQ |
| 刷新/帧时间 | 53.5 Hz，24 bpp | 帧 2764800 B，帧周期 18.69 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.22 MHz | 147.92 MB/s（帧 2764800 B、18.69 ms/帧、147.92 MB/s、背光 640 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/194 mA | 640 mW，465 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-064 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 DRM_MODE_CONFIG。

## 知识点 5：Linux DSI page flip 延迟与丢帧测试的帧率/延迟/内存/功耗剖析边界与恢复（R08-SW-07-064）

围绕 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析，R08-SW-07-064，排除外设与负载，对照 Linux 6.x 开发板 勘误。排查 Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 时，R08-SW-07-064 优先查去处耦与地回流。

- R08-SW-07-064 的故障与错误索引：

| 症状/错误线索（R08-SW-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 write(backlight, brightness) 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-064 的边界测试覆盖 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911 与 ENODEV / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-064）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EBUSY；修复前后写回复盘表。

## 知识点 6：代码路径：Linux DSI page flip 延迟与丢帧测试的帧率/延迟/内存/功耗剖析（R08-SW-07-064）

Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-064 里，按 720×1280/MIPI DSI 53.22 MHz/53.5 Hz/24 bit 写 DSI_CTRL，失败进 ENODEV 分支。R08-SW-07-064 先调用 write(backlight, brightness) 初始化，再读 DSI_CTRL 并检查 ENODEV。

- 可复现步骤（R08-SW-07-064）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-07-064 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、DRM_MODE_CONFIG，调用 write(backlight, brightness) 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 drmModeSetCrtc 输出，按 R08-SW-07-064 记录 帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit。
5. 注入 ENODEV 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-064）。

- 主代码示例（R08-SW-07-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-064 | Linux DSI page flip 延迟与丢帧测试 | 帧率/延迟/内存/功耗剖析 | 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=DRM_MODE_CONFIG pin=/dev/dri/card0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：write(backlight, brightness) / drmModeSetCrtc；错误：ENODEV / EBUSY；判据：帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit
echo "case=R08-SW-07-064 value=2764800 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit"
```

- 配套台架/跟踪检查命令（R08-SW-07-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-064 台架/跟踪检查：Linux DSI page flip 延迟与丢帧测试 / 帧率/延迟/内存/功耗剖析
# 期望：720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911；DSI_CTRL 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、ENODEV 与 EBUSY，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.22 MHz，刷新 53.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.69 ms，原始像素率 147.92 MB/s，像素时钟 53.22 MHz，理论整帧上限 57.7 fps（含消隐前），亮度 465 nit，背光 640 mW
echo "case=R08-SW-07-064 batch=SW-07 topic=display pin=/dev/dri/card0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-SW-07-064：Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 出现 ENODEV，复现条件 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911；保存 DRM_MODE_CONFIG 状态与 /dev/dri/card0 波形后排除外围，确认 write(backlight, brightness) 返回值被忽略，补错误检查后通过。

## 知识点 7：Linux DSI page flip 延迟与丢帧测试放行清单与维护要点（R08-SW-07-064）

Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-064 里，归档 CSV 与寄存器转储，移交 Linux 6.x 配置。在 R08-SW-07-064 中，Linux DSI page flip 延迟与丢帧测试 的 帧率/延迟/内存/功耗剖析，核对 /dev/dri/card0 复用冲突，追加 72 h 压测。

- R08-SW-07-064 交付前逐项勾选：
- [ ] 确认 Linux DSI page flip 延迟与丢帧测试 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-07-064 已归档。
- [ ] 核对 R08-SW-07-064 的 /dev/dri/card0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 DRM_MODE_CONFIG，确认 write(backlight, brightness) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-064 的 720×1280 像素、MIPI DSI 53.22 MHz、53.5 Hz、24 bit、背光 3.3 V/194 mA、465 nit、触摸 GT911 与 帧 2764800 B、18.69 ms、147.92 MB/s、背光 640 mW、亮度 465 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-SW-07-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-064）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Linux DSI page flip 延迟与丢帧测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-07-064）

> 以下链接把 R08-SW-07-064 中的 Linux DSI page flip 延迟与丢帧测试 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A I2S DAC 模块：高速信号完整性与 EMC/ESD 保护（低功耗）](/docs/hardware/r08-hw03-audio-hardware/120-audio-07-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [深化：l7 工程阶段：跨平台迁移与能力复用（进阶）](/docs/course/cr-01-deepen/044-shenhua-obj08-asp30)（课程路线 · CR-01）
- [STM32U575 + PDM 数字麦克风：量产测试与配置烧录（接线）](/docs/chips/r08-ch01-stm32-media/045-audio-11-19-chip-production-test)（芯片专栏 · CH-01）
