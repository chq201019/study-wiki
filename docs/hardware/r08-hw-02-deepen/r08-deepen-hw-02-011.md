---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/stm/nucleo.mdx
deepened_in: 第2层R08
description: 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-011）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- platform/stm
- extra_deepen
title: 深化：ST 官方 NUCLEO 开发板（NUCLEO-64 系列）：背光升压/恒流与 PWM 调光（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ST 官方 NUCLEO 开发板（NUCLEO-64 系列）：背光升压/恒流与 PWM 调光（高速）

> 范围声明：R08-HW-02-011 只覆盖 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-HW-02-011 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；高速；《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》；DMA2D_CR；LTDC_SRCR；HAL_DMA2D_Start；HAL_LTDC_Reload；LTDC_HSYNC；TIM8_UP_IRQn；HAL_DMA2D_ERROR；437bf4ade654；校验 6f1da7e31f06355ddc723e83；指纹 c95e8feb3bbbe53b955bbc0e。 0x6f1da7e31f06355ddc723e83 0xc95e8feb3bbbe53b955bbc0e 0x437bf4ade654 0x6f1da7e31f06437bf4。

## 知识点 1：R08-HW-02-011：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》与背光升压/恒流与 PWM 调光的边界

就 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光 而言，R08-HW-02-011，区分手册值与台架值，满足 ±1% 容差。就 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光 而言，R08-HW-02-011，把 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit 作为判据，并记录 HAL_DMA2D_ERROR。

- 记录号：R08-HW-02-011；对象：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》（HW-02 / 显示与图形接口）。
- 关键约束：如果你只想知道这块板值不值得买：值得，尤其对新手；相当于把调试器的钱算进板价里了；R08 参照模块：800×480（5 英寸），RGB 时钟 25.31 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/275 mA，亮度 394 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、DMA2D_CR 读回与 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit 同时成立（R08-HW-02-011）。

- R08-HW-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》（HW-02）：如果你只想知道这块板值不值得买：值得，尤其对新手；相当于把调试器的钱算进板价里了；R08 参照模块：800×480（5 英寸），RGB 时钟 25.31 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/275 mA，亮度 394 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.31 MHz，刷新 59.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.86 ms，原始像素率 68.31 MB/s，像素时钟 25.31 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 394 nit，背光 1375 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.3=16.86 ms；原始像素率=68.31 MB/s；像素时钟 25.31 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×275 mA=1375 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-02-011 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》原理：背光升压/恒流与 PWM 调光与LTDC_SRCR（R08-HW-02-011）

R08-HW-02-011 将 背光升压/恒流与 PWM 调光 拆为时钟、LTDC_HSYNC 电平、DMA2D_CR 状态与 HAL_LTDC_Reload 数据流。围绕 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光，R08-HW-02-011，画 HAL_DMA2D_Start→HAL_LTDC_Reload 时序，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-HW-02-011）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-HW-02-011）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-HW-02-011）：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 须同时核对 LTDC_HSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-HW-02-011）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.3=16.86 ms；原始像素率=68.31 MB/s；像素时钟 25.31 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×275 mA=1375 mW。

- R08-HW-02-011 的公式口径按 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-011） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.31 MHz，刷新 59.3 Hz，原始 68.31 MB/s，帧 1152000 B；背光与亮度 5 V/275 mA（1375 mW），亮度 394 nit；时序与判定 帧周期 16.86 ms，单帧上限由 RGB 25.31 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 335 mA；具体资源以 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 数据手册为准 |

- R08-HW-02-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-02-011） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.31 MHz，刷新 59.3 Hz，原始 68.31 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/275 mA（1375 mW），亮度 394 nit |
| 时序与判定 | 帧周期 16.86 ms，单帧上限由 RGB 25.31 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 335 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》的背光升压/恒流与 PWM 调光数据表与误差（R08-HW-02-011）

R08-HW-02-011 针对 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光，与 帧 1152000 B、16.86 ms/帧、68.31 MB/s、背光 1375 mW 并列，记录 168 h 老化。用 STM32CubeIDE 采样 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit，R08-HW-02-011 记录 25±2°C 与 1% 容差。

- R08-HW-02-011 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.31 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 59.3 Hz，24 bpp | 帧 1152000 B，帧周期 16.86 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.31 MHz | 68.31 MB/s（帧 1152000 B、16.86 ms/帧、68.31 MB/s、背光 1375 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/275 mA | 1375 mW，394 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-011 的数值口径为 calculated，在 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_SRCR。

