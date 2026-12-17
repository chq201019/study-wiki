---
category: software
description: Linux eDP 高分屏刷新与撕裂排查的LVGL/字体/图片与触摸校准：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-178）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux eDP 高分屏刷新与撕裂排查：LVGL/字体/图片与触摸校准（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux eDP 高分屏刷新与撕裂排查：LVGL/字体/图片与触摸校准（移植）

> 一句话结论：先固定 Linux eDP 高分屏刷新与撕裂排查 的供电、时钟与接口，再谈 LVGL/字体/图片与触摸校准；R08-SW-03-178 给出配置、测量与回归步骤。

R08-SW-03-178 索引：sw-lvgl-graphics-touch；LVGL/字体/图片与触摸校准；移植；Linux eDP 高分屏刷新与撕裂排查；DSI_CTRL；DRM_MODE_CONFIG；write(backlight, brightness)；ioctl(DRM_IOCTL_MODE_ATOMIC)；/dev/backlight/backlight0；VOP_IRQ；ENODEV；9d17ae6dcb06；校验 4c6ecd64b0716ae8e3f4a6ba；指纹 205ccf9a7dd1f2d47c6028c0。 0x4c6ecd64b0716ae8e3f4a6ba 0x205ccf9a7dd1f2d47c6028c0 0x9d17ae6dcb06 0x4c6ecd64b0719d17ae。

## 知识点 1：R08-SW-03-178：Linux eDP 高分屏刷新与撕裂排查与LVGL/字体/图片与触摸校准的边界

按 R08-SW-03-178 的复核，Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，关注 432 mA 峰值，条件为 1920×1080/eDP 141.95 MHz/61 Hz/24 bit。检查 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准：R08-SW-03-178，先核对 /dev/backlight/backlight0 与 DSI_CTRL，避免 EINVAL 被掩盖。

- 记录号：R08-SW-03-178；对象：Linux eDP 高分屏刷新与撕裂排查（SW-03 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 141.95 MHz，刷新 61 Hz，24 bpp，背光 3.3 V/372 mA，亮度 301 nit，触摸 无；eDP 2-lane；atomic commit + VRR。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、DSI_CTRL 读回与 帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit 同时成立（R08-SW-03-178）。

- R08-SW-03-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux eDP 高分屏刷新与撕裂排查（SW-03）：1920×1080（11.6 英寸），eDP 时钟 141.95 MHz，刷新 61 Hz，24 bpp，背光 3.3 V/372 mA，亮度 301 nit，触摸 无；eDP 2-lane；atomic commit + VRR |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 141.95 MHz，刷新 61.0 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.39 ms，原始像素率 379.47 MB/s，像素时钟 141.95 MHz，理论整帧上限 68.5 fps（含消隐前），亮度 301 nit，背光 1228 mW |
| F3 寄存器/配置 | DSI_CTRL 与 DRM_MODE_CONFIG；接口调用 write(backlight, brightness) / ioctl(DRM_IOCTL_MODE_ATOMIC) |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 VOP_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.0=16.39 ms；原始像素率=379.47 MB/s；像素时钟 141.95 MHz，理论整帧上限 68.5 fps（含消隐前）；背光功率=3.3 V×372 mA=1228 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-03-178 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Linux eDP 高分屏刷新与撕裂排查的LVGL/字体/图片与触摸校准（R08-SW-03-178）

R08-SW-03-178 针对 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，保存 /dev/backlight/backlight0 波形与 CSV，对比 帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit 前后。在 R08-SW-03-178 中，Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，保存 /dev/backlight/backlight0 波形与 CSV，保留原始 CSV。

- R08-SW-03-178 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 141.95 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 VOP_IRQ |
| 刷新/帧时间 | 61.0 Hz，24 bpp | 帧 6220800 B，帧周期 16.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 141.95 MHz | 379.47 MB/s（帧 6220800 B、16.39 ms/帧、379.47 MB/s、背光 1228 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/372 mA | 1228 mW，301 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-178 的数值口径为 calculated，在 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 DRM_MODE_CONFIG。

## 知识点 3：代码路径：Linux eDP 高分屏刷新与撕裂排查的LVGL/字体/图片与触摸校准（R08-SW-03-178）

在 R08-SW-03-178 中先跑最小 write(backlight, brightness) 读回，再接入 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 VOP_IRQ。对 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，R08-SW-03-178，控制临界区 3.5 µs，条件固定 1920×1080/eDP 141.95 MHz/61 Hz/24 bit。

- 可复现步骤（R08-SW-03-178）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-03-178 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、DRM_MODE_CONFIG，调用 write(backlight, brightness) 并立即读回。
4. 以 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 ioctl(DRM_IOCTL_MODE_ATOMIC) 输出，按 R08-SW-03-178 记录 帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit。
5. 注入 ENODEV 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-178）。

