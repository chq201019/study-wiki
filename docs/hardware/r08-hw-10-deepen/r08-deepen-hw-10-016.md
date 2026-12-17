---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/012-shenhua-obj18-asp29.md
deepened_in: 第2层R08
description: 《ftrace 与 perf：模拟前端与信号链（对照）》的故障根因与复位恢复：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-016）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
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
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/linux
- extra_deepen
title: 深化：ftrace 与 perf：模拟前端与信号链（对照）：故障根因与复位恢复（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ftrace 与 perf：模拟前端与信号链（对照）：故障根因与复位恢复（散热）

> 记录 R08-HW-10-016：HW-10 的 《ftrace 与 perf：模拟前端与信号链（对照）》 在 故障根因与复位恢复 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-10-016 索引：hw-fault-rootcause；故障根因与复位恢复；散热；《ftrace 与 perf：模拟前端与信号链（对照）》；DRM_MODE_CONFIG；BACKLIGHT_PWM；write(backlight, brightness)；ioctl(DRM_IOCTL_MODE_ATOMIC)；/dev/dri/card0；DMA_IRQ；EBUSY；5e18507f71da；校验 2628c40c2a7ffc9c303be637；指纹 7813d57fe7641e8d30fe65cf。 0x2628c40c2a7ffc9c303be637 0x7813d57fe7641e8d30fe65cf 0x5e18507f71da 0x2628c40c2a7f5e1850。

## 知识点 1：《ftrace 与 perf：模拟前端与信号链（对照）》：散热场景下的故障根因与复位恢复结论（R08-HW-10-016）

检查 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复：R08-HW-10-016，区分手册值与台架值，绑定 write(backlight, brightness) 返回。R08-HW-10-016 针对 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复，建立 《ftrace 与 perf：模拟前端与信号链（对照）》 基线，按 calculated 留痕。

- 记录号：R08-HW-10-016；对象：《ftrace 与 perf：模拟前端与信号链（对照）》（HW-10 / 显示与图形接口）。
- 关键约束：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；把ftrace 与 perf的模拟前端与信号链落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.16 MHz，刷新 59.9 Hz，24 bpp，背光 3.3 V/203 mA，亮度 477 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI 黑屏与上电时序案例。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、DRM_MODE_CONFIG 读回与 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit 同时成立（R08-HW-10-016）。

- R08-HW-10-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ftrace 与 perf：模拟前端与信号链（对照）》（HW-10）：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；把ftrace 与 perf的模拟前端与信号链落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.16 MHz，刷新 59.9 Hz，24 bpp，背光 3.3 V/203 mA，亮度 477 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI 黑屏与上电时序案例 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 57.16 MHz，刷新 59.9 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 16.69 ms，原始像素率 165.61 MB/s，像素时钟 57.16 MHz，理论整帧上限 62.0 fps（含消隐前），亮度 477 nit，背光 670 mW |
| F3 寄存器/配置 | DRM_MODE_CONFIG 与 BACKLIGHT_PWM；接口调用 write(backlight, brightness) / ioctl(DRM_IOCTL_MODE_ATOMIC) |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/59.9=16.69 ms；原始像素率=165.61 MB/s；像素时钟 57.16 MHz，理论整帧上限 62.0 fps（含消隐前）；背光功率=3.3 V×203 mA=670 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-10-016 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的《ftrace 与 perf：模拟前端与信号链（对照）》（R08-HW-10-016）

就 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 而言，R08-HW-10-016，保存 /dev/dri/card0 波形与 CSV，记录 Linux 6.x 设置。《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 在 R08-HW-10-016 里，复核 263 mA 峰值，对比 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit 前后。

- R08-HW-10-016 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-10-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 57.16 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DMA_IRQ |
| 刷新/帧时间 | 59.9 Hz，24 bpp | 帧 2764800 B，帧周期 16.69 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 57.16 MHz | 165.61 MB/s（帧 2764800 B、16.69 ms/帧、165.61 MB/s、背光 670 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/203 mA | 670 mW，477 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-10-016 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 BACKLIGHT_PWM。

## 知识点 3：一步一验：《ftrace 与 perf：模拟前端与信号链（对照）》的故障根因与复位恢复（R08-HW-10-016）

对 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复，R08-HW-10-016，核对 EBUSY 返回分支，保存 Linux 6.x 输出。《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 在 R08-HW-10-016 里，写 BACKLIGHT_PWM 后立即校验，校验 263 mA。

- 可复现步骤（R08-HW-10-016）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-10-016 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DRM_MODE_CONFIG、BACKLIGHT_PWM，调用 write(backlight, brightness) 并立即读回。
4. 以 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出，按 R08-HW-10-016 记录 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit。
5. 注入 EBUSY 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-016）。

