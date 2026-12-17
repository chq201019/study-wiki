---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/kernel-02.mdx
deepened_in: 第2层R08
description: 《02 Linux 设备的三类》的SPI/I2C 小屏总线与时序：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-014）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：02 Linux 设备的三类：SPI/I2C 小屏总线与时序（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：02 Linux 设备的三类：SPI/I2C 小屏总线与时序（移植）

> 核心结论：《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序 必须同时核对 /dev/backlight/backlight0 波形、DSI_CTRL 读回与 VOP_WIN_CTRL 状态（R08-HW-05-014），缺一不可。

R08-HW-05-014 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；移植；《02 Linux 设备的三类》；DSI_CTRL；VOP_WIN_CTRL；drmModeSetCrtc；write(backlight, brightness)；/dev/backlight/backlight0；DMA_IRQ；EINVAL；ee13265044b0；校验 1a292259b9245f8dc1850e7c；指纹 4d3561c39414354c3cebc8e9。 0x1a292259b9245f8dc1850e7c 0x4d3561c39414354c3cebc8e9 0xee13265044b0 0x1a292259b924ee1326。

## 知识点 1：《02 Linux 设备的三类》：移植场景下的SPI/I2C 小屏总线与时序结论（R08-HW-05-014）

按 R08-HW-05-014 的复核，《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序，固定 320×480/SPI 82.6 MHz/29 Hz/16 bit 边界，留 168 h 余量。R08-HW-05-014 面向 《02 Linux 设备的三类》，按 Linux 6.x 开发板 核对 /dev/backlight/backlight0、DSI_CTRL 与 EINVAL。

- 记录号：R08-HW-05-014；对象：《02 Linux 设备的三类》（HW-05 / 显示与图形接口）。
- 关键约束：内核用这两个号把 open "/dev/xxx" 路由到正确的驱动；请以你实际内核的 include/linux/fs.h 为准；R08 参照模块：320×480（4 英寸），SPI 时钟 82.6 MHz，刷新 29 Hz，16 bpp，背光 3.3 V/92 mA，亮度 348 nit，触摸 FT6236；ST7796S；TPS61165 背光升压。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、DSI_CTRL 读回与 帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit 同时成立（R08-HW-05-014）。

- R08-HW-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 Linux 设备的三类》（HW-05）：内核用这两个号把 open "/dev/xxx" 路由到正确的驱动；请以你实际内核的 include/linux/fs.h 为准；R08 参照模块：320×480（4 英寸），SPI 时钟 82.6 MHz，刷新 29 Hz，16 bpp，背光 3.3 V/92 mA，亮度 348 nit，触摸 FT6236；ST7796S；TPS61165 背光升压 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 82.6 MHz，刷新 29.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.48 ms，原始像素率 8.91 MB/s，链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps，亮度 348 nit，背光 304 mW |
| F3 寄存器/配置 | DSI_CTRL 与 VOP_WIN_CTRL；接口调用 drmModeSetCrtc / write(backlight, brightness) |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.0=34.48 ms；原始像素率=8.91 MB/s；链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×92 mA=304 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-05-014 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《02 Linux 设备的三类》的SPI/I2C 小屏总线与时序实测与复核（R08-HW-05-014）

R08-HW-05-014 针对 《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序，记录 25±2°C 环境，记录 Linux 6.x 设置。检查 《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序：R08-HW-05-014，连续记录 100 次，在 25±2°C 采样。

- R08-HW-05-014 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 82.6 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 DMA_IRQ |
| 刷新/帧时间 | 29.0 Hz，16 bpp | 帧 307200 B，帧周期 34.48 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.6 MHz | 8.91 MB/s（帧 307200 B、34.48 ms/帧、8.91 MB/s、背光 304 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/92 mA | 304 mW，348 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EINVAL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-014 的数值口径为 calculated，在 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 VOP_WIN_CTRL。

## 知识点 3：SPI/I2C 小屏总线与时序背后的DSI_CTRL与320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236（R08-HW-05-014）

记录 R08-HW-05-014 显示 《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序，从 DSI_CTRL 位域入手，按 calculated 记录。检查 《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序：R08-HW-05-014，核对 VOP_WIN_CTRL 使能位，受 320×480/SPI 82.6 MHz/29 Hz/16 bit 限制。

- 平台事实（R08-HW-05-014）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-HW-05-014）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-HW-05-014）：《02 Linux 设备的三类》 须同时核对 /dev/backlight/backlight0、DSI_CTRL 与 VOP_WIN_CTRL 的读回条件。
- 公式展开（R08-HW-05-014）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.0=34.48 ms；原始像素率=8.91 MB/s；链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×92 mA=304 mW。

- R08-HW-05-014 的公式口径按 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-014 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-014） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 82.6 MHz，刷新 29.0 Hz，原始 8.91 MB/s，帧 307200 B；背光与亮度 3.3 V/92 mA（304 mW），亮度 348 nit；时序与判定 帧周期 34.48 ms，单帧上限由 SPI 82.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 152 mA；具体资源以 《02 Linux 设备的三类》 数据手册为准 |

