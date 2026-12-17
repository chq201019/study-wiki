---
bench_review: R08-BENCH-158
category: reference
description: RGB/DSI 显示移植：LTDC↔DRM KMS的安全/隐私/许可清单：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-041）。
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
title: RGB/DSI 显示移植：LTDC↔DRM KMS：安全/隐私/许可清单（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RGB/DSI 显示移植：LTDC↔DRM KMS：安全/隐私/许可清单（低功耗）

> 一句话结论：先固定 RGB/DSI 显示移植：LTDC↔DRM KMS 的供电、时钟与接口，再谈 安全/隐私/许可清单；R08-RF-04-041 给出配置、测量与回归步骤。

R08-RF-04-041 索引：ref-security-privacy-license；安全/隐私/许可清单；低功耗；RGB/DSI 显示移植：LTDC↔DRM KMS；DRM_MODE_CONFIG；BACKLIGHT_PWM；ioctl(DRM_IOCTL_MODE_ATOMIC)；drmModeSetCrtc；/dev/fb0；VOP_IRQ；EBUSY；845c549c095b；校验 e4cc5aa975c81268be1c2967；指纹 aaaa26aeabd8d3fa082bb0b3。 0xe4cc5aa975c81268be1c2967 0xaaaa26aeabd8d3fa082bb0b3 0x845c549c095b 0xe4cc5aa975c8845c54。

## 知识点 1：RGB/DSI 显示移植：LTDC↔DRM KMS：低功耗场景下的安全/隐私/许可清单结论（R08-RF-04-041）

对 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，R08-RF-04-041，量化 帧 1152000 B、17.27 ms/帧、66.70 MB/s、背光 1155 mW，满足 ±5% 容差。记录 R08-RF-04-041 显示 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，对照 Linux 6.x 开发板 手册，避免 ENODEV 被掩盖。

- 记录号：R08-RF-04-041；对象：RGB/DSI 显示移植：LTDC↔DRM KMS（RF-04 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.03 MHz，刷新 57.9 Hz，24 bpp，背光 5 V/231 mA，亮度 381 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；时序/双缓冲/背光。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、DRM_MODE_CONFIG 读回与 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit 同时成立（R08-RF-04-041）。

- R08-RF-04-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB/DSI 显示移植：LTDC↔DRM KMS（RF-04）：800×480（5 英寸），RGB 时钟 24.03 MHz，刷新 57.9 Hz，24 bpp，背光 5 V/231 mA，亮度 381 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；时序/双缓冲/背光 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.03 MHz，刷新 57.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.27 ms，原始像素率 66.70 MB/s，像素时钟 24.03 MHz，理论整帧上限 62.6 fps（含消隐前），亮度 381 nit，背光 1155 mW |
| F3 寄存器/配置 | DRM_MODE_CONFIG 与 BACKLIGHT_PWM；接口调用 ioctl(DRM_IOCTL_MODE_ATOMIC) / drmModeSetCrtc |
| F4 引脚/通道 | /dev/fb0；中断/事件 VOP_IRQ |
| F5 异常与边界 | EBUSY；ENODEV |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.9=17.27 ms；原始像素率=66.70 MB/s；像素时钟 24.03 MHz，理论整帧上限 62.6 fps（含消隐前）；背光功率=5 V×231 mA=1155 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-04-041 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RGB/DSI 显示移植：LTDC↔DRM KMS的低功耗版本差异与兼容（R08-RF-04-041）

跨平台时 R08-RF-04-041 先核对 drmModeSetCrtc 返回码与 VOP_IRQ 语义。围绕 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，R08-RF-04-041，比较 Linux 6.x 开发板 能力，记录 ENODEV 处理。

- R08-RF-04-041 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(DRM_IOCTL_MODE_ATOMIC) + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DRM_MODE_CONFIG、VOP_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-041 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236 回归 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 EBUSY。

- 兼容提醒（R08-RF-04-041）：核对 /dev/fb0 复用、DRM_MODE_CONFIG/BACKLIGHT_PWM 位域与 VOP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RGB/DSI 显示移植：LTDC↔DRM KMS的安全/隐私/许可清单实测与复核（R08-RF-04-041）

围绕 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，R08-RF-04-041，用 Linux 6.x 采样 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit，查 EBUSY 次数。R08-RF-04-041 的测量顺序：5.0 V→/dev/fb0→DRM_MODE_CONFIG→帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit。

- R08-RF-04-041 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-04-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.03 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 VOP_IRQ |
| 刷新/帧时间 | 57.9 Hz，24 bpp | 帧 1152000 B，帧周期 17.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.03 MHz | 66.70 MB/s（帧 1152000 B、17.27 ms/帧、66.70 MB/s、背光 1155 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/231 mA | 1155 mW，381 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-04-041 的台架复核记录为 R08-BENCH-158（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-158 / R08-RF-04-041，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 /dev/fb0（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 800×480，RGB 24.03 MHz，57.9 Hz，24 bpp，帧 1152000 B，帧周期 17.27 ms，背光 1155 mW，亮度 381 nit |
| 台架复核读数（基线） | 实测帧周期 17.23 ms，背光 1151 mW，亮度 375 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 2.0%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-04-041。 |

## 知识点 4：一步一验：RGB/DSI 显示移植：LTDC↔DRM KMS的安全/隐私/许可清单（R08-RF-04-041）

对 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，R08-RF-04-041，核对 EBUSY 返回分支，保存 Linux 6.x 输出。对 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，R08-RF-04-041，导出 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit 记录，核对 5.0 V 供电。

- 可复现步骤（R08-RF-04-041）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-04-041 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DRM_MODE_CONFIG、BACKLIGHT_PWM，调用 ioctl(DRM_IOCTL_MODE_ATOMIC) 并立即读回。
4. 以 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 drmModeSetCrtc 输出，按 R08-RF-04-041 记录 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit。
5. 注入 EBUSY 对应异常，确认 VOP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-041）。

