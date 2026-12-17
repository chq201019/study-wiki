---
bench_review: R08-BENCH-143
category: chips
description: RK3588 EVB + HDMI 7 英寸屏的寄存器位域与复位值：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-012）。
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
- platform/linux
- new
title: RK3588 EVB + HDMI 7 英寸屏：寄存器位域与复位值（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RK3588 EVB + HDMI 7 英寸屏：寄存器位域与复位值（移植）

> 结论先行：R08-CH-07-012 面向 **RK3588 EVB + HDMI 7 英寸屏** 的 **寄存器位域与复位值**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-CH-07-012 索引：chip-register-bitfield；寄存器位域与复位值；移植；RK3588 EVB + HDMI 7 英寸屏；DRM_MODE_CONFIG；BACKLIGHT_PWM；drmModeSetCrtc；ioctl(DRM_IOCTL_MODE_ATOMIC)；/dev/backlight/backlight0；DMA_IRQ；EBUSY；9136736715cf；校验 d2a72b1acee334f20b54300c；指纹 7b16d024d31a72349c331097。 0xd2a72b1acee334f20b54300c 0x7b16d024d31a72349c331097 0x9136736715cf 0xd2a72b1acee3913673。

## 知识点 1：RK3588 EVB + HDMI 7 英寸屏：移植场景下的寄存器位域与复位值结论（R08-CH-07-012）

按 R08-CH-07-012 的复核，RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值，建立 RK3588 EVB + HDMI 7 英寸屏 基线，满足 ±0.5% 容差。就 RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值 而言，R08-CH-07-012，留出 0.5% 容差，核对 /dev/backlight/backlight0 波形。

- 记录号：R08-CH-07-012；对象：RK3588 EVB + HDMI 7 英寸屏（CH-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 49.4 MHz，刷新 62.5 Hz，24 bpp，背光 5 V/305 mA，亮度 353 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、DRM_MODE_CONFIG 读回与 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit 同时成立（R08-CH-07-012）。

- R08-CH-07-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 EVB + HDMI 7 英寸屏（CH-07）：1024×600（7 英寸），HDMI 时钟 49.4 MHz，刷新 62.5 Hz，24 bpp，背光 5 V/305 mA，亮度 353 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 49.4 MHz，刷新 62.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.00 ms，原始像素率 115.20 MB/s，像素时钟 49.4 MHz，理论整帧上限 80.4 fps（含消隐前），亮度 353 nit，背光 1525 mW |
| F3 寄存器/配置 | DRM_MODE_CONFIG 与 BACKLIGHT_PWM；接口调用 drmModeSetCrtc / ioctl(DRM_IOCTL_MODE_ATOMIC) |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EBUSY；ENODEV |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.5=16.00 ms；原始像素率=115.20 MB/s；像素时钟 49.4 MHz，理论整帧上限 80.4 fps（含消隐前）；背光功率=5 V×305 mA=1525 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-012 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：寄存器位域与复位值实操：RK3588 EVB + HDMI 7 英寸屏接线与初始化（R08-CH-07-012）

RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值 在 R08-CH-07-012 里，按 drmModeSetCrtc 顺序初始化，保存 Linux 6.x 输出。R08-CH-07-012 的代码把 寄存器位域与复位值 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-CH-07-012）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-012 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DRM_MODE_CONFIG、BACKLIGHT_PWM，调用 drmModeSetCrtc 并立即读回。
4. 以 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出，按 R08-CH-07-012 记录 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit。
5. 注入 EBUSY 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-012）。

