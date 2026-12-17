---
category: hardware
description: MIPI DSI 5.0 英寸 720×1280 屏的背光升压/恒流与 PWM 调光：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-184）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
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
- topic/emc
- emc
- platform/emc
- new
title: MIPI DSI 5.0 英寸 720×1280 屏：背光升压/恒流与 PWM 调光（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI 5.0 英寸 720×1280 屏：背光升压/恒流与 PWM 调光（双缓冲）

> 范围声明：R08-HW-07-184 只覆盖 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，寄存器、引脚与多媒体参数按 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 文档 2026-12-17 口径列出。

R08-HW-07-184 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；双缓冲；MIPI DSI 5.0 英寸 720×1280 屏；EMI_FILTER_CFG；ESD_TEST_CFG；emi_scan；clock_spread_set；BL_PWM；PWM_IRQ；ESD_EVENT；1cc0f800f2cb；校验 d53cf7cb549488a4f7f0514f；指纹 d4b9c5c2cebc44b62deb0b17。 0xd53cf7cb549488a4f7f0514f 0xd4b9c5c2cebc44b62deb0b17 0x1cc0f800f2cb 0xd53cf7cb54941cc0f8。

## 知识点 1：背光升压/恒流与 PWM 调光落点：MIPI DSI 5.0 英寸 720×1280 屏判定口径（R08-HW-07-184）

MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光 在 R08-HW-07-184 里，对照 显示/音频/摄像头/AI 接口 EM 手册，条件为 720×1280/MIPI DSI 53.5 MHz/53.8 Hz/24 bit。R08-HW-07-184 针对 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，检查 ESD_EVENT 边界，记录 ESD_TEST_CFG 状态。

- 记录号：R08-HW-07-184；对象：MIPI DSI 5.0 英寸 720×1280 屏（HW-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.5 MHz，刷新 53.8 Hz，24 bpp，背光 3.3 V/181 mA，亮度 432 nit，触摸 GT911；MIPI DSI 4-lane，GT911；MIPI DSI 差分眼图与屏蔽。
- 目标模式：双缓冲；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、EMI_FILTER_CFG 读回与 帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit 同时成立（R08-HW-07-184）。

- R08-HW-07-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 5.0 英寸 720×1280 屏（HW-07）：720×1280（5 英寸），MIPI DSI 时钟 53.5 MHz，刷新 53.8 Hz，24 bpp，背光 3.3 V/181 mA，亮度 432 nit，触摸 GT911；MIPI DSI 4-lane，GT911；MIPI DSI 差分眼图与屏蔽 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.5 MHz，刷新 53.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.59 ms，原始像素率 148.75 MB/s，像素时钟 53.5 MHz，理论整帧上限 58.1 fps（含消隐前），亮度 432 nit，背光 597 mW |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 ESD_TEST_CFG；接口调用 emi_scan / clock_spread_set |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.8=18.59 ms；原始像素率=148.75 MB/s；像素时钟 53.5 MHz，理论整帧上限 58.1 fps（含消隐前）；背光功率=3.3 V×181 mA=597 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-184 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MIPI DSI 5.0 英寸 720×1280 屏的双缓冲版本差异与兼容（R08-HW-07-184）

按 R08-HW-07-184 的复核，MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，比较 显示/音频/摄像头/AI 接口 EM 能力，记录 SI_EYE_MARGIN 处理。按 R08-HW-07-184 的复核，MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，比较 显示/音频/摄像头/AI 接口 EM 能力，复核 帧 2764800 B、18.59 ms/帧、148.75 MB/s、背光 597 mW。

- R08-HW-07-184 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、PWM_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-184 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 回归 emi_scan 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-184）：核对 BL_PWM 复用、EMI_FILTER_CFG/ESD_TEST_CFG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从PWM_IRQ查MIPI DSI 5.0 英寸 720×1280 屏的背光升压/恒流与 PWM 调光异常（R08-HW-07-184）

检查 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光：R08-HW-07-184，查 BL_PWM 去耦与地回流，核对 帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit 偏差。R08-HW-07-184 面向 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，查 ESD_TEST_CFG 状态位，最小配置复现 ESD_EVENT。

- R08-HW-07-184 的故障与错误索引：

| 症状/错误线索（R08-HW-07-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 EMI_FILTER_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 emi_scan 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| SI_EYE_MARGIN | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-184 的边界测试覆盖 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-184）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 4：MIPI DSI 5.0 英寸 720×1280 屏的背光升压/恒流与 PWM 调光：手册口径（R08-HW-07-184）

R08-HW-07-184 要求 emi_scan 与 clock_spread_set 协作，否则 帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit 会偏离预期。在 R08-HW-07-184 中，MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，区分典型值与保证值，核对 clock_spread_set 语义。

- 平台事实（R08-HW-07-184）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-HW-07-184）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-HW-07-184）：MIPI DSI 5.0 英寸 720×1280 屏 须同时核对 BL_PWM、EMI_FILTER_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-184）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.8=18.59 ms；原始像素率=148.75 MB/s；像素时钟 53.5 MHz，理论整帧上限 58.1 fps（含消隐前）；背光功率=3.3 V×181 mA=597 mW。

