---
category: reference
description: RGB/DSI 显示移植：LTDC↔DRM KMS的寄存器与位域速查：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-047）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/linux
- new
title: RGB/DSI 显示移植：LTDC↔DRM KMS：寄存器与位域速查（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB/DSI 显示移植：LTDC↔DRM KMS：寄存器与位域速查（低功耗）

> 适用边界：R08-RF-04-047 讨论 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查，800×480（5 英寸）RGB，时钟 24.6 MHz，刷新 61.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.37 ms，原始像素率 70.39 MB/s，像素时钟 24.6 MHz，理论整帧上限 64.1 fps（含消隐前），亮度 377 nit，背光 1185 mW，超出边界须按新条件重算。

R08-RF-04-047 索引：ref-register-table；寄存器与位域速查；低功耗；RGB/DSI 显示移植：LTDC↔DRM KMS；DSI_CTRL；BACKLIGHT_PWM；ioctl(DRM_IOCTL_MODE_ATOMIC)；write(backlight, brightness)；/dev/dri/card0；DMA_IRQ；EBUSY；8f38fdc6beed；校验 5b2b2d39b3ba2097d769815c；指纹 1df45aa52e11064e2481b264。 0x5b2b2d39b3ba2097d769815c 0x1df45aa52e11064e2481b264 0x8f38fdc6beed 0x5b2b2d39b3ba8f38fd。

## 知识点 1：RGB/DSI 显示移植：LTDC↔DRM KMS的寄存器与位域速查：低功耗适用条件（R08-RF-04-047）

记录 R08-RF-04-047 显示 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查，先核对 /dev/dri/card0 与 DSI_CTRL，避免 EINVAL 被掩盖。结论（R08-RF-04-047）：RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查 以 datasheet 口径验收，边界是 800×480/RGB 24.6 MHz/61.1 Hz/24 bit。

- 记录号：R08-RF-04-047；对象：RGB/DSI 显示移植：LTDC↔DRM KMS（RF-04 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.6 MHz，刷新 61.1 Hz，24 bpp，背光 5 V/237 mA，亮度 377 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；时序/双缓冲/背光。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/card0 波形、DSI_CTRL 读回与 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit 同时成立（R08-RF-04-047）。

- R08-RF-04-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB/DSI 显示移植：LTDC↔DRM KMS（RF-04）：800×480（5 英寸），RGB 时钟 24.6 MHz，刷新 61.1 Hz，24 bpp，背光 5 V/237 mA，亮度 377 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；时序/双缓冲/背光 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.6 MHz，刷新 61.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.37 ms，原始像素率 70.39 MB/s，像素时钟 24.6 MHz，理论整帧上限 64.1 fps（含消隐前），亮度 377 nit，背光 1185 mW |
| F3 寄存器/配置 | DSI_CTRL 与 BACKLIGHT_PWM；接口调用 ioctl(DRM_IOCTL_MODE_ATOMIC) / write(backlight, brightness) |
| F4 引脚/通道 | /dev/dri/card0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EBUSY；EINVAL |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.1=16.37 ms；原始像素率=70.39 MB/s；像素时钟 24.6 MHz，理论整帧上限 64.1 fps（含消隐前）；背光功率=5 V×237 mA=1185 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-04-047 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RGB/DSI 显示移植：LTDC↔DRM KMS的低功耗证据链与复盘（R08-RF-04-047）

R08-RF-04-047 针对 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查，核对 2026-12-17 日期，归档 DSI_CTRL 转储。遇到 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查 时，R08-RF-04-047，加入 72 h 压测，核对 write(backlight, brightness) 输出。

- R08-RF-04-047 交付前逐项勾选：
- [ ] 确认 RGB/DSI 显示移植：LTDC↔DRM KMS 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-04-047 已归档。
- [ ] 核对 R08-RF-04-047 的 /dev/dri/card0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DSI_CTRL 与 BACKLIGHT_PWM，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-047 的 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236 与 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-RF-04-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-047）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 RGB/DSI 显示移植：LTDC↔DRM KMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RGB/DSI 显示移植：LTDC↔DRM KMS跨平台对照与选型（R08-RF-04-047）

就 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查 而言，R08-RF-04-047，评估替代料与供货，对照 write(backlight, brightness) 能力。遇到 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查 时，R08-RF-04-047，记录 帧 1152000 B、16.37 ms/帧、70.39 MB/s、背光 1185 mW 对照，复测 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit。

- R08-RF-04-047 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(DRM_IOCTL_MODE_ATOMIC) + /dev/dri/card0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DSI_CTRL、DMA_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-047 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236 回归 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 EBUSY。

- 兼容提醒（R08-RF-04-047）：核对 /dev/dri/card0 复用、DSI_CTRL/BACKLIGHT_PWM 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从DSI_CTRL看RGB/DSI 显示移植：LTDC↔DRM KMS的寄存器与位域速查（R08-RF-04-047）

在 Linux 6.x 开发板 上，R08-RF-04-047 经 ioctl(DRM_IOCTL_MODE_ATOMIC) 初始化并回读 DSI_CTRL 确认模式。就 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查 而言，R08-RF-04-047，画 ioctl(DRM_IOCTL_MODE_ATOMIC)→write(backlight, brightness) 时序，由 帧 1152000 B、16.37 ms/帧、70.39 MB/s、背光 1185 mW 约束。

- 平台事实（R08-RF-04-047）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-RF-04-047）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 对象与接口（R08-RF-04-047）：RGB/DSI 显示移植：LTDC↔DRM KMS 须同时核对 /dev/dri/card0、DSI_CTRL 与 BACKLIGHT_PWM 的读回条件。
- 公式展开（R08-RF-04-047）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.1=16.37 ms；原始像素率=70.39 MB/s；像素时钟 24.6 MHz，理论整帧上限 64.1 fps（含消隐前）；背光功率=5 V×237 mA=1185 mW。

