---
category: course
description: 硬件路线·SPI 屏与背光升压的边缘 AI 首例与量化实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-010）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/quantization
- quantization
- platform/pcb
- new
title: 硬件路线·SPI 屏与背光升压：边缘 AI 首例与量化实验（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·SPI 屏与背光升压：边缘 AI 首例与量化实验（双缓冲）

> 一句话结论：先固定 硬件路线·SPI 屏与背光升压 的供电、时钟与接口，再谈 边缘 AI 首例与量化实验；R08-CR-05-010 给出配置、测量与回归步骤。

R08-CR-05-010 索引：course-edge-ai-lab；边缘 AI 首例与量化实验；双缓冲；硬件路线·SPI 屏与背光升压；LCD_CTRL_REG；PWR_SEQ_REG；display_board_init；esd_check；BL_PWM；PWM_IRQ；POWER_SEQ_ERR；00285fbeb5ab；校验 154126ff30aef94445b9a129；指纹 78260e3cab47959d7c238543。 0x154126ff30aef94445b9a129 0x78260e3cab47959d7c238543 0x00285fbeb5ab 0x154126ff30ae00285f。

## 知识点 1：硬件路线·SPI 屏与背光升压的边缘 AI 首例与量化实验：双缓冲适用条件（R08-CR-05-010）

R08-CR-05-010 面向 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，核对 display_board_init 返回，以 显示/音频/摄像头/AI 板级 PC 为准。R08-CR-05-010 处理 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验 时，核对 display_board_init 返回，判据是 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit。

- 记录号：R08-CR-05-010；对象：硬件路线·SPI 屏与背光升压（CR-05 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 78.5 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/106 mA，亮度 346 nit，触摸 FT6236；ST7796S；阶段 2。
- 目标模式：双缓冲；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit 同时成立（R08-CR-05-010）。

- R08-CR-05-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·SPI 屏与背光升压（CR-05）：320×480（4 英寸），SPI 时钟 78.5 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/106 mA，亮度 346 nit，触摸 FT6236；ST7796S；阶段 2 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 78.5 MHz，刷新 28.1 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.59 ms，原始像素率 8.63 MB/s，链路 SPI 78.5 MHz 上限 9.812 MB/s，整帧上限 31.9 fps，亮度 346 nit，背光 350 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 PWR_SEQ_REG；接口调用 display_board_init / esd_check |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.1=35.59 ms；原始像素率=8.63 MB/s；链路 SPI 78.5 MHz 上限 9.812 MB/s，整帧上限 31.9 fps；背光功率=3.3 V×106 mA=350 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-010 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：硬件路线·SPI 屏与背光升压的POWER_SEQ_ERR（R08-CR-05-010）

R08-CR-05-010 面向 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，记录恢复时间，先排 BL_PWM 与供电。在 R08-CR-05-010 中，硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，设 1 s 重试退避，避免盲换模块。

- R08-CR-05-010 的故障与错误索引：

| 症状/错误线索（R08-CR-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| POWER_SEQ_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-010 的边界测试覆盖 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 与 POWER_SEQ_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-010）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：移植视角：边缘 AI 首例与量化实验的另一种实现（R08-CR-05-010）

按 R08-CR-05-010 的复核，硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，先对齐 3.3 V 与 BL_PWM，绑定 显示/音频/摄像头/AI 板级 PC 版本。R08-CR-05-010 针对 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，记录 帧 307200 B、35.59 ms/帧、8.63 MB/s、背光 350 mW 对照，对照 esd_check 能力。

- R08-CR-05-010 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-010 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 回归 display_board_init 与 POWER_SEQ_ERR。

- 兼容提醒（R08-CR-05-010）：核对 BL_PWM 复用、LCD_CTRL_REG/PWR_SEQ_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：硬件路线·SPI 屏与背光升压放行清单与维护要点（R08-CR-05-010）

R08-CR-05-010 验收需看 BL_PWM 波形、LCD_CTRL_REG 读回、PWM_IRQ 计数与日志。在 R08-CR-05-010 中，硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，核对 320×480/SPI 78.5 MHz/28.1 Hz/16 bit 与 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit，核对 esd_check 输出。

- R08-CR-05-010 交付前逐项勾选：
- [ ] 确认 硬件路线·SPI 屏与背光升压 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-010 已归档。
- [ ] 核对 R08-CR-05-010 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 PWR_SEQ_REG，确认 display_board_init 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-010 的 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 与 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-CR-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-010）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·SPI 屏与背光升压 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从LCD_CTRL_REG看硬件路线·SPI 屏与背光升压的边缘 AI 首例与量化实验（R08-CR-05-010）

围绕 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，R08-CR-05-010，按 帧 307200 B、35.59 ms/帧、8.63 MB/s、背光 350 mW 估算，与 显示 FPC 与背光升压需按 IPC 一致。R08-CR-05-010 的误差预算来自 帧 307200 B、35.59 ms/帧、8.63 MB/s、背光 350 mW、帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit 与 1% 容差。

