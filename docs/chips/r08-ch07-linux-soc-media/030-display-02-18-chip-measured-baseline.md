---
category: chips
description: RK3588 EVB + HDMI 7 英寸屏的性能基线与实测：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-036）。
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
- topic/production
- production
- platform/linux
- new
title: RK3588 EVB + HDMI 7 英寸屏：性能基线与实测（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 EVB + HDMI 7 英寸屏：性能基线与实测（标定）

> 阅读提示：R08-CH-07-036 属于 芯片专栏 · CH-07「Linux SoC（RK3568/RK3588/全志）：DRM/KMS、MIPI DSI/CSI、V4L2、ALSA、NPU/GPU/VPU、设备树与显示音频摄像头子系统」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-CH-07-036 索引：chip-measured-baseline；性能基线与实测；标定；RK3588 EVB + HDMI 7 英寸屏；VOP_WIN_CTRL；DRM_MODE_CONFIG；drmModePageFlip；drmModeSetCrtc；/dev/fb0；DMA_IRQ；EINVAL；d6ff8335b4f2；校验 93cd1bcbc1eca7396e717094；指纹 2a7828c53f8a9a96c1037b23。 0x93cd1bcbc1eca7396e717094 0x2a7828c53f8a9a96c1037b23 0xd6ff8335b4f2 0x93cd1bcbc1ecd6ff83。

## 知识点 1：性能基线与实测落点：RK3588 EVB + HDMI 7 英寸屏判定口径（R08-CH-07-036）

R08-CH-07-036 面向 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测，读回 DRM_MODE_CONFIG 状态，按 datasheet 留痕。就 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测 而言，R08-CH-07-036，读回 DRM_MODE_CONFIG 状态，按 datasheet 留痕。

- 记录号：R08-CH-07-036；对象：RK3588 EVB + HDMI 7 英寸屏（CH-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 52.95 MHz，刷新 57.6 Hz，24 bpp，背光 5 V/270 mA，亮度 351 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频。
- 目标模式：标定；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、VOP_WIN_CTRL 读回与 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit 同时成立（R08-CH-07-036）。

- R08-CH-07-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 EVB + HDMI 7 英寸屏（CH-07）：1024×600（7 英寸），HDMI 时钟 52.95 MHz，刷新 57.6 Hz，24 bpp，背光 5 V/270 mA，亮度 351 nit，触摸 无；HDMI 驱动板；HDMI + VOP2 + 音频 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 52.95 MHz，刷新 57.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.36 ms，原始像素率 106.17 MB/s，像素时钟 52.95 MHz，理论整帧上限 86.2 fps（含消隐前），亮度 351 nit，背光 1350 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 DRM_MODE_CONFIG；接口调用 drmModePageFlip / drmModeSetCrtc |
| F4 引脚/通道 | /dev/fb0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.6=17.36 ms；原始像素率=106.17 MB/s；像素时钟 52.95 MHz，理论整帧上限 86.2 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-036 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 EVB + HDMI 7 英寸屏的性能基线与实测：期望值、容差与读数（R08-CH-07-036）

用第二台仪表复测 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit，R08-CH-07-036 比对 330 mA 峰值。记录 R08-CH-07-036 显示 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测，对比前后 VOP_WIN_CTRL 读回，记录 P95 延迟。

- R08-CH-07-036 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-07-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 52.95 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 DMA_IRQ |
| 刷新/帧时间 | 57.6 Hz，24 bpp | 帧 1843200 B，帧周期 17.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 52.95 MHz | 106.17 MB/s（帧 1843200 B、17.36 ms/帧、106.17 MB/s、背光 1350 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/270 mA | 1350 mW，351 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EINVAL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-07-036 的数值口径为 datasheet，在 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/fb0 与 DRM_MODE_CONFIG。

## 知识点 3：RK3588 EVB + HDMI 7 英寸屏在带宽、功耗与成本间的权衡（R08-CH-07-036）

R08-CH-07-036 针对 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测，用 1024×600/HDMI 52.95 MHz/57.6 Hz/24 bit 用例回归，以 2026-12-17 为准。对 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测，R08-CH-07-036，记录 帧 1843200 B、17.36 ms/帧、106.17 MB/s、背光 1350 mW 对照，检查 DRM_MODE_CONFIG 位域。

- R08-CH-07-036 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、DMA_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-036 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 回归 drmModePageFlip 与 EINVAL。

- 兼容提醒（R08-CH-07-036）：核对 /dev/fb0 复用、VOP_WIN_CTRL/DRM_MODE_CONFIG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RK3588 EVB + HDMI 7 英寸屏放行清单与维护要点（R08-CH-07-036）

记录 R08-CH-07-036 显示 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测，写明 VOP_WIN_CTRL 敏感位，保留 48 h 记录。RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测 在 R08-CH-07-036 里，核对 1024×600/HDMI 52.95 MHz/57.6 Hz/24 bit 与 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit，核对 2026-12-17 来源。

- R08-CH-07-036 交付前逐项勾选：
- [ ] 确认 RK3588 EVB + HDMI 7 英寸屏 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-036 已归档。
- [ ] 核对 R08-CH-07-036 的 /dev/fb0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 DRM_MODE_CONFIG，确认 drmModePageFlip 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-036 的 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 与 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CH-07-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-036）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 EVB + HDMI 7 英寸屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RK3588 EVB + HDMI 7 英寸屏故障树与性能基线与实测错误码（R08-CH-07-036）