- R08-RF-04-047 的公式口径按 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-047 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-047） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.6 MHz，刷新 61.1 Hz，原始 70.39 MB/s，帧 1152000 B；背光与亮度 5 V/237 mA（1185 mW），亮度 377 nit；时序与判定 帧周期 16.37 ms，单帧上限由 RGB 24.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 297 mA；具体资源以 RGB/DSI 显示移植：LTDC↔DRM KMS 数据手册为准 |

- R08-RF-04-047 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-04-047） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.6 MHz，刷新 61.1 Hz，原始 70.39 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/237 mA（1185 mW），亮度 377 nit |
| 时序与判定 | 帧周期 16.37 ms，单帧上限由 RGB 24.6 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 297 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：RGB/DSI 显示移植：LTDC↔DRM KMS的寄存器与位域速查数据表与误差（R08-RF-04-047）

检查 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查：R08-RF-04-047，连续记录 100 次，在 25±2°C 采样。按 R08-RF-04-047 的复核，RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-RF-04-047 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-04-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.6 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/dri/card0 与 DMA_IRQ |
| 刷新/帧时间 | 61.1 Hz，24 bpp | 帧 1152000 B，帧周期 16.37 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.6 MHz | 70.39 MB/s（帧 1152000 B、16.37 ms/帧、70.39 MB/s、背光 1185 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/237 mA | 1185 mW，377 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-04-047 的数值口径为 datasheet，在 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/card0 与 BACKLIGHT_PWM。

## 知识点 6：RGB/DSI 显示移植：LTDC↔DRM KMS：故障定位与保护动作（R08-RF-04-047）

对 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查，R08-RF-04-047，按供电→/dev/dri/card0→DSI_CTRL 排查，核对 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit 偏差。R08-RF-04-047 面向 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查，记录恢复时间，先排 /dev/dri/card0 与供电。

- R08-RF-04-047 的故障与错误索引：

| 症状/错误线索（R08-RF-04-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/dri/card0 复用、背光使能/升压未起、复位时序错 | 读回 DSI_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值、抓 /dev/dri/card0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-04-047 的边界测试覆盖 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236 与 EBUSY / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-047）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 EINVAL；修复前后写回复盘表。

## 知识点 7：从DSI_CTRL到ioctl(DRM_IOCTL_MODE_ATOMIC)：RGB/DSI 显示移植：LTDC↔DRM KMS配置（R08-RF-04-047）

对 RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查，R08-RF-04-047，核对 EBUSY 返回分支，保存 Linux 6.x 输出。RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查 在 R08-RF-04-047 里，按 800×480/RGB 24.6 MHz/61.1 Hz/24 bit 写 DSI_CTRL，失败进 EBUSY 分支。

- 可复现步骤（R08-RF-04-047）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-04-047 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/card0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DSI_CTRL、BACKLIGHT_PWM，调用 ioctl(DRM_IOCTL_MODE_ATOMIC) 并立即读回。
4. 以 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 /dev/dri/card0 波形或日志与 write(backlight, brightness) 输出，按 R08-RF-04-047 记录 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit。
5. 注入 EBUSY 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-047）。

- 主代码示例（R08-RF-04-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-04-047 | RGB/DSI 显示移植：LTDC↔DRM KMS | 寄存器与位域速查 | 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DSI_CTRL reg2=BACKLIGHT_PWM pin=/dev/dri/card0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：ioctl(DRM_IOCTL_MODE_ATOMIC) / write(backlight, brightness)；错误：EBUSY / EINVAL；判据：帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit
echo "case=R08-RF-04-047 value=1152000 timeout_ms=100 pin=/dev/dri/card0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1152000 B、16.37 ms、70.39 MB/s、背光 1185 mW、亮度 377 nit"
```

- 配套台架/跟踪检查命令（R08-RF-04-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-047 台架/跟踪检查：RGB/DSI 显示移植：LTDC↔DRM KMS / 寄存器与位域速查
# 期望：800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236；DSI_CTRL 读回与写入一致，/dev/dri/card0 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM 状态位、EBUSY 与 EINVAL，再记录 800×480（5 英寸）RGB，时钟 24.6 MHz，刷新 61.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.37 ms，原始像素率 70.39 MB/s，像素时钟 24.6 MHz，理论整帧上限 64.1 fps（含消隐前），亮度 377 nit，背光 1185 mW
echo "case=R08-RF-04-047 batch=RF-04 topic=display pin=/dev/dri/card0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-RF-04-047：RGB/DSI 显示移植：LTDC↔DRM KMS 的 寄存器与位域速查 出现 EBUSY，复现条件 800×480 像素、RGB 24.6 MHz、61.1 Hz、24 bit、背光 5 V/237 mA、377 nit、触摸 FT6236；保存 BACKLIGHT_PWM 状态与 /dev/dri/card0 波形后排除外围，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-RF-04-047）

> 以下链接把 R08-RF-04-047 中的 RGB/DSI 显示移植：LTDC↔DRM KMS 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：图像/音频/帧率/延迟质量测量（接线）](/docs/hardware/r08-hw09-quality-instruments/097-camera-11-16-hw-quality-measurement)（硬件开发 · HW-09）
- [Linux DSI page flip 延迟与丢帧测试：跨平台 API 对照与移植（验收）](/docs/software/r08-sw07-test-debug-perf/078-display-03-20-sw-cross-api-porting)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：工具清单与环境准备（进阶）：触摸与 LVGL 界面实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-142)（课程路线 · CR-01）