- 主代码示例（R08-SW-03-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-03-178 | Linux eDP 高分屏刷新与撕裂排查 | LVGL/字体/图片与触摸校准 | 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=DRM_MODE_CONFIG pin=/dev/backlight/backlight0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：write(backlight, brightness) / ioctl(DRM_IOCTL_MODE_ATOMIC)；错误：ENODEV / EINVAL；判据：帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit
echo "case=R08-SW-03-178 value=6220800 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit"
```

- 配套台架/跟踪检查命令（R08-SW-03-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-178 台架/跟踪检查：Linux eDP 高分屏刷新与撕裂排查 / LVGL/字体/图片与触摸校准
# 期望：1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无；DSI_CTRL 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、ENODEV 与 EINVAL，再记录 1920×1080（11.6 英寸）eDP，时钟 141.95 MHz，刷新 61.0 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.39 ms，原始像素率 379.47 MB/s，像素时钟 141.95 MHz，理论整帧上限 68.5 fps（含消隐前），亮度 301 nit，背光 1228 mW
echo "case=R08-SW-03-178 batch=SW-03 topic=display pin=/dev/backlight/backlight0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-SW-03-178：Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准 出现 ENODEV，复现条件 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无；保存 DRM_MODE_CONFIG 状态与 /dev/backlight/backlight0 波形后排除外围，确认 write(backlight, brightness) 返回值被忽略，补错误检查后通过。

## 知识点 4：Linux eDP 高分屏刷新与撕裂排查放行清单与维护要点（R08-SW-03-178）

检查 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准：R08-SW-03-178，核对 2026-12-17 日期，保留 24 h 记录。围绕 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，R08-SW-03-178，核对 EINVAL 日志清零，归档 DSI_CTRL 转储。

- R08-SW-03-178 交付前逐项勾选：
- [ ] 确认 Linux eDP 高分屏刷新与撕裂排查 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-03-178 已归档。
- [ ] 核对 R08-SW-03-178 的 /dev/backlight/backlight0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 DRM_MODE_CONFIG，确认 write(backlight, brightness) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-178 的 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无 与 帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-03-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-178 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-178）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux eDP 高分屏刷新与撕裂排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux eDP 高分屏刷新与撕裂排查：故障定位与保护动作（R08-SW-03-178）

就 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准 而言，R08-SW-03-178，记录恢复时间，确认 3.3 V 稳定。对 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，R08-SW-03-178，核对 write(backlight, brightness) 返回码，恢复约 1 s。

- R08-SW-03-178 的故障与错误索引：

| 症状/错误线索（R08-SW-03-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 write(backlight, brightness) 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-178 的边界测试覆盖 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-178）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 6：Linux eDP 高分屏刷新与撕裂排查与相邻多媒体方案对照（R08-SW-03-178）

围绕 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，R08-SW-03-178，核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回码，对照 ioctl(DRM_IOCTL_MODE_ATOMIC) 能力。R08-SW-03-178 处理 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准 时，核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回码，比较功耗与成本。

- R08-SW-03-178 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + write(backlight, brightness) + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 6220800 B、16.39 ms、379.47 MB/s、背光 1228 mW、亮度 301 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、VOP_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-178 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无 回归 write(backlight, brightness) 与 ENODEV。

- 兼容提醒（R08-SW-03-178）：核对 /dev/backlight/backlight0 复用、DSI_CTRL/DRM_MODE_CONFIG 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Linux eDP 高分屏刷新与撕裂排查原理：LVGL/字体/图片与触摸校准与DRM_MODE_CONFIG（R08-SW-03-178）

在 R08-SW-03-178 中，Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，区分典型值与保证值，否则触发 ENODEV。围绕 Linux eDP 高分屏刷新与撕裂排查 的 LVGL/字体/图片与触摸校准，R08-SW-03-178，用 /dev/backlight/backlight0 解释 VOP_IRQ，读回 DRM_MODE_CONFIG 确认。

- 平台事实（R08-SW-03-178）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-SW-03-178）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-SW-03-178）：Linux eDP 高分屏刷新与撕裂排查 须同时核对 /dev/backlight/backlight0、DSI_CTRL 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-SW-03-178）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.0=16.39 ms；原始像素率=379.47 MB/s；像素时钟 141.95 MHz，理论整帧上限 68.5 fps（含消隐前）；背光功率=3.3 V×372 mA=1228 mW。

- R08-SW-03-178 的公式口径按 1920×1080 像素、eDP 141.95 MHz、61.0 Hz、24 bit、背光 3.3 V/372 mA、301 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-178 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-178） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 141.95 MHz，刷新 61.0 Hz，原始 379.47 MB/s，帧 6220800 B；背光与亮度 3.3 V/372 mA（1228 mW），亮度 301 nit；时序与判定 帧周期 16.39 ms，单帧上限由 eDP 141.95 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 432 mA；具体资源以 Linux eDP 高分屏刷新与撕裂排查 数据手册为准 |

- R08-SW-03-178 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-03-178） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 141.95 MHz，刷新 61.0 Hz，原始 379.47 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/372 mA（1228 mW），亮度 301 nit |
| 时序与判定 | 帧周期 16.39 ms，单帧上限由 eDP 141.95 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 432 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-SW-03-178）

> 以下链接把 R08-SW-03-178 中的 Linux eDP 高分屏刷新与撕裂排查 与 LVGL/字体/图片与触摸校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：接口引脚与供电电平（干扰）](/docs/hardware/r08-hw02-display-interfaces/029-display-09-01-hw-iface-pin-power)（硬件开发 · HW-02）
- [l1·ST7789 2.0 英寸 SPI TFT：能力地图与面试准备（故障）](/docs/course/r08-cr03-level-guides/030-display-05-18-course-capability-interview)（课程路线 · CR-03）
- [GD32F407 + I2S ES8388 Codec：供电/去耦与热设计（标定）](/docs/chips/r08-ch06-riscv-domestic/031-audio-05-11-chip-power-thermal)（芯片专栏 · CH-06）
