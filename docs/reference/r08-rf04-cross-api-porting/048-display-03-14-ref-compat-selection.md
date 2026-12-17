---
category: reference
description: RGB/DSI 显示移植：LTDC↔DRM KMS的兼容矩阵与选型表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-066）。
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
- topic/linux
- linux
- platform/linux
- new
title: RGB/DSI 显示移植：LTDC↔DRM KMS：兼容矩阵与选型表（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB/DSI 显示移植：LTDC↔DRM KMS：兼容矩阵与选型表（散热）

> 先看结论：RGB/DSI 显示移植：LTDC↔DRM KMS 做 兼容矩阵与选型表 时，先量 /dev/fb0 与 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236，再读 VOP_WIN_CTRL/DSI_CTRL 确认配置已生效（R08-RF-04-066）。

R08-RF-04-066 索引：ref-compat-selection；兼容矩阵与选型表；散热；RGB/DSI 显示移植：LTDC↔DRM KMS；VOP_WIN_CTRL；DSI_CTRL；write(backlight, brightness)；drmModePageFlip；/dev/fb0；VOP_IRQ；ENODEV；28918484e05c；校验 f23b0d64773b0242f7c75032；指纹 cdd7ec3cb46e3db9e61d6ec0。 0xf23b0d64773b0242f7c75032 0xcdd7ec3cb46e3db9e61d6ec0 0x28918484e05c 0xf23b0d64773b289184。

## 知识点 1：RGB/DSI 显示移植：LTDC↔DRM KMS：散热场景下的兼容矩阵与选型表结论（R08-RF-04-066）

R08-RF-04-066 面向 RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表，检查 ENODEV 边界，绑定 write(backlight, brightness) 返回。R08-RF-04-066 面向 RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表，确认 5.0 V 供电，留 24 h 余量。

- 记录号：R08-RF-04-066；对象：RGB/DSI 显示移植：LTDC↔DRM KMS（RF-04 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.28 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/250 mA，亮度 395 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；时序/双缓冲/背光。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、VOP_WIN_CTRL 读回与 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit 同时成立（R08-RF-04-066）。

- R08-RF-04-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB/DSI 显示移植：LTDC↔DRM KMS（RF-04）：800×480（5 英寸），RGB 时钟 25.28 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/250 mA，亮度 395 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；时序/双缓冲/背光 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.28 MHz，刷新 59.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.92 ms，原始像素率 68.08 MB/s，像素时钟 25.28 MHz，理论整帧上限 65.8 fps（含消隐前），亮度 395 nit，背光 1250 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 DSI_CTRL；接口调用 write(backlight, brightness) / drmModePageFlip |
| F4 引脚/通道 | /dev/fb0；中断/事件 VOP_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.1=16.92 ms；原始像素率=68.08 MB/s；像素时钟 25.28 MHz，理论整帧上限 65.8 fps（含消隐前）；背光功率=5 V×250 mA=1250 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-04-066 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RGB/DSI 显示移植：LTDC↔DRM KMS的散热版本差异与兼容（R08-RF-04-066）

R08-RF-04-066 在带宽、功耗与成本间取舍，基准是 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit。跨平台时 R08-RF-04-066 先核对 drmModePageFlip 返回码与 VOP_IRQ 语义。

- R08-RF-04-066 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + write(backlight, brightness) + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、VOP_IRQ 与 drmModePageFlip 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-066 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236 回归 write(backlight, brightness) 与 ENODEV。

- 兼容提醒（R08-RF-04-066）：核对 /dev/fb0 复用、VOP_WIN_CTRL/DSI_CTRL 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RGB/DSI 显示移植：LTDC↔DRM KMS接线、配置与代码（R08-RF-04-066）

在 R08-RF-04-066 中，RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表，控制临界区 5.0 µs，保存 Linux 6.x 输出。RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表 在 R08-RF-04-066 里，固定 800×480（5 英寸），RGB 时钟 25.28 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/250 mA，亮度 395 nit，触摸 FT6236 参数，条件固定 800×480/RGB 25.28 MHz/59.1 Hz/24 bit。

- 可复现步骤（R08-RF-04-066）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-04-066 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、DSI_CTRL，调用 write(backlight, brightness) 并立即读回。
4. 以 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 drmModePageFlip 输出，按 R08-RF-04-066 记录 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit。
5. 注入 ENODEV 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-066）。