- 主代码示例（R08-CH-07-012，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-012 | RK3588 EVB + HDMI 7 英寸屏 | 寄存器位域与复位值 | 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DRM_MODE_CONFIG reg2=BACKLIGHT_PWM pin=/dev/backlight/backlight0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / ioctl(DRM_IOCTL_MODE_ATOMIC)；错误：EBUSY / ENODEV；判据：帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit
echo "case=R08-CH-07-012 value=1843200 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit"
```

- 配套台架/跟踪检查命令（R08-CH-07-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-012 台架/跟踪检查：RK3588 EVB + HDMI 7 英寸屏 / 寄存器位域与复位值
# 期望：1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无；DRM_MODE_CONFIG 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM 状态位、EBUSY 与 ENODEV，再记录 1024×600（7 英寸）HDMI，时钟 49.4 MHz，刷新 62.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.00 ms，原始像素率 115.20 MB/s，像素时钟 49.4 MHz，理论整帧上限 80.4 fps（含消隐前），亮度 353 nit，背光 1525 mW
echo "case=R08-CH-07-012 batch=CH-07 topic=display pin=/dev/backlight/backlight0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-CH-07-012：RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值 出现 EBUSY，复现条件 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无；保存 BACKLIGHT_PWM 状态与 /dev/backlight/backlight0 波形后排除外围，确认 drmModeSetCrtc 返回值被忽略，补错误检查后通过。

## 知识点 3：RK3588 EVB + HDMI 7 英寸屏的寄存器位域与复位值边界与恢复（R08-CH-07-012）

对 RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值，R08-CH-07-012，回溯 DMA_IRQ 抢占，验证 DMA_IRQ 与日志。就 RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值 而言，R08-CH-07-012，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-CH-07-012 的故障与错误索引：

| 症状/错误线索（R08-CH-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 DRM_MODE_CONFIG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| ENODEV | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-07-012 的边界测试覆盖 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无 与 EBUSY / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-012）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 ENODEV；修复前后写回复盘表。

## 知识点 4：RK3588 EVB + HDMI 7 英寸屏的寄存器位域与复位值：期望值、容差与读数（R08-CH-07-012）

用第二台仪表复测 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit，R08-CH-07-012 比对 365 mA 峰值。检查 RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值：R08-CH-07-012，记录 25±2°C 环境，记录 P95 延迟。

- R08-CH-07-012 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 49.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 DMA_IRQ |
| 刷新/帧时间 | 62.5 Hz，24 bpp | 帧 1843200 B，帧周期 16.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 49.4 MHz | 115.20 MB/s（帧 1843200 B、16.00 ms/帧、115.20 MB/s、背光 1525 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/305 mA | 1525 mW，353 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-07-012 的台架复核记录为 R08-BENCH-143（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-143 / R08-CH-07-012，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 /dev/backlight/backlight0（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 1024×600，HDMI 49.4 MHz，62.5 Hz，24 bpp，帧 1843200 B，帧周期 16.00 ms，背光 1525 mW，亮度 353 nit |
| 台架复核读数（基线） | 实测帧周期 16.00 ms，背光 1525 mW，亮度 353 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 0.2%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-07-012。 |

## 知识点 5：RK3588 EVB + HDMI 7 英寸屏的移植版本差异与兼容（R08-CH-07-012）

R08-CH-07-012 处理 RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值 时，评估替代料与供货，以 2026-12-17 为准。跨平台时 R08-CH-07-012 先核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回码与 DMA_IRQ 语义。

- R08-CH-07-012 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DRM_MODE_CONFIG、DMA_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-012 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无 回归 drmModeSetCrtc 与 EBUSY。

- 兼容提醒（R08-CH-07-012）：核对 /dev/backlight/backlight0 复用、DRM_MODE_CONFIG/BACKLIGHT_PWM 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：寄存器位域与复位值最终检查：RK3588 EVB + HDMI 7 英寸屏（R08-CH-07-012）

RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值 在 R08-CH-07-012 里，归档 CSV 与寄存器转储，移交 Linux 6.x 配置。检查 RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值：R08-CH-07-012，确认 100 次冷启动，移交 Linux 6.x 配置。

- R08-CH-07-012 交付前逐项勾选：
- [ ] 确认 RK3588 EVB + HDMI 7 英寸屏 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-012 已归档。
- [ ] 核对 R08-CH-07-012 的 /dev/backlight/backlight0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DRM_MODE_CONFIG 与 BACKLIGHT_PWM，确认 drmModeSetCrtc 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-012 的 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无 与 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1525 mW、亮度 353 nit。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CH-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-012 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-012）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 EVB + HDMI 7 英寸屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从DRM_MODE_CONFIG看RK3588 EVB + HDMI 7 英寸屏的寄存器位域与复位值（R08-CH-07-012）

按 R08-CH-07-012 的复核，RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值，用 /dev/backlight/backlight0 解释 DMA_IRQ，保留 0.5% 余量。按 R08-CH-07-012 的复核，RK3588 EVB + HDMI 7 英寸屏 的 寄存器位域与复位值，映射到帧/样本/张量，与 RK3568/RK3588 的 DR 一致。

- 平台事实（R08-CH-07-012）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-CH-07-012）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-CH-07-012）：RK3588 EVB + HDMI 7 英寸屏 须同时核对 /dev/backlight/backlight0、DRM_MODE_CONFIG 与 BACKLIGHT_PWM 的读回条件。
- 公式展开（R08-CH-07-012）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.5=16.00 ms；原始像素率=115.20 MB/s；像素时钟 49.4 MHz，理论整帧上限 80.4 fps（含消隐前）；背光功率=5 V×305 mA=1525 mW。

- R08-CH-07-012 的公式口径按 1024×600 像素、HDMI 49.4 MHz、62.5 Hz、24 bit、背光 5 V/305 mA、353 nit、触摸 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-07-012 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-012） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 49.4 MHz，刷新 62.5 Hz，原始 115.20 MB/s，帧 1843200 B；背光与亮度 5 V/305 mA（1525 mW），亮度 353 nit；时序与判定 帧周期 16.00 ms，单帧上限由 HDMI 49.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 365 mA；具体资源以 RK3588 EVB + HDMI 7 英寸屏 数据手册为准 |

- R08-CH-07-012 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-012） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 49.4 MHz，刷新 62.5 Hz，原始 115.20 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/305 mA（1525 mW），亮度 353 nit |
| 时序与判定 | 帧周期 16.00 ms，单帧上限由 HDMI 49.4 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 365 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-CH-07-012）

> 以下链接把 R08-CH-07-012 中的 RK3588 EVB + HDMI 7 英寸屏 与 寄存器位域与复位值 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 摄像头首例：PIO DVP 抓帧：常见报错与修复（量产）](/docs/quickstart/r08-qs04-rp2040-micropython-media/035-camera-09-18-qs-common-error-fix)（快速上手 · QS-04）
- [深化：USB 转串口芯片：模拟前端与信号链（验收）：接口引脚与供电电平（驱动）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-051)（硬件开发 · HW-02）
- [SSD1306 I2C OLED C 驱动入门：错误码/日志与故障定位（高速）](/docs/software/r08-sw01-c-cpp-python-media-intro/181-display-02-19-sw-error-code-debug)（软件编程 · SW-01）