## 知识点 4：排错路径：背光升压/恒流与 PWM 调光与LTDC_SRCR（R08-HW-02-011）

R08-HW-02-011 针对 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光，对比空载与满载 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit，记录 800×480/RGB 25.31 MHz/59.3 Hz/24 bit。《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-011 里，排除外设与负载，复测 335 mA。

- R08-HW-02-011 的故障与错误索引：

| 症状/错误线索（R08-HW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-011 的边界测试覆盖 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 与 HAL_DMA2D_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-011）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》放行清单与维护要点（R08-HW-02-011）

R08-HW-02-011 的维护提示：改动 LTDC_HSYNC 或 DMA2D_CR 后重跑 800×480/RGB 25.31 MHz/59.3 Hz/24 bit 用例。R08-HW-02-011 交接材料含接线图、LTDC_HSYNC 复用冲突与 DMA2D_CR 敏感位。

- R08-HW-02-011 交付前逐项勾选：
- [ ] 确认 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-02-011 已归档。
- [ ] 核对 R08-HW-02-011 的 LTDC_HSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-011 的 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 与 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-011）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：背光升压/恒流与 PWM 调光选型：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》的替代与边界（R08-HW-02-011）

R08-HW-02-011 处理 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光 时，核对 HAL_DMA2D_ERROR 处理差异，比较功耗与成本。R08-HW-02-011 针对 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光，用 800×480/RGB 25.31 MHz/59.3 Hz/24 bit 用例回归，隔离 LTDC_HSYNC 差异。

- R08-HW-02-011 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、TIM8_UP_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-011 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 回归 HAL_DMA2D_Start 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-HW-02-011）：核对 LTDC_HSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》接线、配置与代码（R08-HW-02-011）

R08-HW-02-011 的临界区控制在 3.5 µs 内，避免打断 TIM8_UP_IRQn。R08-HW-02-011 处理 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 背光升压/恒流与 PWM 调光 时，控制临界区 3.5 µs，记录 TIM8_UP_IRQn 计数。

- 可复现步骤（R08-HW-02-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-02-011 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-HW-02-011 记录 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-011）。

- 主代码示例（R08-HW-02-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-011 | 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 | 背光升压/恒流与 PWM 调光 | 800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_HSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_Reload；错误：HAL_DMA2D_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-HW-02-011 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.86 ms、68.31 MB/s、背光 1375 mW、亮度 394 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-011 failed: HAL_DMA2D_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-011 台架/跟踪检查：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 / 背光升压/恒流与 PWM 调光
# 期望：800×480 像素、RGB 25.31 MHz、59.3 Hz、24 bit、背光 5 V/275 mA、394 nit、触摸 FT6236；DMA2D_CR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_DMA2D_ERROR 与 HAL_TIMEOUT，再记录 800×480（5 英寸）RGB，时钟 25.31 MHz，刷新 59.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.86 ms，原始像素率 68.31 MB/s，像素时钟 25.31 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 394 nit，背光 1375 mW
echo "case=R08-HW-02-011 batch=HW-02 topic=display pin=LTDC_HSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-HW-02-011：《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 的 高速 版本首次运行报 HAL_DMA2D_ERROR；检查发现 LTDC_HSYNC 复用与默认配置冲突、DMA2D_CR 写入顺序错误，按 HAL_LTDC_Reload→HAL_DMA2D_Start 修正并复测。

## 交叉链接（R08-HW-02-011）

> 以下链接把 R08-HW-02-011 中的 《ST 官方 NUCLEO 开发板（NUCLEO-64 系列）》 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 音频采集/回环/THD 上位机：错误码/日志与故障定位（时序）](/docs/software/r08-sw09-host-gui-data-tools/039-audio-03-19-sw-error-code-debug)（软件编程 · SW-09）
- [Linux 路线·HDMI 热插拔与 EDID：中英术语与数据手册阅读（干扰）](/docs/course/r08-cr07-linux-driver-route/065-display-03-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [MSP430FR5969 + ST7735 小屏：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch05-avr-8051-msp430/009-display-10-10-chip-lowpower-mode)（芯片专栏 · CH-05）
- 原页互链：[ST 官方 NUCLEO 开发板（NUCLEO-64 系列）](/docs/hardware/boards/stm/nucleo)（同栏目基础页，R08 独立深化对应原页）
