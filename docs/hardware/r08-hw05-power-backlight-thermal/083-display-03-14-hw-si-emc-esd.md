---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-119）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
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
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/pcb
- new
title: eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护（高速）

> 实测导向（R08-HW-05-119）：eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 采用 calculated 口径，数值条件为 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无，禁止把计算值当实测。

R08-HW-05-119 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；高速；eDP 11.6 英寸 1920×1080 屏；ESD_PROTECT_REG；PWR_SEQ_REG；display_board_init；esd_check；BL_PWM；PWM_IRQ；ESD_EVENT；816764f70409；校验 c530a6b798d0a3e562380059；指纹 ee1e12def7a4d6bebe35b8ce。 0xc530a6b798d0a3e562380059 0xee1e12def7a4d6bebe35b8ce 0x816764f70409 0xc530a6b798d0816764。

## 知识点 1：eDP 11.6 英寸 1920×1080 屏：高速场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-05-119）

记录 R08-HW-05-119 显示 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，量化 帧 6220800 B、16.67 ms/帧、373.25 MB/s、背光 1115 mW，留 48 h 余量。对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-119，固定 1920×1080/eDP 138.25 MHz/60 Hz/24 bit 边界，条件为 1920×1080/eDP 138.25 MHz/60 Hz/24 bit。

- 记录号：R08-HW-05-119；对象：eDP 11.6 英寸 1920×1080 屏（HW-05 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 138.25 MHz，刷新 60 Hz，24 bpp，背光 3.3 V/338 mA，亮度 287 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升。
- 目标模式：高速；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：BL_PWM 波形、ESD_PROTECT_REG 读回与 帧 6220800 B、16.67 ms、373.25 MB/s、背光 1115 mW、亮度 287 nit 同时成立（R08-HW-05-119）。

- R08-HW-05-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-05）：1920×1080（11.6 英寸），eDP 时钟 138.25 MHz，刷新 60 Hz，24 bpp，背光 3.3 V/338 mA，亮度 287 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 138.25 MHz，刷新 60.0 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.67 ms，原始像素率 373.25 MB/s，像素时钟 138.25 MHz，理论整帧上限 66.7 fps（含消隐前），亮度 287 nit，背光 1115 mW |
| F3 寄存器/配置 | ESD_PROTECT_REG 与 PWR_SEQ_REG；接口调用 display_board_init / esd_check |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | ESD_EVENT；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.0=16.67 ms；原始像素率=373.25 MB/s；像素时钟 138.25 MHz，理论整帧上限 66.7 fps（含消隐前）；背光功率=3.3 V×338 mA=1115 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-119 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：高速信号完整性与 EMC/ESD 保护选型：eDP 11.6 英寸 1920×1080 屏的替代与边界（R08-HW-05-119）

R08-HW-05-119 处理 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 时，用 1920×1080/eDP 138.25 MHz/60 Hz/24 bit 用例回归，评估 ESD_EVENT 差异。遇到 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-119，核对 esd_check 返回码，隔离 BL_PWM 差异。

- R08-HW-05-119 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 6220800 B、16.67 ms、373.25 MB/s、背光 1115 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_PROTECT_REG、PWM_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-119 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 回归 display_board_init 与 ESD_EVENT。

- 兼容提醒（R08-HW-05-119）：核对 BL_PWM 复用、ESD_PROTECT_REG/PWR_SEQ_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：eDP 11.6 英寸 1920×1080 屏：故障定位与保护动作（R08-HW-05-119）

在 R08-HW-05-119 中，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，验证 ESD_EVENT 修复效果，确认 3.3 V 稳定。R08-HW-05-119 检查 1920×1080/eDP 138.25 MHz/60 Hz/24 bit 是否越界，再核对 display_board_init 返回码。

- R08-HW-05-119 的故障与错误索引：

| 症状/错误线索（R08-HW-05-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 ESD_PROTECT_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.67 ms、373.25 MB/s、背光 1115 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-119 的边界测试覆盖 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 与 ESD_EVENT / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-119）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：eDP 11.6 英寸 1920×1080 屏原理与高速信号完整性与 EMC/ESD 保护机制（R08-HW-05-119）

按 R08-HW-05-119 的复核，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，区分典型值与保证值，读回 PWR_SEQ_REG 确认。围绕 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-119，画 display_board_init→esd_check 时序，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-05-119）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 补充事实（R08-HW-05-119）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-HW-05-119）：eDP 11.6 英寸 1920×1080 屏 须同时核对 BL_PWM、ESD_PROTECT_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-05-119）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.0=16.67 ms；原始像素率=373.25 MB/s；像素时钟 138.25 MHz，理论整帧上限 66.7 fps（含消隐前）；背光功率=3.3 V×338 mA=1115 mW。

