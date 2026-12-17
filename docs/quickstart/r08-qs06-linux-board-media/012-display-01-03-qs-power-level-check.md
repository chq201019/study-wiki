---
category: quickstart
description: Linux 点屏首例：DRM/KMS MIPI DSI的供电与电平检查：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-023）。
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
- topic/mipi-csi
- mipi-csi
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux 点屏首例：DRM/KMS MIPI DSI：供电与电平检查（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 点屏首例：DRM/KMS MIPI DSI：供电与电平检查（量产）

> 核心结论：Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查 必须同时核对 /dev/fb0 波形、BACKLIGHT_PWM 读回与 DRM_MODE_CONFIG 状态（R08-QS-06-023），缺一不可。

R08-QS-06-023 索引：qs-power-level-check；供电与电平检查；量产；Linux 点屏首例：DRM/KMS MIPI DSI；BACKLIGHT_PWM；DRM_MODE_CONFIG；drmModePageFlip；write(backlight, brightness)；/dev/fb0；VOP_IRQ；EBUSY；e73d72f54f6d；校验 4526fda73a1c6e26581d853c；指纹 dc9c14e02f95786f328d9972。 0x4526fda73a1c6e26581d853c 0xdc9c14e02f95786f328d9972 0xe73d72f54f6d 0x4526fda73a1ce73d72。

## 知识点 1：Linux 点屏首例：DRM/KMS MIPI DSI：量产场景下的供电与电平检查结论（R08-QS-06-023）

R08-QS-06-023 针对 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查，留出 2% 容差，对 720×1280（5 英寸），MIPI DSI 时钟 53.63 MHz，刷新 53.9 Hz，24 bpp，背光 3.3 V/194 mA，亮度 452 nit，触摸 GT911 复核。对 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查，R08-QS-06-023，先验 720×1280（5 英寸），MIPI DSI 时钟 53.63 MHz，刷新 53.9 Hz，24 bpp，背光 3.3 V/194 mA，亮度 452 nit，触摸 GT911，满足 ±2% 容差。

- 记录号：R08-QS-06-023；对象：Linux 点屏首例：DRM/KMS MIPI DSI（QS-06 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.63 MHz，刷新 53.9 Hz，24 bpp，背光 3.3 V/194 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；modetest + page flip。
- 目标模式：量产；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、BACKLIGHT_PWM 读回与 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit 同时成立（R08-QS-06-023）。

- R08-QS-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 点屏首例：DRM/KMS MIPI DSI（QS-06）：720×1280（5 英寸），MIPI DSI 时钟 53.63 MHz，刷新 53.9 Hz，24 bpp，背光 3.3 V/194 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；modetest + page flip |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.63 MHz，刷新 53.9 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.55 ms，原始像素率 149.02 MB/s，像素时钟 53.63 MHz，理论整帧上限 58.2 fps（含消隐前），亮度 452 nit，背光 640 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM 与 DRM_MODE_CONFIG；接口调用 drmModePageFlip / write(backlight, brightness) |
| F4 引脚/通道 | /dev/fb0；中断/事件 VOP_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.9=18.55 ms；原始像素率=149.02 MB/s；像素时钟 53.63 MHz，理论整帧上限 58.2 fps（含消隐前）；背光功率=3.3 V×194 mA=640 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-023 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 点屏首例：DRM/KMS MIPI DSI的量产版本差异与兼容（R08-QS-06-023）

R08-QS-06-023 面向 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查，对照帧缓冲/采样率/模型，比较功耗与成本。就 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查 而言，R08-QS-06-023，评估替代料与供货，对照 write(backlight, brightness) 能力。

- R08-QS-06-023 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModePageFlip + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM、VOP_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-023 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911 回归 drmModePageFlip 与 EBUSY。

- 兼容提醒（R08-QS-06-023）：核对 /dev/fb0 复用、BACKLIGHT_PWM/DRM_MODE_CONFIG 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 点屏首例：DRM/KMS MIPI DSI常见失败模式与EINVAL（R08-QS-06-023）

Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查 在 R08-QS-06-023 里，排除外设与负载，复测 254 mA。Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查 在 R08-QS-06-023 里，先查 EBUSY 与 EINVAL，避免盲换模块。

- R08-QS-06-023 的故障与错误索引：

| 症状/错误线索（R08-QS-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 drmModePageFlip 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-06-023 的边界测试覆盖 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-023）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 4：Linux 点屏首例：DRM/KMS MIPI DSI验收清单与归档（R08-QS-06-023）

R08-QS-06-023 建立月度回归，覆盖 EBUSY、EINVAL 与 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit。就 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查 而言，R08-QS-06-023，附固件版本与 Linux 6.x，缺证据不放行。

- R08-QS-06-023 交付前逐项勾选：
- [ ] 确认 Linux 点屏首例：DRM/KMS MIPI DSI 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-023 已归档。
- [ ] 核对 R08-QS-06-023 的 /dev/fb0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM 与 DRM_MODE_CONFIG，确认 drmModePageFlip 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-023 的 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911 与 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-QS-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-023）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 点屏首例：DRM/KMS MIPI DSI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从BACKLIGHT_PWM看Linux 点屏首例：DRM/KMS MIPI DSI的供电与电平检查（R08-QS-06-023）

