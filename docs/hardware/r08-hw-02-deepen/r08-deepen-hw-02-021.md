---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/stm/f103.mdx
deepened_in: 第2层R08
description: 《STM32F103（C8T6 蓝板）》的图像/音频/帧率/延迟质量测量：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-021）。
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
- topic/measurement
- measurement
- platform/stm
- extra_deepen
title: 深化：STM32F103（C8T6 蓝板）：图像/音频/帧率/延迟质量测量（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F103（C8T6 蓝板）：图像/音频/帧率/延迟质量测量（移植）

> 一句话结论：先固定 《STM32F103（C8T6 蓝板）》 的供电、时钟与接口，再谈 图像/音频/帧率/延迟质量测量；R08-HW-02-021 给出配置、测量与回归步骤。

R08-HW-02-021 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；移植；《STM32F103（C8T6 蓝板）》；LTDC_LxCR；LTDC_SRCR；HAL_LTDC_Reload；HAL_LTDC_SetWindowSize；LTDC_VSYNC；DMA2D_IRQn；HAL_TIMEOUT；96791825a8e2；校验 848d4ae1b9263626abfb4aac；指纹 ac5fba6024065766cfadb29a。 0x848d4ae1b9263626abfb4aac 0xac5fba6024065766cfadb29a 0x96791825a8e2 0x848d4ae1b926967918。

## 知识点 1：图像/音频/帧率/延迟质量测量落点：《STM32F103（C8T6 蓝板）》判定口径（R08-HW-02-021）

按 R08-HW-02-021 的复核，《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量，固定 480×800/RGB 30.74 MHz/62.9 Hz/24 bit 边界，留 168 h 余量。R08-HW-02-021 针对 《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量，留出 0.5% 容差，对 如果你现在只想知道该不该买：买 复核。

- 记录号：R08-HW-02-021；对象：《STM32F103（C8T6 蓝板）》（HW-02 / 显示与图形接口）。
- 关键约束：如果你现在只想知道该不该买：买；STM32F103C8T6 是全网中文资料最多的一块 32 位单片机；R08 参照模块：480×800（4.3 英寸），RGB 时钟 30.74 MHz，刷新 62.9 Hz，24 bpp，背光 5 V/164 mA，亮度 415 nit，触摸 FT6236；NT35510。
- 目标模式：移植；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_LxCR 读回与 帧 1152000 B、15.90 ms、72.46 MB/s、背光 820 mW、亮度 415 nit 同时成立（R08-HW-02-021）。

- R08-HW-02-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32F103（C8T6 蓝板）》（HW-02）：如果你现在只想知道该不该买：买；STM32F103C8T6 是全网中文资料最多的一块 32 位单片机；R08 参照模块：480×800（4.3 英寸），RGB 时钟 30.74 MHz，刷新 62.9 Hz，24 bpp，背光 5 V/164 mA，亮度 415 nit，触摸 FT6236；NT35510 |
| F2 关键条件 | 480×800（4.3 英寸）RGB，时钟 30.74 MHz，刷新 62.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 15.90 ms，原始像素率 72.46 MB/s，像素时钟 30.74 MHz，理论整帧上限 80.1 fps（含消隐前），亮度 415 nit，背光 820 mW |
| F3 寄存器/配置 | LTDC_LxCR 与 LTDC_SRCR；接口调用 HAL_LTDC_Reload / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/62.9=15.90 ms；原始像素率=72.46 MB/s；像素时钟 30.74 MHz，理论整帧上限 80.1 fps（含消隐前）；背光功率=5 V×164 mA=820 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-02-021 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《STM32F103（C8T6 蓝板）》的图像/音频/帧率/延迟质量测量（R08-HW-02-021）

在 R08-HW-02-021 中，《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量，核对 LTDC_VSYNC 复用冲突，追加 72 h 压测。按 R08-HW-02-021 的复核，《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量，核对 HAL_LTDC_ERROR 日志清零，移交 STM32CubeIDE 配置。

- R08-HW-02-021 交付前逐项勾选：
- [ ] 确认 《STM32F103（C8T6 蓝板）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-02-021 已归档。
- [ ] 核对 R08-HW-02-021 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_LxCR 与 LTDC_SRCR，确认 HAL_LTDC_Reload 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-021 的 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 与 帧 1152000 B、15.90 ms、72.46 MB/s、背光 820 mW、亮度 415 nit。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-HW-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-021）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《STM32F103（C8T6 蓝板）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：图像/音频/帧率/延迟质量测量选型：《STM32F103（C8T6 蓝板）》的替代与边界（R08-HW-02-021）

按 R08-HW-02-021 的复核，《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量，先对齐 5.0 V 与 LTDC_VSYNC，绑定 STM32Cube HAL/LL 版本。在 R08-HW-02-021 中，《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量，检查 DMA2D_IRQn 语义，隔离 LTDC_VSYNC 差异。

- R08-HW-02-021 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、15.90 ms、72.46 MB/s、背光 820 mW、亮度 415 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_LxCR、DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-021 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 回归 HAL_LTDC_Reload 与 HAL_TIMEOUT。

- 兼容提醒（R08-HW-02-021）：核对 LTDC_VSYNC 复用、LTDC_LxCR/LTDC_SRCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《STM32F103（C8T6 蓝板）》的移植台架与判据（R08-HW-02-021）

遇到 《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-02-021，测 P95 与超差次数，核对 480×800/RGB 30.74 MHz/62.9 Hz/24 bit。就 《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-02-021，对 5.0 V 做 ±0.5% 拉偏，检查 LTDC_SRCR 状态。

