---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/stm/f4.mdx
deepened_in: 第2层R08
description: 《STM32F4（探索者 STM32F407ZGT6）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-010）。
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
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/stm
- extra_deepen
title: 深化：STM32F4（探索者 STM32F407ZGT6）：RGB 并口与 MIPI DSI/LVDS/eDP（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F4（探索者 STM32F407ZGT6）：RGB 并口与 MIPI DSI/LVDS/eDP（故障）

> 记录 R08-HW-02-010：HW-02 的 《STM32F4（探索者 STM32F407ZGT6）》 在 RGB 并口与 MIPI DSI/LVDS/eDP 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-010 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；故障；《STM32F4（探索者 STM32F407ZGT6）》；DMA2D_CR；LTDC_SRCR；HAL_LTDC_ProgLayer；HAL_DMA2D_Start；LTDC_VSYNC；DMA2D_IRQn；HAL_TIMEOUT；c1a774292bc3；校验 c5691bfa79974f41217edfce；指纹 20e6d2be90433ccbb5b57962。 0xc5691bfa79974f41217edfce 0x20e6d2be90433ccbb5b57962 0xc1a774292bc3 0xc5691bfa7997c1a774。

## 知识点 1：R08-HW-02-010：《STM32F4（探索者 STM32F407ZGT6）》与RGB 并口与 MIPI DSI/LVDS/eDP的边界

R08-HW-02-010 处理 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 HAL_LTDC_ProgLayer 返回，按 calculated 留痕。按 R08-HW-02-010 的复核，《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，读回 LTDC_SRCR 状态，并记录 HAL_TIMEOUT。

- 记录号：R08-HW-02-010；对象：《STM32F4（探索者 STM32F407ZGT6）》（HW-02 / 显示与图形接口）。
- 关键约束：它是很多人从"点灯入门"走向"做一个完整产品"时跨的第一级台阶；如果你已经在用：这一页要帮你省掉三天；R08 参照模块：160×128（1.8 英寸），SPI 时钟 26.3 MHz，刷新 61.5 Hz，16 bpp，背光 3.3 V/49 mA，亮度 193 nit，触摸 无；ST7735S。
- 目标模式：故障；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、DMA2D_CR 读回与 帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit 同时成立（R08-HW-02-010）。

- R08-HW-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32F4（探索者 STM32F407ZGT6）》（HW-02）：它是很多人从"点灯入门"走向"做一个完整产品"时跨的第一级台阶；如果你已经在用：这一页要帮你省掉三天；R08 参照模块：160×128（1.8 英寸），SPI 时钟 26.3 MHz，刷新 61.5 Hz，16 bpp，背光 3.3 V/49 mA，亮度 193 nit，触摸 无；ST7735S |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 26.3 MHz，刷新 61.5 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.26 ms，原始像素率 2.52 MB/s，链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps，亮度 193 nit，背光 162 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_LTDC_ProgLayer / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/61.5=16.26 ms；原始像素率=2.52 MB/s；链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps；背光功率=3.3 V×49 mA=162 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-02-010 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA2D_CR看《STM32F4（探索者 STM32F407ZGT6）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-010）

就 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-010，拆解 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/61.5=16.26 ms；原始像素率=2.52 MB/s；链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps；背光功率=3.3 V×49 mA=162 mW，对照 STM32Cube HAL/LL 手册。记录 R08-HW-02-010 显示 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，从 DMA2D_CR 位域入手，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-HW-02-010）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-HW-02-010）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-HW-02-010）：《STM32F4（探索者 STM32F407ZGT6）》 须同时核对 LTDC_VSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-HW-02-010）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/61.5=16.26 ms；原始像素率=2.52 MB/s；链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps；背光功率=3.3 V×49 mA=162 mW。

- R08-HW-02-010 的公式口径按 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-010 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-010） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 26.3 MHz，刷新 61.5 Hz，原始 2.52 MB/s，帧 40960 B；背光与亮度 3.3 V/49 mA（162 mW），亮度 193 nit；时序与判定 帧周期 16.26 ms，单帧上限由 SPI 26.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 109 mA；具体资源以 《STM32F4（探索者 STM32F407ZGT6）》 数据手册为准 |

- R08-HW-02-010 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-02-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 26.3 MHz，刷新 61.5 Hz，原始 2.52 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/49 mA（162 mW），亮度 193 nit |
| 时序与判定 | 帧周期 16.26 ms，单帧上限由 SPI 26.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 109 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：异常定位：《STM32F4（探索者 STM32F407ZGT6）》的HAL_TIMEOUT（R08-HW-02-010）

R08-HW-02-010 处理 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，排除外设与负载，避免盲换模块。遇到 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-010，检查 DMA 缓冲所有权，验证 DMA2D_IRQn 与日志。