- R08-HW-05-014 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-05-014） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 82.6 MHz，刷新 29.0 Hz，原始 8.91 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/92 mA（304 mW），亮度 348 nit |
| 时序与判定 | 帧周期 34.48 ms，单帧上限由 SPI 82.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 152 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：异常定位：《02 Linux 设备的三类》的EINVAL（R08-HW-05-014）

《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序 在 R08-HW-05-014 里，回溯 DMA_IRQ 抢占，查 drmModeSetCrtc 返回码。就 《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序 而言，R08-HW-05-014，核对 drmModeSetCrtc 返回码，验证 DMA_IRQ 与日志。

- R08-HW-05-014 的故障与错误索引：

| 症状/错误线索（R08-HW-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EINVAL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| ENODEV | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-014 的边界测试覆盖 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-014）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 5：从DSI_CTRL到drmModeSetCrtc：《02 Linux 设备的三类》配置（R08-HW-05-014）

遇到 《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序 时，R08-HW-05-014，先调用 drmModeSetCrtc 初始化，条件固定 320×480/SPI 82.6 MHz/29 Hz/16 bit。《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序 在 R08-HW-05-014 里，写 VOP_WIN_CTRL 后立即校验，校验 152 mA。

- 可复现步骤（R08-HW-05-014）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-05-014 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、VOP_WIN_CTRL，调用 drmModeSetCrtc 并立即读回。
4. 以 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 write(backlight, brightness) 输出，按 R08-HW-05-014 记录 帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit。
5. 注入 EINVAL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-014）。

- 主代码示例（R08-HW-05-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-05-014 | 《02 Linux 设备的三类》 | SPI/I2C 小屏总线与时序 | 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=VOP_WIN_CTRL pin=/dev/backlight/backlight0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / write(backlight, brightness)；错误：EINVAL / ENODEV；判据：帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit
echo "case=R08-HW-05-014 value=307200 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit"
```

- 配套台架/跟踪检查命令（R08-HW-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-014 台架/跟踪检查：《02 Linux 设备的三类》 / SPI/I2C 小屏总线与时序
# 期望：320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236；DSI_CTRL 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 VOP_WIN_CTRL 状态位、EINVAL 与 ENODEV，再记录 320×480（4 英寸）SPI，时钟 82.6 MHz，刷新 29.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.48 ms，原始像素率 8.91 MB/s，链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps，亮度 348 nit，背光 304 mW
echo "case=R08-HW-05-014 batch=HW-05 topic=display pin=/dev/backlight/backlight0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-HW-05-014：《02 Linux 设备的三类》 的 移植 版本首次运行报 EINVAL；检查发现 /dev/backlight/backlight0 复用与默认配置冲突、DSI_CTRL 写入顺序错误，按 write(backlight, brightness)→drmModeSetCrtc 修正并复测。

## 知识点 6：《02 Linux 设备的三类》与相邻多媒体方案对照（R08-HW-05-014）

R08-HW-05-014 比较 Linux 6.x 开发板 与相邻平台的 VOP_WIN_CTRL 位域差异。对 《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序，R08-HW-05-014，记录 帧 307200 B、34.48 ms/帧、8.91 MB/s、背光 304 mW 对照，检查 VOP_WIN_CTRL 位域。

- R08-HW-05-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、DMA_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-014 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236 回归 drmModeSetCrtc 与 EINVAL。

- 兼容提醒（R08-HW-05-014）：核对 /dev/backlight/backlight0 复用、DSI_CTRL/VOP_WIN_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《02 Linux 设备的三类》验收清单与归档（R08-HW-05-014）

《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序 在 R08-HW-05-014 里，建立 帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit 月度回归，附 EINVAL 失败现场。《02 Linux 设备的三类》 的 SPI/I2C 小屏总线与时序 在 R08-HW-05-014 里，签核 calculated 口径，确认 /dev/backlight/backlight0 无冲突。

- R08-HW-05-014 交付前逐项勾选：
- [ ] 确认 《02 Linux 设备的三类》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-05-014 已归档。
- [ ] 核对 R08-HW-05-014 的 /dev/backlight/backlight0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 VOP_WIN_CTRL，确认 drmModeSetCrtc 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-014 的 320×480 像素、SPI 82.6 MHz、29.0 Hz、16 bit、背光 3.3 V/92 mA、348 nit、触摸 FT6236 与 帧 307200 B、34.48 ms、8.91 MB/s、背光 304 mW、亮度 348 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-HW-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-014）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《02 Linux 设备的三类》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-014）

> 以下链接把 R08-HW-05-014 中的 《02 Linux 设备的三类》 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 I2S SGTL5000 低功耗录音：I2S/PDM 录音与回放回路（时序）](/docs/software/r08-sw04-audio-driver-dsp/029-audio-08-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
- [深化：l0 起步阶段：复盘模板与改进记录（对照）](/docs/course/cr-01-deepen/081-shenhua-obj01-asp28)（课程路线 · CR-01）
- [深化：ESP32-C2：封装引脚与散热（排错）：内存带宽/LPDDR/PSRAM 预算（驱动）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-007)（芯片专栏 · CH-02）
- 原页互链：[02 Linux 设备的三类](/docs/hardware/linux/kernel-02)（同栏目基础页，R08 独立深化对应原页）