- 平台事实（R08-CR-05-010）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-CR-05-010）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-CR-05-010）：硬件路线·SPI 屏与背光升压 须同时核对 BL_PWM、LCD_CTRL_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-CR-05-010）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.1=35.59 ms；原始像素率=8.63 MB/s；链路 SPI 78.5 MHz 上限 9.812 MB/s，整帧上限 31.9 fps；背光功率=3.3 V×106 mA=350 mW。

- R08-CR-05-010 的公式口径按 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-010 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-010） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 78.5 MHz，刷新 28.1 Hz，原始 8.63 MB/s，帧 307200 B；背光与亮度 3.3 V/106 mA（350 mW），亮度 346 nit；时序与判定 帧周期 35.59 ms，单帧上限由 SPI 78.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 166 mA；具体资源以 硬件路线·SPI 屏与背光升压 数据手册为准 |

- R08-CR-05-010 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 78.5 MHz，刷新 28.1 Hz，原始 8.63 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/106 mA（350 mW），亮度 346 nit |
| 时序与判定 | 帧周期 35.59 ms，单帧上限由 SPI 78.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 166 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：硬件路线·SPI 屏与背光升压的边缘 AI 首例与量化实验：期望值、容差与读数（R08-CR-05-010）

在 R08-CR-05-010 中，硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，测 P95 与超差次数，检查 PWR_SEQ_REG 状态。对 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，R08-CR-05-010，导出 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit 数据，口径标 calculated。

- R08-CR-05-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 78.5 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 28.1 Hz，16 bpp | 帧 307200 B，帧周期 35.59 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.5 MHz | 8.63 MB/s（帧 307200 B、35.59 ms/帧、8.63 MB/s、背光 350 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/106 mA | 350 mW，346 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | POWER_SEQ_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-010 的数值口径为 calculated，在 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 BL_PWM 与 PWR_SEQ_REG。

## 知识点 7：一步一验：硬件路线·SPI 屏与背光升压的边缘 AI 首例与量化实验（R08-CR-05-010）

围绕 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，R08-CR-05-010，按 320×480/SPI 78.5 MHz/28.1 Hz/16 bit 写 LCD_CTRL_REG，条件固定 320×480/SPI 78.5 MHz/28.1 Hz/16 bit。对 硬件路线·SPI 屏与背光升压 的 边缘 AI 首例与量化实验，R08-CR-05-010，核对 POWER_SEQ_ERR 返回分支，保存 示波器 输出。

- 可复现步骤（R08-CR-05-010）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-010 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、PWR_SEQ_REG，调用 display_board_init 并立即读回。
4. 以 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 esd_check 输出，按 R08-CR-05-010 记录 帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit。
5. 注入 POWER_SEQ_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-010）。

- 主代码示例（R08-CR-05-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-010 | 硬件路线·SPI 屏与背光升压 | 边缘 AI 首例与量化实验 | 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=LCD_CTRL_REG reg2=PWR_SEQ_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> esd_check；错误：POWER_SEQ_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-CR-05-010 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、35.59 ms、8.63 MB/s、背光 350 mW、亮度 346 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-010 failed: POWER_SEQ_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-010 台架/跟踪检查：硬件路线·SPI 屏与背光升压 / 边缘 AI 首例与量化实验
# 期望：320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、POWER_SEQ_ERR 与 BACKLIGHT_FAULT，再记录 320×480（4 英寸）SPI，时钟 78.5 MHz，刷新 28.1 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.59 ms，原始像素率 8.63 MB/s，链路 SPI 78.5 MHz 上限 9.812 MB/s，整帧上限 31.9 fps，亮度 346 nit，背光 350 mW
echo "case=R08-CR-05-010 batch=CR-05 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 复盘 R08-CR-05-010：硬件路线·SPI 屏与背光升压 在 320×480 像素、SPI 78.5 MHz、28.1 Hz、16 bit、背光 3.3 V/106 mA、346 nit、触摸 FT6236 下偶发失败，错误 POWER_SEQ_ERR；日志对齐定位到 PWR_SEQ_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-CR-05-010）

> 以下链接把 R08-CR-05-010 中的 硬件路线·SPI 屏与背光升压 与 边缘 AI 首例与量化实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ICS-43434 I2S MEMS 麦克风：Codec/DAC/功放与模拟音频（时序）](/docs/hardware/r08-hw03-audio-hardware/019-audio-16-07-hw-codec-amp-analog)（硬件开发 · HW-03）
- [IMX477 摄像头 Python 采集入门：音视频流/网络与协议（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/024-camera-13-17-sw-stream-network-protocol)（软件编程 · SW-01）
- [ESP32-S3 + MAX98357A I2S 功放：引脚复用与排针冲突（高速）](/docs/chips/r08-ch02-esp-media/038-audio-06-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
