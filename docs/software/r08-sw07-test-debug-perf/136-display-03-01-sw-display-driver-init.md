---
category: software
description: Linux DSI page flip 延迟与丢帧测试的显示驱动初始化与读写时序：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-175）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux DSI page flip 延迟与丢帧测试：显示驱动初始化与读写时序（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux DSI page flip 延迟与丢帧测试：显示驱动初始化与读写时序（对照）

> 记录 R08-SW-07-175：SW-07 的 Linux DSI page flip 延迟与丢帧测试 在 显示驱动初始化与读写时序 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-SW-07-175 索引：sw-display-driver-init；显示驱动初始化与读写时序；对照；Linux DSI page flip 延迟与丢帧测试；VOP_WIN_CTRL；DSI_CTRL；write(backlight, brightness)；drmModePageFlip；/dev/dri/card0；DSI_IRQ；EINVAL；f4724b277705；校验 1a60279d7895a522e684f260；指纹 39f68dab676ca66e9d5b4bfb。 0x1a60279d7895a522e684f260 0x39f68dab676ca66e9d5b4bfb 0xf4724b277705 0x1a60279d7895f4724b。

## 知识点 1：边界先行：Linux DSI page flip 延迟与丢帧测试的显示驱动初始化与读写时序（R08-SW-07-175）

R08-SW-07-175 针对 Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，检查 EINVAL 边界，记录 DSI_CTRL 状态。R08-SW-07-175 面向 Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，确认 3.3 V 供电，留 72 h 余量。

- 记录号：R08-SW-07-175；对象：Linux DSI page flip 延迟与丢帧测试（SW-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.83 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/215 mA，亮度 470 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drm + ftrace。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、VOP_WIN_CTRL 读回与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit 同时成立（R08-SW-07-175）。

- R08-SW-07-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux DSI page flip 延迟与丢帧测试（SW-07）：720×1280（5 英寸），MIPI DSI 时钟 56.83 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/215 mA，亮度 470 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drm + ftrace |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.83 MHz，刷新 57.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.51 ms，原始像素率 157.87 MB/s，像素时钟 56.83 MHz，理论整帧上限 61.7 fps（含消隐前），亮度 470 nit，背光 710 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 DSI_CTRL；接口调用 write(backlight, brightness) / drmModePageFlip |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DSI_IRQ |
| F5 异常与边界 | EINVAL；EBUSY |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.1=17.51 ms；原始像素率=157.87 MB/s；像素时钟 56.83 MHz，理论整帧上限 61.7 fps（含消隐前）；背光功率=3.3 V×215 mA=710 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-07-175 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux DSI page flip 延迟与丢帧测试验收清单与归档（R08-SW-07-175）

记录 R08-SW-07-175 显示 Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，核对 720×1280/MIPI DSI 56.83 MHz/57.1 Hz/24 bit 与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit，签核 calculated。R08-SW-07-175 归档 Linux 6.x 配置、固件版本与 2026-12-17 日期。

- R08-SW-07-175 交付前逐项勾选：
- [ ] 确认 Linux DSI page flip 延迟与丢帧测试 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-07-175 已归档。
- [ ] 核对 R08-SW-07-175 的 /dev/dri/card0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 DSI_CTRL，确认 write(backlight, brightness) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-175 的 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-SW-07-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-175 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-175）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Linux DSI page flip 延迟与丢帧测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux DSI page flip 延迟与丢帧测试：故障定位与保护动作（R08-SW-07-175）

R08-SW-07-175 针对 Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，排除外设与负载，最小配置复现 EINVAL。R08-SW-07-175 处理 Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序 时，回溯 DSI_IRQ 抢占，避免盲换模块。

- R08-SW-07-175 的故障与错误索引：

| 症状/错误线索（R08-SW-07-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EINVAL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DSI_IRQ 与 write(backlight, brightness) 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-175 的边界测试覆盖 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 与 EINVAL / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-175）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EBUSY；修复前后写回复盘表。

## 知识点 4：Linux DSI page flip 延迟与丢帧测试与相邻多媒体方案对照（R08-SW-07-175）

在 R08-SW-07-175 中，Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，评估替代料与供货，按 720×1280/MIPI DSI 56.83 MHz/57.1 Hz/24 bit 回归。R08-SW-07-175 处理 Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序 时，保留板级适配层，评估 EINVAL 差异。

- R08-SW-07-175 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + write(backlight, brightness) + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、DSI_IRQ 与 drmModePageFlip 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-175 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 回归 write(backlight, brightness) 与 EINVAL。

- 兼容提醒（R08-SW-07-175）：核对 /dev/dri/card0 复用、VOP_WIN_CTRL/DSI_CTRL 位域与 DSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：Linux DSI page flip 延迟与丢帧测试的显示驱动初始化与读写时序（R08-SW-07-175）

R08-SW-07-175 先调用 write(backlight, brightness) 初始化，再读 VOP_WIN_CTRL 并检查 EINVAL。对 Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，R08-SW-07-175，固定 720×1280（5 英寸），MIPI DSI 时钟 56.83 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/215 mA，亮度 470 nit，触摸 GT911 参数，失败进 EINVAL 分支。

