---
category: reference
description: 低功耗显示与电子纸速查入口的验收/标定/测试清单：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-048）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/bench
- new
title: 低功耗显示与电子纸速查入口：验收/标定/测试清单（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 低功耗显示与电子纸速查入口：验收/标定/测试清单（量产）

> 阅读提示：R08-RF-01-048 属于 参考速查 · RF-01「速查表入口与显示/音频/摄像头/边缘 AI 主题入口：9 平台索引说明、表型导航、与 C 分支平台速查表对应」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-RF-01-048 索引：ref-verify-checklist；验收/标定/测试清单；量产；低功耗显示与电子纸速查入口；tb_colorimeter；tb_timebase；measure_brightness；capture_frame；CH4/MOSI；CH3_falling；trigger_missed；03971c1fca35；校验 88aa0d6aa2e2a1fa275ca27c；指纹 d9cdc85f83764fbcc1944811。 0x88aa0d6aa2e2a1fa275ca27c 0xd9cdc85f83764fbcc1944811 0x03971c1fca35 0x88aa0d6aa2e203971c。

## 知识点 1：低功耗显示与电子纸速查入口 · 验收/标定/测试清单：量产结论与边界（R08-RF-01-048）

R08-RF-01-048 处理 低功耗显示与电子纸速查入口 的 验收/标定/测试清单 时，核对 measure_brightness 返回，关注 79 mA。低功耗显示与电子纸速查入口 的 验收/标定/测试清单 在 R08-RF-01-048 里，关注 79 mA 峰值，核对 CH4/MOSI 波形。

- 记录号：R08-RF-01-048；对象：低功耗显示与电子纸速查入口（RF-01 / 显示与图形接口）。
- 关键约束：250×122（2.13 英寸），SPI 时钟 4.1 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 99 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电。
- 目标模式：量产；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_colorimeter 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit 同时成立（R08-RF-01-048）。

- R08-RF-01-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗显示与电子纸速查入口（RF-01）：250×122（2.13 英寸），SPI 时钟 4.1 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 99 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 4.1 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4.1 MHz 上限 0.512 MB/s，整帧上限 134.4 fps，亮度 99 nit，背光 63 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 measure_brightness / capture_frame |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4.1 MHz 上限 0.512 MB/s，整帧上限 134.4 fps；背光功率=3.3 V×19 mA=63 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-048 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗显示与电子纸速查入口的验收/标定/测试清单：手册口径（R08-RF-01-048）

检查 低功耗显示与电子纸速查入口 的 验收/标定/测试清单：R08-RF-01-048，映射到帧/样本/张量，保留 1% 余量。R08-RF-01-048 的事实依据：逻辑分析仪测 40 MHz SPI ，对应 tb_timebase 与 CH4/MOSI。

- 平台事实（R08-RF-01-048）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-RF-01-048）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-01-048）：低功耗显示与电子纸速查入口 须同时核对 CH4/MOSI、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-01-048）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4.1 MHz 上限 0.512 MB/s，整帧上限 134.4 fps；背光功率=3.3 V×19 mA=63 mW。

- R08-RF-01-048 的公式口径按 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-048 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-048） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 4.1 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/19 mA（63 mW），亮度 99 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 4.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 79 mA；具体资源以 低功耗显示与电子纸速查入口 数据手册为准 |

- R08-RF-01-048 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-048） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 4.1 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/19 mA（63 mW），亮度 99 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 4.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 79 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：验收/标定/测试清单最终检查：低功耗显示与电子纸速查入口（R08-RF-01-048）

记录 R08-RF-01-048 显示 低功耗显示与电子纸速查入口 的 验收/标定/测试清单，写明 tb_colorimeter 敏感位，追加 72 h 压测。低功耗显示与电子纸速查入口 的 验收/标定/测试清单 在 R08-RF-01-048 里，建立 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit 月度回归，附 trigger_missed 失败现场。

- R08-RF-01-048 交付前逐项勾选：
- [ ] 确认 低功耗显示与电子纸速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-048 已归档。
- [ ] 核对 R08-RF-01-048 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 measure_brightness 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-048 的 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-01-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-048）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 低功耗显示与电子纸速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：低功耗显示与电子纸速查入口的量产台架与判据（R08-RF-01-048）