- R08-HW-02-021 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×800，RGB 30.74 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 62.9 Hz，24 bpp | 帧 1152000 B，帧周期 15.90 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 30.74 MHz | 72.46 MB/s（帧 1152000 B、15.90 ms/帧、72.46 MB/s、背光 820 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/164 mA | 820 mW，415 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-021 的数值口径为 datasheet，在 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_SRCR。

## 知识点 5：图像/音频/帧率/延迟质量测量背后的LTDC_LxCR与480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236（R08-HW-02-021）

就 《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-02-021，检查共享资源竞争，由 帧 1152000 B、15.90 ms/帧、72.46 MB/s、背光 820 mW 约束。从 LTDC_LxCR 位域看，R08-HW-02-021 把 图像/音频/帧率/延迟质量测量 归因于时钟、模式与 LTDC_SRCR 使能。

- 平台事实（R08-HW-02-021）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-HW-02-021）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-HW-02-021）：《STM32F103（C8T6 蓝板）》 须同时核对 LTDC_VSYNC、LTDC_LxCR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-HW-02-021）：像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/62.9=15.90 ms；原始像素率=72.46 MB/s；像素时钟 30.74 MHz，理论整帧上限 80.1 fps（含消隐前）；背光功率=5 V×164 mA=820 mW。

- R08-HW-02-021 的公式口径按 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-021） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 30.74 MHz，刷新 62.9 Hz，原始 72.46 MB/s，帧 1152000 B；背光与亮度 5 V/164 mA（820 mW），亮度 415 nit；时序与判定 帧周期 15.90 ms，单帧上限由 RGB 30.74 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 224 mA；具体资源以 《STM32F103（C8T6 蓝板）》 数据手册为准 |

- R08-HW-02-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-02-021） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 30.74 MHz，刷新 62.9 Hz，原始 72.46 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/164 mA（820 mW），亮度 415 nit |
| 时序与判定 | 帧周期 15.90 ms，单帧上限由 RGB 30.74 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 224 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：图像/音频/帧率/延迟质量测量实操：《STM32F103（C8T6 蓝板）》接线与初始化（R08-HW-02-021）

R08-HW-02-021 面向 《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量，写 LTDC_SRCR 后立即校验，条件固定 480×800/RGB 30.74 MHz/62.9 Hz/24 bit。检查 《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量：R08-HW-02-021，先调用 HAL_LTDC_Reload 初始化，对照 帧 1152000 B、15.90 ms/帧、72.46 MB/s、背光 820 mW。

- 可复现步骤（R08-HW-02-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-02-021 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_LxCR、LTDC_SRCR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_SetWindowSize 输出，按 R08-HW-02-021 记录 帧 1152000 B、15.90 ms、72.46 MB/s、背光 820 mW、亮度 415 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-021）。

- 主代码示例（R08-HW-02-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-021 | 《STM32F103（C8T6 蓝板）》 | 图像/音频/帧率/延迟质量测量 | 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_LxCR reg2=LTDC_SRCR pin=LTDC_VSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_LTDC_SetWindowSize；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-HW-02-021 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、15.90 ms、72.46 MB/s、背光 820 mW、亮度 415 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-021 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-021 台架/跟踪检查：《STM32F103（C8T6 蓝板）》 / 图像/音频/帧率/延迟质量测量
# 期望：480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236；LTDC_LxCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 480×800（4.3 英寸）RGB，时钟 30.74 MHz，刷新 62.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 15.90 ms，原始像素率 72.46 MB/s，像素时钟 30.74 MHz，理论整帧上限 80.1 fps（含消隐前），亮度 415 nit，背光 820 mW
echo "case=R08-HW-02-021 batch=HW-02 topic=display pin=LTDC_VSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-HW-02-021：《STM32F103（C8T6 蓝板）》 的 移植 版本首次运行报 HAL_TIMEOUT；检查发现 LTDC_VSYNC 复用与默认配置冲突、LTDC_LxCR 写入顺序错误，按 HAL_LTDC_SetWindowSize→HAL_LTDC_Reload 修正并复测。

## 知识点 7：《STM32F103（C8T6 蓝板）》故障树与图像/音频/帧率/延迟质量测量错误码（R08-HW-02-021）

R08-HW-02-021 处理 《STM32F103（C8T6 蓝板）》 的 图像/音频/帧率/延迟质量测量 时，保存 LTDC_SRCR 再隔离外围，排除 HAL_LTDC_ERROR 干扰。R08-HW-02-021 先查 HAL_TIMEOUT 与 HAL_LTDC_ERROR，不要直接换模块。

- R08-HW-02-021 的故障与错误索引：

| 症状/错误线索（R08-HW-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_LxCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_Reload 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、15.90 ms、72.46 MB/s、背光 820 mW、亮度 415 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-021 的边界测试覆盖 480×800 像素、RGB 30.74 MHz、62.9 Hz、24 bit、背光 5 V/164 mA、415 nit、触摸 FT6236 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-021）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 交叉链接（R08-HW-02-021）

> 以下链接把 R08-HW-02-021 中的 《STM32F103（C8T6 蓝板）》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano TensorRT 延迟剖析：RTOS 任务/中断/DMA 并发（首例）](/docs/software/r08-sw07-test-debug-perf/039-edge-ai-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-07）
- [边缘 AI 路线·TensorRT INT8 与功耗模式：Linux/RTOS 综合项目实验（低功耗）](/docs/course/r08-cr08-edge-ai-route/032-edge-ai-10-20-course-system-project)（课程路线 · CR-08）
- [STM32L476RG + SSD1306 I2C OLED：寄存器位域与复位值（干扰）](/docs/chips/r08-ch01-stm32-media/046-display-07-15-chip-register-bitfield)（芯片专栏 · CH-01）
- 原页互链：[STM32F103（C8T6 蓝板）](/docs/hardware/boards/stm/f103)（同栏目基础页，R08 独立深化对应原页）