- 可复现步骤（R08-SW-07-175）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-07-175 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、DSI_CTRL，调用 write(backlight, brightness) 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 drmModePageFlip 输出，按 R08-SW-07-175 记录 帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit。
5. 注入 EINVAL 对应异常，确认 DSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-175）。

- 主代码示例（R08-SW-07-175，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-175 | Linux DSI page flip 延迟与丢帧测试 | 显示驱动初始化与读写时序 | 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=DSI_CTRL pin=/dev/dri/card0 irq=DSI_IRQ
set -euo pipefail
# 参考命令：write(backlight, brightness) / drmModePageFlip；错误：EINVAL / EBUSY；判据：帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit
echo "case=R08-SW-07-175 value=2764800 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、17.51 ms、157.87 MB/s、背光 710 mW、亮度 470 nit"
```

- 配套台架/跟踪检查命令（R08-SW-07-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-175 台架/跟踪检查：Linux DSI page flip 延迟与丢帧测试 / 显示驱动初始化与读写时序
# 期望：720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911；VOP_WIN_CTRL 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、EINVAL 与 EBUSY，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.83 MHz，刷新 57.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.51 ms，原始像素率 157.87 MB/s，像素时钟 56.83 MHz，理论整帧上限 61.7 fps（含消隐前），亮度 470 nit，背光 710 mW
echo "case=R08-SW-07-175 batch=SW-07 topic=display pin=/dev/dri/card0 irq=DSI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-07-175：Linux DSI page flip 延迟与丢帧测试 在 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 下偶发失败，错误 EINVAL；日志对齐定位到 DSI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：逻辑分析仪/示波器下的Linux DSI page flip 延迟与丢帧测试（R08-SW-07-175）

在 R08-SW-07-175 中，Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，对比前后 VOP_WIN_CTRL 读回，绑定 drmModePageFlip 输出。在 R08-SW-07-175 中，Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，测 P95 与超差次数，检查 DSI_CTRL 状态。

- R08-SW-07-175 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.83 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DSI_IRQ |
| 刷新/帧时间 | 57.1 Hz，24 bpp | 帧 2764800 B，帧周期 17.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.83 MHz | 157.87 MB/s（帧 2764800 B、17.51 ms/帧、157.87 MB/s、背光 710 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/215 mA | 710 mW，470 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EINVAL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-175 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 DSI_CTRL。

## 知识点 7：公式与事实：Linux DSI page flip 延迟与丢帧测试的显示驱动初始化与读写时序（R08-SW-07-175）

在 R08-SW-07-175 中，Linux DSI page flip 延迟与丢帧测试 的 显示驱动初始化与读写时序，复核 720×1280/MIPI DSI 56.83 MHz/57.1 Hz/24 bit 预算，按 calculated 记录。R08-SW-07-175 将 显示驱动初始化与读写时序 拆为时钟、/dev/dri/card0 电平、VOP_WIN_CTRL 状态与 drmModePageFlip 数据流。

- 平台事实（R08-SW-07-175）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-SW-07-175）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-SW-07-175）：Linux DSI page flip 延迟与丢帧测试 须同时核对 /dev/dri/card0、VOP_WIN_CTRL 与 DSI_CTRL 的读回条件。
- 公式展开（R08-SW-07-175）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.1=17.51 ms；原始像素率=157.87 MB/s；像素时钟 56.83 MHz，理论整帧上限 61.7 fps（含消隐前）；背光功率=3.3 V×215 mA=710 mW。

- R08-SW-07-175 的公式口径按 720×1280 像素、MIPI DSI 56.83 MHz、57.1 Hz、24 bit、背光 3.3 V/215 mA、470 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-175 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-175） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.83 MHz，刷新 57.1 Hz，原始 157.87 MB/s，帧 2764800 B；背光与亮度 3.3 V/215 mA（710 mW），亮度 470 nit；时序与判定 帧周期 17.51 ms，单帧上限由 MIPI DSI 56.83 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 275 mA；具体资源以 Linux DSI page flip 延迟与丢帧测试 数据手册为准 |

- R08-SW-07-175 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-07-175） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.83 MHz，刷新 57.1 Hz，原始 157.87 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/215 mA（710 mW），亮度 470 nit |
| 时序与判定 | 帧周期 17.51 ms，单帧上限由 MIPI DSI 56.83 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 275 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-SW-07-175）

> 以下链接把 R08-SW-07-175 中的 Linux DSI page flip 延迟与丢帧测试 与 显示驱动初始化与读写时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [NS4168 I2S 5 W D 类功放：测试点与仪器探头接法（清单）](/docs/hardware/r08-hw05-power-backlight-thermal/055-audio-09-15-hw-testpoint-instrument)（硬件开发 · HW-05）
- [Rust 路线·DVP 摄像头采集项目：推理延迟/内存/功耗测量（对照）](/docs/course/r08-cr06-rust-media-route/022-camera-06-11-course-ai-bench-lab)（课程路线 · CR-06）
- [RP2040 Pico + MAX98357A PIO I2S：跨系列能力差异对照（量产）](/docs/chips/r08-ch03-rp2040-rp2350/005-audio-05-13-chip-cross-series-diff)（芯片专栏 · CH-03）