检查 低功耗显示与电子纸速查入口 的 验收/标定/测试清单：R08-RF-01-048，用 示波器 采样 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit，与 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW 并列。对 低功耗显示与电子纸速查入口 的 验收/标定/测试清单，R08-RF-01-048，复核 79 mA 峰值，口径标 datasheet。

- R08-RF-01-048 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-01-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 4.1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH3_falling |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 4.1 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/19 mA | 63 mW，99 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-01-048 的数值口径为 datasheet，在 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_timebase。

## 知识点 5：排错路径：验收/标定/测试清单与tb_timebase（R08-RF-01-048）

遇到 低功耗显示与电子纸速查入口 的 验收/标定/测试清单 时，R08-RF-01-048，检查 DMA 缓冲所有权，验证 CH3_falling 与日志。R08-RF-01-048 处理 低功耗显示与电子纸速查入口 的 验收/标定/测试清单 时，验证 trigger_missed 修复效果，避免盲换模块。

- R08-RF-01-048 的故障与错误索引：

| 症状/错误线索（R08-RF-01-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_brightness 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-01-048 的边界测试覆盖 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-048）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：对照与取舍：低功耗显示与电子纸速查入口的验收/标定/测试清单（R08-RF-01-048）

按 R08-RF-01-048 的复核，低功耗显示与电子纸速查入口 的 验收/标定/测试清单，比较 多媒体测量台架 能力，复核 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW。检查 低功耗显示与电子纸速查入口 的 验收/标定/测试清单：R08-RF-01-048，比较 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit 与功耗，评估 trigger_missed 差异。

- R08-RF-01-048 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH3_falling 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-048 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 回归 measure_brightness 与 trigger_missed。

- 兼容提醒（R08-RF-01-048）：核对 CH4/MOSI 复用、tb_colorimeter/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：低功耗显示与电子纸速查入口的验收/标定/测试清单（R08-RF-01-048）

检查 低功耗显示与电子纸速查入口 的 验收/标定/测试清单：R08-RF-01-048，保留 示波器 日志，一次只改一变量。R08-RF-01-048 先调用 measure_brightness 初始化，再读 tb_colorimeter 并检查 trigger_missed。

- 可复现步骤（R08-RF-01-048）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-048 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 measure_brightness 并立即读回。
4. 以 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 capture_frame 输出，按 R08-RF-01-048 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-048）。

- 主代码示例（R08-RF-01-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-048 | 低功耗显示与电子纸速查入口 | 验收/标定/测试清单 | 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH4/MOSI irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_brightness / capture_frame；错误：trigger_missed / probe_ground_loop
echo "case=R08-RF-01-048 bench value=3812 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-048", "metric", "帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 99 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-048 台架/跟踪检查：低功耗显示与电子纸速查入口 / 验收/标定/测试清单
# 期望：250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无；tb_colorimeter 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 250×122（2.13 英寸）SPI，时钟 4.1 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4.1 MHz 上限 0.512 MB/s，整帧上限 134.4 fps，亮度 99 nit，背光 63 mW
echo "case=R08-RF-01-048 batch=RF-01 topic=display pin=CH4/MOSI irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-01-048：低功耗显示与电子纸速查入口 在 量产 模式出现 probe_ground_loop；核对供电、时钟与 CH4/MOSI 电平，读回 tb_colorimeter/tb_timebase 发现 measure_brightness 配置与预期不符，改为 250×122 像素、SPI 4.1 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、99 nit、触摸 无 后通过。

## 交叉链接（R08-RF-01-048）

> 以下链接把 R08-RF-01-048 中的 低功耗显示与电子纸速查入口 与 验收/标定/测试清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：图像/音频/帧率/延迟质量测量（低功耗）](/docs/hardware/r08-hw08-wiring-test/028-audio-08-16-hw-quality-measurement)（硬件开发 · HW-08）
- [ESP32-S3 推理内存/延迟剖析：TFLite Micro/ONNX/NCNN 推理](/docs/software/r08-sw07-test-debug-perf/014-edge-ai-11-09-sw-edge-inference-runtime)（软件编程 · SW-07）
- [面试与认证·NPU/量化/内存题：项目里程碑与作品交付（清单）](/docs/course/r08-cr10-production-interview/018-edge-ai-07-12-course-project-milestone)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