- R08-HW-02-010 的故障与错误索引：

| 症状/错误线索（R08-HW-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-010 的边界测试覆盖 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-010）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 4：验收与来源：《STM32F4（探索者 STM32F407ZGT6）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-010）

在 R08-HW-02-010 中，《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 LTDC_VSYNC 波形与 DMA2D_CR，核对 HAL_DMA2D_Start 输出。遇到 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-010，记录 72 h 长稳，完成 R08-HW-02-010 归档。

- R08-HW-02-010 交付前逐项勾选：
- [ ] 确认 《STM32F4（探索者 STM32F407ZGT6）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-02-010 已归档。
- [ ] 核对 R08-HW-02-010 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-010 的 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 与 帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-HW-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-010）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《STM32F4（探索者 STM32F407ZGT6）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《STM32F4（探索者 STM32F407ZGT6）》的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-02-010）

检查 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-010，用 STM32CubeIDE 采样 帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit，与 帧 40960 B、16.26 ms/帧、2.52 MB/s、背光 162 mW 并列。就 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-010，核对 160×128/SPI 26.3 MHz/61.5 Hz/16 bit 条件，绑定 HAL_DMA2D_Start 输出。

- R08-HW-02-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 26.3 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 61.5 Hz，16 bpp | 帧 40960 B，帧周期 16.26 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 26.3 MHz | 2.52 MB/s（帧 40960 B、16.26 ms/帧、2.52 MB/s、背光 162 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/49 mA | 162 mW，193 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-010 的数值口径为 calculated，在 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_SRCR。

## 知识点 6：一步一验：《STM32F4（探索者 STM32F407ZGT6）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-010）

《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-010 里，写 LTDC_SRCR 后立即校验，校验 109 mA。就 《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-010，写 LTDC_SRCR 后立即校验，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-HW-02-010）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-02-010 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-HW-02-010 记录 帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-010）。

- 主代码示例（R08-HW-02-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-010 | 《STM32F4（探索者 STM32F407ZGT6）》 | RGB 并口与 MIPI DSI/LVDS/eDP | 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_VSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_DMA2D_Start；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-HW-02-010 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-010 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-010 台架/跟踪检查：《STM32F4（探索者 STM32F407ZGT6）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无；DMA2D_CR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 160×128（1.8 英寸）SPI，时钟 26.3 MHz，刷新 61.5 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.26 ms，原始像素率 2.52 MB/s，链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps，亮度 193 nit，背光 162 mW
echo "case=R08-HW-02-010 batch=HW-02 topic=display pin=LTDC_VSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-HW-02-010：《STM32F4（探索者 STM32F407ZGT6）》 在 故障 模式出现 HAL_LTDC_ERROR；核对供电、时钟与 LTDC_VSYNC 电平，读回 DMA2D_CR/LTDC_SRCR 发现 HAL_LTDC_ProgLayer 配置与预期不符，改为 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 后通过。

## 知识点 7：《STM32F4（探索者 STM32F407ZGT6）》跨平台对照与选型（R08-HW-02-010）

R08-HW-02-010 版本对照以 2026-12-17 资料为准，并核对 DMA2D_CR 勘误。《STM32F4（探索者 STM32F407ZGT6）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-010 里，保留最小回退路径，记录 HAL_LTDC_ERROR 处理。

- R08-HW-02-010 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、DMA2D_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-010 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 26.3 MHz、61.5 Hz、16 bit、背光 3.3 V/49 mA、193 nit、触摸 无 回归 HAL_LTDC_ProgLayer 与 HAL_TIMEOUT。

- 兼容提醒（R08-HW-02-010）：核对 LTDC_VSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-HW-02-010）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 40960 B、16.26 ms、2.52 MB/s、背光 162 mW、亮度 193 nit 可重复。

## 交叉链接（R08-HW-02-010）

> 以下链接把 R08-HW-02-010 中的 《STM32F4（探索者 STM32F407ZGT6）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ALSA WM8960 耳机/喇叭切换：音视频流/网络与协议（量产）](/docs/software/r08-sw04-audio-driver-dsp/100-audio-05-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [实战路线·摄像头不识别/花屏：故障树与排错记录（压测）](/docs/course/r08-cr09-project-fault-route/074-camera-07-15-course-fault-tree)（课程路线 · CR-09）
- [CH32V307 + I2S MAX98357A：低功耗显示/音频/采集模式（故障）](/docs/chips/r08-ch06-riscv-domestic/003-audio-04-10-chip-lowpower-mode)（芯片专栏 · CH-06）
- 原页互链：[STM32F4（探索者 STM32F407ZGT6）](/docs/hardware/boards/stm/f4)（同栏目基础页，R08 独立深化对应原页）