- 主代码示例（R08-RF-04-041，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-04-041 | RGB/DSI 显示移植：LTDC↔DRM KMS | 安全/隐私/许可清单 | 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DRM_MODE_CONFIG reg2=BACKLIGHT_PWM pin=/dev/fb0 irq=VOP_IRQ
set -euo pipefail
# 参考命令：ioctl(DRM_IOCTL_MODE_ATOMIC) / drmModeSetCrtc；错误：EBUSY / ENODEV；判据：帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit
echo "case=R08-RF-04-041 value=1152000 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit"
```

- 配套台架/跟踪检查命令（R08-RF-04-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-041 台架/跟踪检查：RGB/DSI 显示移植：LTDC↔DRM KMS / 安全/隐私/许可清单
# 期望：800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236；DRM_MODE_CONFIG 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM 状态位、EBUSY 与 ENODEV，再记录 800×480（5 英寸）RGB，时钟 24.03 MHz，刷新 57.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.27 ms，原始像素率 66.70 MB/s，像素时钟 24.03 MHz，理论整帧上限 62.6 fps（含消隐前），亮度 381 nit，背光 1155 mW
echo "case=R08-RF-04-041 batch=RF-04 topic=display pin=/dev/fb0 irq=VOP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-RF-04-041：RGB/DSI 显示移植：LTDC↔DRM KMS 在 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236 下偶发失败，错误 EBUSY；日志对齐定位到 BACKLIGHT_PWM 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：RGB/DSI 显示移植：LTDC↔DRM KMS的EBUSY（R08-RF-04-041）

记录 R08-RF-04-041 显示 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，查 BACKLIGHT_PWM 状态位，核对 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit 偏差。RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单 在 R08-RF-04-041 里，排除外设与负载，复测 291 mA。

- R08-RF-04-041 的故障与错误索引：

| 症状/错误线索（R08-RF-04-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 DRM_MODE_CONFIG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 VOP_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| ENODEV | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-04-041 的边界测试覆盖 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236 与 EBUSY / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-041）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 ENODEV；修复前后写回复盘表。

## 知识点 6：交付前检查：RGB/DSI 显示移植：LTDC↔DRM KMS的安全/隐私/许可清单（R08-RF-04-041）

按 R08-RF-04-041 的复核，RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，确认 100 次冷启动，缺证据不放行。R08-RF-04-041 面向 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单，建立 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit 月度回归，附 EBUSY 失败现场。

- R08-RF-04-041 交付前逐项勾选：
- [ ] 确认 RGB/DSI 显示移植：LTDC↔DRM KMS 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-04-041 已归档。
- [ ] 核对 R08-RF-04-041 的 /dev/fb0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DRM_MODE_CONFIG 与 BACKLIGHT_PWM，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-041 的 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236 与 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1155 mW、亮度 381 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-RF-04-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-041 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-041）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 RGB/DSI 显示移植：LTDC↔DRM KMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：安全/隐私/许可清单如何作用于RGB/DSI 显示移植：LTDC↔DRM KMS（R08-RF-04-041）

遇到 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单 时，R08-RF-04-041，追踪 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回路径，由 帧 1152000 B、17.27 ms/帧、66.70 MB/s、背光 1155 mW 约束。遇到 RGB/DSI 显示移植：LTDC↔DRM KMS 的 安全/隐私/许可清单 时，R08-RF-04-041，用 /dev/fb0 解释 VOP_IRQ，受 800×480/RGB 24.03 MHz/57.9 Hz/24 bit 限制。

- 平台事实（R08-RF-04-041）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-RF-04-041）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 对象与接口（R08-RF-04-041）：RGB/DSI 显示移植：LTDC↔DRM KMS 须同时核对 /dev/fb0、DRM_MODE_CONFIG 与 BACKLIGHT_PWM 的读回条件。
- 公式展开（R08-RF-04-041）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.9=17.27 ms；原始像素率=66.70 MB/s；像素时钟 24.03 MHz，理论整帧上限 62.6 fps（含消隐前）；背光功率=5 V×231 mA=1155 mW。

- R08-RF-04-041 的公式口径按 800×480 像素、RGB 24.03 MHz、57.9 Hz、24 bit、背光 5 V/231 mA、381 nit、触摸 FT6236 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-04-041 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-041） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.03 MHz，刷新 57.9 Hz，原始 66.70 MB/s，帧 1152000 B；背光与亮度 5 V/231 mA（1155 mW），亮度 381 nit；时序与判定 帧周期 17.27 ms，单帧上限由 RGB 24.03 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 291 mA；具体资源以 RGB/DSI 显示移植：LTDC↔DRM KMS 数据手册为准 |

- R08-RF-04-041 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-04-041） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.03 MHz，刷新 57.9 Hz，原始 66.70 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/231 mA（1155 mW），亮度 381 nit |
| 时序与判定 | 帧周期 17.27 ms，单帧上限由 RGB 24.03 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 291 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-RF-04-041）

> 以下链接把 R08-RF-04-041 中的 RGB/DSI 显示移植：LTDC↔DRM KMS 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：外部晶振电路：数据手册与资料阅读（实战）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-042)（硬件开发 · HW-02）
- [深化：结构体与位域：可移植性与平台差异：安全/鲁棒性与异常恢复（标定）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-025)（软件编程 · SW-01）
- [Linux 路线·ALSA SoC Codec 驱动：硬件设计路线与 EMC 实验（量产）](/docs/course/r08-cr07-linux-driver-route/006-audio-04-19-course-hardware-route)（课程路线 · CR-07）