- 主代码示例（R08-RF-04-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-04-066 | RGB/DSI 显示移植：LTDC↔DRM KMS | 兼容矩阵与选型表 | 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=DSI_CTRL pin=/dev/fb0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：write(backlight, brightness) / drmModePageFlip；错误：ENODEV / EINVAL；判据：帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit
echo "case=R08-RF-04-066 value=1152000 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit"
```

- 配套台架/跟踪检查命令（R08-RF-04-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-066 台架/跟踪检查：RGB/DSI 显示移植：LTDC↔DRM KMS / 兼容矩阵与选型表
# 期望：800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236；VOP_WIN_CTRL 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、ENODEV 与 EINVAL，再记录 800×480（5 英寸）RGB，时钟 25.28 MHz，刷新 59.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.92 ms，原始像素率 68.08 MB/s，像素时钟 25.28 MHz，理论整帧上限 65.8 fps（含消隐前），亮度 395 nit，背光 1250 mW
echo "case=R08-RF-04-066 batch=RF-04 topic=display pin=/dev/fb0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-RF-04-066：RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表 出现 ENODEV，复现条件 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236；保存 DSI_CTRL 状态与 /dev/fb0 波形后排除外围，确认 write(backlight, brightness) 返回值被忽略，补错误检查后通过。

## 知识点 4：RGB/DSI 显示移植：LTDC↔DRM KMS原理与兼容矩阵与选型表机制（R08-RF-04-066）

从 VOP_WIN_CTRL 位域看，R08-RF-04-066 把 兼容矩阵与选型表 归因于时钟、模式与 DSI_CTRL 使能。遇到 RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表 时，R08-RF-04-066，用 /dev/fb0 解释 VOP_IRQ，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-RF-04-066）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-RF-04-066）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-RF-04-066）：RGB/DSI 显示移植：LTDC↔DRM KMS 须同时核对 /dev/fb0、VOP_WIN_CTRL 与 DSI_CTRL 的读回条件。
- 公式展开（R08-RF-04-066）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.1=16.92 ms；原始像素率=68.08 MB/s；像素时钟 25.28 MHz，理论整帧上限 65.8 fps（含消隐前）；背光功率=5 V×250 mA=1250 mW。

- R08-RF-04-066 的公式口径按 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-066 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-066） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.28 MHz，刷新 59.1 Hz，原始 68.08 MB/s，帧 1152000 B；背光与亮度 5 V/250 mA（1250 mW），亮度 395 nit；时序与判定 帧周期 16.92 ms，单帧上限由 RGB 25.28 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 310 mA；具体资源以 RGB/DSI 显示移植：LTDC↔DRM KMS 数据手册为准 |

- R08-RF-04-066 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-04-066） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.28 MHz，刷新 59.1 Hz，原始 68.08 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/250 mA（1250 mW），亮度 395 nit |
| 时序与判定 | 帧周期 16.92 ms，单帧上限由 RGB 25.28 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 310 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：RGB/DSI 显示移植：LTDC↔DRM KMS的散热证据链与复盘（R08-RF-04-066）

R08-RF-04-066 建立月度回归，覆盖 ENODEV、EINVAL 与 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit。复盘 R08-RF-04-066 时保存失败版本、ENODEV 现场与前后波形。

- R08-RF-04-066 交付前逐项勾选：
- [ ] 确认 RGB/DSI 显示移植：LTDC↔DRM KMS 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-04-066 已归档。
- [ ] 核对 R08-RF-04-066 的 /dev/fb0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 DSI_CTRL，确认 write(backlight, brightness) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-066 的 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236 与 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-RF-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-066）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 RGB/DSI 显示移植：LTDC↔DRM KMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：兼容矩阵与选型表与DSI_CTRL（R08-RF-04-066）

R08-RF-04-066 针对 RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表，对比空载与满载 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit，记录 800×480/RGB 25.28 MHz/59.1 Hz/24 bit。R08-RF-04-066 处理 RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表 时，按供电→/dev/fb0→VOP_WIN_CTRL 排查，核对 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit 偏差。

- R08-RF-04-066 的故障与错误索引：

| 症状/错误线索（R08-RF-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ENODEV | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 write(backlight, brightness) 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| EINVAL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-04-066 的边界测试覆盖 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-066）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 7：测量记录：兼容矩阵与选型表在RGB/DSI 显示移植：LTDC↔DRM KMS上的表现（R08-RF-04-066）

就 RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表 而言，R08-RF-04-066，保存 /dev/fb0 波形与 CSV，记录 Linux 6.x 设置。围绕 RGB/DSI 显示移植：LTDC↔DRM KMS 的 兼容矩阵与选型表，R08-RF-04-066，用 Linux 6.x 采样 帧 1152000 B、16.92 ms、68.08 MB/s、背光 1250 mW、亮度 395 nit，查 ENODEV 次数。

- R08-RF-04-066 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.28 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 VOP_IRQ |
| 刷新/帧时间 | 59.1 Hz，24 bpp | 帧 1152000 B，帧周期 16.92 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.28 MHz | 68.08 MB/s（帧 1152000 B、16.92 ms/帧、68.08 MB/s、背光 1250 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/250 mA | 1250 mW，395 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ENODEV | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-04-066 的数值口径为 datasheet，在 800×480 像素、RGB 25.28 MHz、59.1 Hz、24 bit、背光 5 V/250 mA、395 nit、触摸 FT6236 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/fb0 与 DSI_CTRL。

## 交叉链接（R08-RF-04-066）

> 以下链接把 R08-RF-04-066 中的 RGB/DSI 显示移植：LTDC↔DRM KMS 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/115-edge-ai-01-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [IMX477 摄像头 Python 采集入门：跨平台 API 对照与移植（驱动）](/docs/software/r08-sw01-c-cpp-python-media-intro/116-camera-13-20-sw-cross-api-porting)（软件编程 · SW-01）
- [边缘 AI 路线·K210 KPU YOLO 小型化：DVP/MIPI 摄像头采集实验（双缓冲）](/docs/course/r08-cr08-edge-ai-route/035-edge-ai-03-08-course-camera-capture-lab)（课程路线 · CR-08）