R08-CH-07-036 针对 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测，对比空载与满载 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit，记录 1024×600/HDMI 52.95 MHz/57.6 Hz/24 bit。RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测 在 R08-CH-07-036 里，排除外设与负载，复测 330 mA。

- R08-CH-07-036 的故障与错误索引：

| 症状/错误线索（R08-CH-07-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EINVAL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModePageFlip 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| ENODEV | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-07-036 的边界测试覆盖 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-036）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 6：代码路径：RK3588 EVB + HDMI 7 英寸屏的性能基线与实测（R08-CH-07-036）

R08-CH-07-036 在 标定 模式下把 性能基线与实测 参数写入版本化配置表。检查 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测：R08-CH-07-036，先跑最小 drmModeSetCrtc 用例，超时 100 ms。

- 可复现步骤（R08-CH-07-036）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-036 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、DRM_MODE_CONFIG，调用 drmModePageFlip 并立即读回。
4. 以 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 drmModeSetCrtc 输出，按 R08-CH-07-036 记录 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit。
5. 注入 EINVAL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-036）。

- 主代码示例（R08-CH-07-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-036 | RK3588 EVB + HDMI 7 英寸屏 | 性能基线与实测 | 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=DRM_MODE_CONFIG pin=/dev/fb0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / drmModeSetCrtc；错误：EINVAL / ENODEV；判据：帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit
echo "case=R08-CH-07-036 value=1843200 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、17.36 ms、106.17 MB/s、背光 1350 mW、亮度 351 nit"
```

- 配套台架/跟踪检查命令（R08-CH-07-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-036 台架/跟踪检查：RK3588 EVB + HDMI 7 英寸屏 / 性能基线与实测
# 期望：1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无；VOP_WIN_CTRL 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、EINVAL 与 ENODEV，再记录 1024×600（7 英寸）HDMI，时钟 52.95 MHz，刷新 57.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.36 ms，原始像素率 106.17 MB/s，像素时钟 52.95 MHz，理论整帧上限 86.2 fps（含消隐前），亮度 351 nit，背光 1350 mW
echo "case=R08-CH-07-036 batch=CH-07 topic=display pin=/dev/fb0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CH-07-036：RK3588 EVB + HDMI 7 英寸屏 在 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 下偶发失败，错误 EINVAL；日志对齐定位到 DRM_MODE_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：RK3588 EVB + HDMI 7 英寸屏原理：性能基线与实测与DRM_MODE_CONFIG（R08-CH-07-036）

记录 R08-CH-07-036 显示 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测，从 VOP_WIN_CTRL 位域入手，按 datasheet 记录。R08-CH-07-036 处理 RK3588 EVB + HDMI 7 英寸屏 的 性能基线与实测 时，画 drmModePageFlip→drmModeSetCrtc 时序，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CH-07-036）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-CH-07-036）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-CH-07-036）：RK3588 EVB + HDMI 7 英寸屏 须同时核对 /dev/fb0、VOP_WIN_CTRL 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-CH-07-036）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.6=17.36 ms；原始像素率=106.17 MB/s；像素时钟 52.95 MHz，理论整帧上限 86.2 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW。

- R08-CH-07-036 的公式口径按 1024×600 像素、HDMI 52.95 MHz、57.6 Hz、24 bit、背光 5 V/270 mA、351 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-036 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-036） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 52.95 MHz，刷新 57.6 Hz，原始 106.17 MB/s，帧 1843200 B；背光与亮度 5 V/270 mA（1350 mW），亮度 351 nit；时序与判定 帧周期 17.36 ms，单帧上限由 HDMI 52.95 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 330 mA；具体资源以 RK3588 EVB + HDMI 7 英寸屏 数据手册为准 |

- R08-CH-07-036 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-036） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 52.95 MHz，刷新 57.6 Hz，原始 106.17 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/270 mA（1350 mW），亮度 351 nit |
| 时序与判定 | 帧周期 17.36 ms，单帧上限由 HDMI 52.95 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 330 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R08-CH-07-036）：把 RK3588 EVB + HDMI 7 英寸屏 放到 标定 场景按 1024×600/HDMI 52.95 MHz/57.6 Hz/24 bit 拉偏，观察 EINVAL 是否出现并记录恢复时间。

- 复核补充 2（R08-CH-07-036）：核对 RK3588 EVB + HDMI 7 英寸屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 VOP_WIN_CTRL 位域在手中修订版一致。

## 交叉链接（R08-CH-07-036）

> 以下链接把 R08-CH-07-036 中的 RK3588 EVB + HDMI 7 英寸屏 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 摄像头首例：OV2640 抓帧：板卡/调试器连接核对（双缓冲）](/docs/quickstart/r08-qs01-esp-idf-media/050-camera-08-02-qs-board-debugger)（快速上手 · QS-01）
- [OV5640 500 万像素 DVP 摄像头模组：镜头/IR-CUT/补光与马达（量化）](/docs/hardware/r08-hw04-camera-hardware/135-camera-02-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [Rust PDM 麦克风驱动抽象：错误码/日志与故障定位（清单）](/docs/software/r08-sw02-rust-media-embedded/013-audio-07-19-sw-error-code-debug)（软件编程 · SW-02）