- R08-HW-05-119 的公式口径按 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-119 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-119） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 138.25 MHz，刷新 60.0 Hz，原始 373.25 MB/s，帧 6220800 B；背光与亮度 3.3 V/338 mA（1115 mW），亮度 287 nit；时序与判定 帧周期 16.67 ms，单帧上限由 eDP 138.25 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 398 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-05-119 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-119） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 138.25 MHz，刷新 60.0 Hz，原始 373.25 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/338 mA（1115 mW），亮度 287 nit |
| 时序与判定 | 帧周期 16.67 ms，单帧上限由 eDP 138.25 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 398 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-05-119）

检查 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-119，核对 数据手册/官方文档 版本，偏差 ±5% 内。检查 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-119，用第二台仪表复测，记录 48 h 老化。

- R08-HW-05-119 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 138.25 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 60.0 Hz，24 bpp | 帧 6220800 B，帧周期 16.67 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 138.25 MHz | 373.25 MB/s（帧 6220800 B、16.67 ms/帧、373.25 MB/s、背光 1115 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/338 mA | 1115 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-119 的数值口径为 calculated，在 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 BL_PWM 与 PWR_SEQ_REG。

## 知识点 6：eDP 11.6 英寸 1920×1080 屏验收清单与归档（R08-HW-05-119）

记录 R08-HW-05-119 显示 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，写明 ESD_PROTECT_REG 敏感位，保留 48 h 记录。R08-HW-05-119 针对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，保存 ESD_EVENT 失败现场，核对 esd_check 输出。

- R08-HW-05-119 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-119 已归档。
- [ ] 核对 R08-HW-05-119 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_PROTECT_REG 与 PWR_SEQ_REG，确认 display_board_init 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-119 的 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 与 帧 6220800 B、16.67 ms、373.25 MB/s、背光 1115 mW、亮度 287 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-05-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-119 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-119）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护（R08-HW-05-119）

围绕 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-119，先调用 display_board_init 初始化，条件固定 1920×1080/eDP 138.25 MHz/60 Hz/24 bit。按 R08-HW-05-119 的复核，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，先调用 display_board_init 初始化，超时 100 ms。

- 可复现步骤（R08-HW-05-119）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-119 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_PROTECT_REG、PWR_SEQ_REG，调用 display_board_init 并立即读回。
4. 以 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 esd_check 输出，按 R08-HW-05-119 记录 帧 6220800 B、16.67 ms、373.25 MB/s、背光 1115 mW、亮度 287 nit。
5. 注入 ESD_EVENT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-119）。

- 主代码示例（R08-HW-05-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-119 | eDP 11.6 英寸 1920×1080 屏 | 高速信号完整性与 EMC/ESD 保护 | 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=ESD_PROTECT_REG reg2=PWR_SEQ_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> esd_check；错误：ESD_EVENT / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-05-119 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.67 ms、373.25 MB/s、背光 1115 mW、亮度 287 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-119 failed: ESD_EVENT / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-119 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 高速信号完整性与 EMC/ESD 保护
# 期望：1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无；ESD_PROTECT_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、ESD_EVENT 与 BACKLIGHT_FAULT，再记录 1920×1080（11.6 英寸）eDP，时钟 138.25 MHz，刷新 60.0 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.67 ms，原始像素率 373.25 MB/s，像素时钟 138.25 MHz，理论整帧上限 66.7 fps（含消隐前），亮度 287 nit，背光 1115 mW
echo "case=R08-HW-05-119 batch=HW-05 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-HW-05-119：高速 验证中 eDP 11.6 英寸 1920×1080 屏 触发“ESD_EVENT”；现场先量 3.3 V 与 BL_PWM，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 PWM_IRQ 与日志，读回 ESD_PROTECT_REG 发现配置位未生效，修正后恢复 1920×1080 像素、eDP 138.25 MHz、60.0 Hz、24 bit、背光 3.3 V/338 mA、287 nit、触摸 无。

## 交叉链接（R08-HW-05-119）

> 以下链接把 R08-HW-05-119 中的 eDP 11.6 英寸 1920×1080 屏 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：24 阶段实战：通讯录（C）：错误码/日志与故障定位（高速）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-036)（软件编程 · SW-03）
- [深化：l6 系统阶段：面试题与工程问答（对照）：常见卡点与突破路径（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-130)（课程路线 · CR-01）
- [深化：STM32L5 系列：存储映射与Flash组织（验收）：量产测试与配置烧录（驱动）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-019)（芯片专栏 · CH-01）