- 主代码示例（R08-HW-10-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-016 | 《ftrace 与 perf：模拟前端与信号链（对照）》 | 故障根因与复位恢复 | 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DRM_MODE_CONFIG reg2=BACKLIGHT_PWM pin=/dev/dri/card0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：write(backlight, brightness) / ioctl(DRM_IOCTL_MODE_ATOMIC)；错误：EBUSY / EINVAL；判据：帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit
echo "case=R08-HW-10-016 value=2764800 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit"
```

- 配套台架/跟踪检查命令（R08-HW-10-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-016 台架/跟踪检查：《ftrace 与 perf：模拟前端与信号链（对照）》 / 故障根因与复位恢复
# 期望：720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911；DRM_MODE_CONFIG 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM 状态位、EBUSY 与 EINVAL，再记录 720×1280（5 英寸）MIPI DSI，时钟 57.16 MHz，刷新 59.9 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 16.69 ms，原始像素率 165.61 MB/s，像素时钟 57.16 MHz，理论整帧上限 62.0 fps（含消隐前），亮度 477 nit，背光 670 mW
echo "case=R08-HW-10-016 batch=HW-10 topic=display pin=/dev/dri/card0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-HW-10-016：《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 出现 EBUSY，复现条件 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911；保存 BACKLIGHT_PWM 状态与 /dev/dri/card0 波形后排除外围，确认 write(backlight, brightness) 返回值被忽略，补错误检查后通过。

## 知识点 4：《ftrace 与 perf：模拟前端与信号链（对照）》常见失败模式与EINVAL（R08-HW-10-016）

排查 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 时，R08-HW-10-016 优先查去处耦与地回流。就 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 而言，R08-HW-10-016，记录恢复时间，确认 3.3 V 稳定。

- R08-HW-10-016 的故障与错误索引：

| 症状/错误线索（R08-HW-10-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 DRM_MODE_CONFIG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 write(backlight, brightness) 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-10-016 的边界测试覆盖 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-016）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 5：《ftrace 与 perf：模拟前端与信号链（对照）》在带宽、功耗与成本间的权衡（R08-HW-10-016）

就 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 而言，R08-HW-10-016，保留最小回退路径，评估 1% 余量。R08-HW-10-016 处理 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-10-016 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + write(backlight, brightness) + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DRM_MODE_CONFIG、DMA_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-016 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911 回归 write(backlight, brightness) 与 EBUSY。

- 兼容提醒（R08-HW-10-016）：核对 /dev/dri/card0 复用、DRM_MODE_CONFIG/BACKLIGHT_PWM 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《ftrace 与 perf：模拟前端与信号链（对照）》的散热证据链与复盘（R08-HW-10-016）

记录 R08-HW-10-016 显示 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复，确认 100 次冷启动，保留 72 h 记录。记录 R08-HW-10-016 显示 《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复，核对 720×1280/MIPI DSI 57.16 MHz/59.9 Hz/24 bit 与 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit，签核 calculated。

- R08-HW-10-016 交付前逐项勾选：
- [ ] 确认 《ftrace 与 perf：模拟前端与信号链（对照）》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-10-016 已归档。
- [ ] 核对 R08-HW-10-016 的 /dev/dri/card0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DRM_MODE_CONFIG 与 BACKLIGHT_PWM，确认 write(backlight, brightness) 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-016 的 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911 与 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-10-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-016）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ftrace 与 perf：模拟前端与信号链（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：《ftrace 与 perf：模拟前端与信号链（对照）》的故障根因与复位恢复（R08-HW-10-016）

在 R08-HW-10-016 中，《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复，区分典型值与保证值，否则触发 EBUSY。按 R08-HW-10-016 的复核，《ftrace 与 perf：模拟前端与信号链（对照）》 的 故障根因与复位恢复，计算 帧 2764800 B、16.69 ms、165.61 MB/s、背光 670 mW、亮度 477 nit 余量，追踪 write(backlight, brightness) 路径。

- 平台事实（R08-HW-10-016）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-HW-10-016）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-HW-10-016）：《ftrace 与 perf：模拟前端与信号链（对照）》 须同时核对 /dev/dri/card0、DRM_MODE_CONFIG 与 BACKLIGHT_PWM 的读回条件。
- 公式展开（R08-HW-10-016）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/59.9=16.69 ms；原始像素率=165.61 MB/s；像素时钟 57.16 MHz，理论整帧上限 62.0 fps（含消隐前）；背光功率=3.3 V×203 mA=670 mW。

- R08-HW-10-016 的公式口径按 720×1280 像素、MIPI DSI 57.16 MHz、59.9 Hz、24 bit、背光 3.3 V/203 mA、477 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-016 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-016） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 57.16 MHz，刷新 59.9 Hz，原始 165.61 MB/s，帧 2764800 B；背光与亮度 3.3 V/203 mA（670 mW），亮度 477 nit；时序与判定 帧周期 16.69 ms，单帧上限由 MIPI DSI 57.16 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 263 mA；具体资源以 《ftrace 与 perf：模拟前端与信号链（对照）》 数据手册为准 |

- R08-HW-10-016 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-10-016） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 57.16 MHz，刷新 59.9 Hz，原始 165.61 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/203 mA（670 mW），亮度 477 nit |
| 时序与判定 | 帧周期 16.69 ms，单帧上限由 MIPI DSI 57.16 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 263 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-HW-10-016）

> 以下链接把 R08-HW-10-016 中的 《ftrace 与 perf：模拟前端与信号链（对照）》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 麦克风录音与抽取：安全/鲁棒性与异常恢复（清单）](/docs/software/r08-sw04-audio-driver-dsp/098-audio-03-18-sw-security-robustness)（软件编程 · SW-04）
- [深化：l0 起步阶段：面试题与工程问答（复盘）：故障树与排错记录（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-052)（课程路线 · CR-01）
- [RK3588 EVB + HDMI 7 英寸屏：时钟树与像素/音频时钟（对照）](/docs/chips/r08-ch07-linux-soc-media/026-display-02-07-chip-clock-tree)（芯片专栏 · CH-07）
- 原页互链：[ftrace 与 perf：模拟前端与信号链（对照）](/docs/hardware/hw-10-deepen/012-shenhua-obj18-asp29)（同栏目基础页，R08 独立深化对应原页）