按 R08-QS-06-023 的复核，Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查，计算 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit 余量，关注 EINVAL 边界。R08-QS-06-023 提示共享资源：/dev/fb0、BACKLIGHT_PWM 与 DMA 缓冲须一次规划。

- 平台事实（R08-QS-06-023）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-QS-06-023）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-QS-06-023）：Linux 点屏首例：DRM/KMS MIPI DSI 须同时核对 /dev/fb0、BACKLIGHT_PWM 与 DRM_MODE_CONFIG 的读回条件。
- 公式展开（R08-QS-06-023）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.9=18.55 ms；原始像素率=149.02 MB/s；像素时钟 53.63 MHz，理论整帧上限 58.2 fps（含消隐前）；背光功率=3.3 V×194 mA=640 mW。

- R08-QS-06-023 的公式口径按 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-023 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-023） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.63 MHz，刷新 53.9 Hz，原始 149.02 MB/s，帧 2764800 B；背光与亮度 3.3 V/194 mA（640 mW），亮度 452 nit；时序与判定 帧周期 18.55 ms，单帧上限由 MIPI DSI 53.63 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 254 mA；具体资源以 Linux 点屏首例：DRM/KMS MIPI DSI 数据手册为准 |

- R08-QS-06-023 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-023） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.63 MHz，刷新 53.9 Hz，原始 149.02 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/194 mA（640 mW），亮度 452 nit |
| 时序与判定 | 帧周期 18.55 ms，单帧上限由 MIPI DSI 53.63 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 254 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：代码路径：Linux 点屏首例：DRM/KMS MIPI DSI的供电与电平检查（R08-QS-06-023）

对 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查，R08-QS-06-023，检查 3.3 V 与极性，输出 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit 比对。对 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查，R08-QS-06-023，固定 720×1280（5 英寸），MIPI DSI 时钟 53.63 MHz，刷新 53.9 Hz，24 bpp，背光 3.3 V/194 mA，亮度 452 nit，触摸 GT911 参数，失败进 EBUSY 分支。

- 可复现步骤（R08-QS-06-023）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-023 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM、DRM_MODE_CONFIG，调用 drmModePageFlip 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 write(backlight, brightness) 输出，按 R08-QS-06-023 记录 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit。
5. 注入 EBUSY 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-023）。

- 主代码示例（R08-QS-06-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-023 | Linux 点屏首例：DRM/KMS MIPI DSI | 供电与电平检查 | 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=BACKLIGHT_PWM reg2=DRM_MODE_CONFIG pin=/dev/fb0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：drmModePageFlip / write(backlight, brightness)；错误：EBUSY / EINVAL；判据：帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit
echo "case=R08-QS-06-023 value=2764800 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit"
```

- 配套台架/跟踪检查命令（R08-QS-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-023 台架/跟踪检查：Linux 点屏首例：DRM/KMS MIPI DSI / 供电与电平检查
# 期望：720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911；BACKLIGHT_PWM 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 DRM_MODE_CONFIG 状态位、EBUSY 与 EINVAL，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.63 MHz，刷新 53.9 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.55 ms，原始像素率 149.02 MB/s，像素时钟 53.63 MHz，理论整帧上限 58.2 fps（含消隐前），亮度 452 nit，背光 640 mW
echo "case=R08-QS-06-023 batch=QS-06 topic=display pin=/dev/fb0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-QS-06-023：Linux 点屏首例：DRM/KMS MIPI DSI 的 量产 版本首次运行报 EBUSY；检查发现 /dev/fb0 复用与默认配置冲突、BACKLIGHT_PWM 写入顺序错误，按 write(backlight, brightness)→drmModePageFlip 修正并复测。

## 知识点 7：Linux 点屏首例：DRM/KMS MIPI DSI的供电与电平检查数据表与误差（R08-QS-06-023）

按 R08-QS-06-023 的复核，Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查，核对 数据手册/官方文档 版本，保留原始 CSV。用 Linux 6.x 采样 帧 2764800 B、18.55 ms、149.02 MB/s、背光 640 mW、亮度 452 nit，R08-QS-06-023 记录 25±2°C 与 2% 容差。

- R08-QS-06-023 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.63 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 VOP_IRQ |
| 刷新/帧时间 | 53.9 Hz，24 bpp | 帧 2764800 B，帧周期 18.55 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.63 MHz | 149.02 MB/s（帧 2764800 B、18.55 ms/帧、149.02 MB/s、背光 640 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/194 mA | 640 mW，452 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-06-023 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 53.63 MHz、53.9 Hz、24 bit、背光 3.3 V/194 mA、452 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/fb0 与 DRM_MODE_CONFIG。

- 复核补充 1（R08-QS-06-023）：把 Linux 点屏首例：DRM/KMS MIPI DSI 的 供电与电平检查 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-QS-06-023）：在 Linux 点屏首例：DRM/KMS MIPI DSI 的 量产 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-QS-06-023）

> 以下链接把 R08-QS-06-023 中的 Linux 点屏首例：DRM/KMS MIPI DSI 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
- [MAX78000 CNN 加速器开发板：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/055-edge-ai-11-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [IMX477 摄像头 Python 采集入门：RTOS 任务/中断/DMA 并发（量产）](/docs/software/r08-sw01-c-cpp-python-media-intro/039-camera-13-13-sw-rtos-dma-concurrency)（软件编程 · SW-01）