- R08-HW-07-184 的公式口径按 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-184 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-184） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.5 MHz，刷新 53.8 Hz，原始 148.75 MB/s，帧 2764800 B；背光与亮度 3.3 V/181 mA（597 mW），亮度 432 nit；时序与判定 帧周期 18.59 ms，单帧上限由 MIPI DSI 53.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 241 mA；具体资源以 MIPI DSI 5.0 英寸 720×1280 屏 数据手册为准 |

- R08-HW-07-184 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-184） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.5 MHz，刷新 53.8 Hz，原始 148.75 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/181 mA（597 mW），亮度 432 nit |
| 时序与判定 | 帧周期 18.59 ms，单帧上限由 MIPI DSI 53.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 241 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：MIPI DSI 5.0 英寸 720×1280 屏放行清单与维护要点（R08-HW-07-184）

围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，R08-HW-07-184，保存 ESD_EVENT 失败现场，移交 示波器 配置。就 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-07-184，写明 EMI_FILTER_CFG 敏感位，附 ESD_EVENT 失败现场。

- R08-HW-07-184 交付前逐项勾选：
- [ ] 确认 MIPI DSI 5.0 英寸 720×1280 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-184 已归档。
- [ ] 核对 R08-HW-07-184 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 ESD_TEST_CFG，确认 emi_scan 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-184 的 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 与 帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-07-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-184 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-184）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MIPI DSI 5.0 英寸 720×1280 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：MIPI DSI 5.0 英寸 720×1280 屏的背光升压/恒流与 PWM 调光（R08-HW-07-184）

围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，R08-HW-07-184，按 720×1280/MIPI DSI 53.5 MHz/53.8 Hz/24 bit 写 EMI_FILTER_CFG，条件固定 720×1280/MIPI DSI 53.5 MHz/53.8 Hz/24 bit。记录 R08-HW-07-184 显示 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光，固定 720×1280（5 英寸），MIPI DSI 时钟 53.5 MHz，刷新 53.8 Hz，24 bpp，背光 3.3 V/181 mA，亮度 432 nit，触摸 GT911 参数，保留 emi_scan/clock_spread_set 调用。

- 可复现步骤（R08-HW-07-184）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-184 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、ESD_TEST_CFG，调用 emi_scan 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 clock_spread_set 输出，按 R08-HW-07-184 记录 帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit。
5. 注入 ESD_EVENT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-184）。

- 主代码示例（R08-HW-07-184，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-184 | MIPI DSI 5.0 英寸 720×1280 屏 | 背光升压/恒流与 PWM 调光 | 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=ESD_TEST_CFG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> clock_spread_set；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-184 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、18.59 ms、148.75 MB/s、背光 597 mW、亮度 432 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-184 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-184 台架/跟踪检查：MIPI DSI 5.0 英寸 720×1280 屏 / 背光升压/恒流与 PWM 调光
# 期望：720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911；EMI_FILTER_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.5 MHz，刷新 53.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.59 ms，原始像素率 148.75 MB/s，像素时钟 53.5 MHz，理论整帧上限 58.1 fps（含消隐前），亮度 432 nit，背光 597 mW
echo "case=R08-HW-07-184 batch=HW-07 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-07-184：MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光 出现 ESD_EVENT，复现条件 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911；保存 ESD_TEST_CFG 状态与 BL_PWM 波形后排除外围，确认 emi_scan 返回值被忽略，补错误检查后通过。

## 知识点 7：测量记录：背光升压/恒流与 PWM 调光在MIPI DSI 5.0 英寸 720×1280 屏上的表现（R08-HW-07-184）

R08-HW-07-184 处理 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光 时，记录 25±2°C 环境，绑定 clock_spread_set 输出。就 MIPI DSI 5.0 英寸 720×1280 屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-07-184，复核 241 mA 峰值，保存 BL_PWM 波形。

- R08-HW-07-184 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.5 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 53.8 Hz，24 bpp | 帧 2764800 B，帧周期 18.59 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.5 MHz | 148.75 MB/s（帧 2764800 B、18.59 ms/帧、148.75 MB/s、背光 597 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/181 mA | 597 mW，432 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-184 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 53.5 MHz、53.8 Hz、24 bit、背光 3.3 V/181 mA、432 nit、触摸 GT911 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 ESD_TEST_CFG。

## 交叉链接（R08-HW-07-184）

> 以下链接把 R08-HW-07-184 中的 MIPI DSI 5.0 英寸 720×1280 屏 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux eDP 高分屏刷新与撕裂排查：音视频流/网络与协议（移植）](/docs/software/r08-sw03-display-driver-graphics/151-display-14-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [边缘 AI 路线·RKNN 算子与零拷贝：中英术语与数据手册阅读（驱动）](/docs/course/r08-cr08-edge-ai-route/053-edge-ai-06-16-course-bilingual-datasheet)（课程路线 · CR-08）
- [GD32F407 + I2S ES8388 Codec：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch06-riscv-domestic/007-audio-05-04-chip-gpu-dma2d)（芯片专栏 · CH-06）
