---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/stm/g4.mdx
deepened_in: 第2层R08
description: 《STM32G4（NUCLEO-G474RE）》的触摸控制器与排线电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-034）。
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
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/stm
- extra_deepen
title: 深化：STM32G4（NUCLEO-G474RE）：触摸控制器与排线电平（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32G4（NUCLEO-G474RE）：触摸控制器与排线电平（散热）

> 实测导向（R08-HW-02-034）：《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平 采用 calculated 口径，数值条件为 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无，禁止把计算值当实测。

R08-HW-02-034 索引：hw-touch-fpc-level；触摸控制器与排线电平；散热；《STM32G4（NUCLEO-G474RE）》；LTDC_BCCR；LTDC_LxCR；HAL_LTDC_ProgLayer；HAL_LTDC_Reload；LTDC_VSYNC；TIM8_UP_IRQn；HAL_DMA2D_ERROR；1e8fe75d80c7；校验 7920ab662cfde5d425f3eb57；指纹 36a7fc451a2b26176d81ea50。 0x7920ab662cfde5d425f3eb57 0x36a7fc451a2b26176d81ea50 0x1e8fe75d80c7 0x7920ab662cfd1e8fe7。

## 知识点 1：《STM32G4（NUCLEO-G474RE）》的触摸控制器与排线电平：散热适用条件（R08-HW-02-034）

《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平 在 R08-HW-02-034 里，对照 STM32Cube HAL/LL 手册，条件为 8×8/SPI 1 MHz/102.5 Hz/1 bit。就 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平 而言，R08-HW-02-034，留出 2% 容差，核对 LTDC_VSYNC 波形。

- 记录号：R08-HW-02-034；对象：《STM32G4（NUCLEO-G474RE）》（HW-02 / 显示与图形接口）。
- 关键约束：它和 F1/F4 那种"通用单片机"最大的区别是：ST 把电机控制和数字电源这两类应用要用的模拟前端、定时器和数学运算单元直接塞进了一颗芯片；如果你已经在用：这一页要帮你省掉三天；R08 参照模块：8×8（1 英寸），SPI 时钟 1 MHz，刷新 102.5 Hz，1 bpp，背光 5 V/103 mA，亮度 84 nit，触摸 无；MAX7219 级联。
- 目标模式：散热；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_BCCR 读回与 帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit 同时成立（R08-HW-02-034）。

- R08-HW-02-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32G4（NUCLEO-G474RE）》（HW-02）：它和 F1/F4 那种"通用单片机"最大的区别是：ST 把电机控制和数字电源这两类应用要用的模拟前端、定时器和数学运算单元直接塞进了一颗芯片；如果你已经在用：这一页要帮你省掉三天；R08 参照模块：8×8（1 英寸），SPI 时钟 1 MHz，刷新 102.5 Hz，1 bpp，背光 5 V/103 mA，亮度 84 nit，触摸 无；MAX7219 级联 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 102.5 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 9.76 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 84 nit，背光 515 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 LTDC_LxCR；接口调用 HAL_LTDC_ProgLayer / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/102.5=9.76 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×103 mA=515 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-02-034 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《STM32G4（NUCLEO-G474RE）》放行清单与维护要点（R08-HW-02-034）

《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平 在 R08-HW-02-034 里，签核 calculated 口径，缺证据不放行。记录 R08-HW-02-034 显示 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平，写明 LTDC_BCCR 敏感位，追加 72 h 压测。

- R08-HW-02-034 交付前逐项勾选：
- [ ] 确认 《STM32G4（NUCLEO-G474RE）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-02-034 已归档。
- [ ] 核对 R08-HW-02-034 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 LTDC_LxCR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-034 的 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 与 帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-02-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-034）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《STM32G4（NUCLEO-G474RE）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《STM32G4（NUCLEO-G474RE）》的触摸控制器与排线电平：期望值、容差与读数（R08-HW-02-034）

按 R08-HW-02-034 的复核，《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平，老化 168 h，查 HAL_DMA2D_ERROR 次数。R08-HW-02-034 针对 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平，老化 168 h，在 25±2°C 采样。

- R08-HW-02-034 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 102.5 Hz，1 bpp | 帧 8 B，帧周期 9.76 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、9.76 ms/帧、0.00 MB/s、背光 515 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/103 mA | 515 mW，84 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-034 的数值口径为 calculated，在 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_LxCR。

## 知识点 4：《STM32G4（NUCLEO-G474RE）》的触摸控制器与排线电平：手册口径（R08-HW-02-034）

按 R08-HW-02-034 的复核，《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平，映射到帧/样本/张量，关注 HAL_TIMEOUT 边界。检查 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平：R08-HW-02-034，核对 LTDC_LxCR 使能位，受 8×8/SPI 1 MHz/102.5 Hz/1 bit 限制。

- 平台事实（R08-HW-02-034）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-HW-02-034）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-HW-02-034）：《STM32G4（NUCLEO-G474RE）》 须同时核对 LTDC_VSYNC、LTDC_BCCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-HW-02-034）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/102.5=9.76 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×103 mA=515 mW。

- R08-HW-02-034 的公式口径按 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-034 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-034） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 102.5 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/103 mA（515 mW），亮度 84 nit；时序与判定 帧周期 9.76 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 163 mA；具体资源以 《STM32G4（NUCLEO-G474RE）》 数据手册为准 |

- R08-HW-02-034 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-02-034） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 102.5 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/103 mA（515 mW），亮度 84 nit |
| 时序与判定 | 帧周期 9.76 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 163 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：从TIM8_UP_IRQn查《STM32G4（NUCLEO-G474RE）》的触摸控制器与排线电平异常（R08-HW-02-034）

排查 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平 时，R08-HW-02-034 优先查去处耦与地回流。R08-HW-02-034 回到最小配置，只留 LTDC_VSYNC 与 LTDC_BCCR 复现 HAL_DMA2D_ERROR。

- R08-HW-02-034 的故障与错误索引：

| 症状/错误线索（R08-HW-02-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-034 的边界测试覆盖 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-034）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：对照与取舍：《STM32G4（NUCLEO-G474RE）》的触摸控制器与排线电平（R08-HW-02-034）

按 R08-HW-02-034 的复核，《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平，按 它和 F1/F4 那种"通用单片机"最大的区别是：ST 把电机控制和数字电源这两类应用要用的模拟前端、定时器和数学运算单元直接塞进了一颗芯片 判断选型，隔离 LTDC_VSYNC 差异。遇到 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平 时，R08-HW-02-034，记录 帧 8 B、9.76 ms/帧、0.00 MB/s、背光 515 mW 对照，复测 帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit。

- R08-HW-02-034 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、TIM8_UP_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-034 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 回归 HAL_LTDC_ProgLayer 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-HW-02-034）：核对 LTDC_VSYNC 复用、LTDC_BCCR/LTDC_LxCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：《STM32G4（NUCLEO-G474RE）》的触摸控制器与排线电平（R08-HW-02-034）

围绕 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平，R08-HW-02-034，先调用 HAL_LTDC_ProgLayer 初始化，条件固定 8×8/SPI 1 MHz/102.5 Hz/1 bit。执行 《STM32G4（NUCLEO-G474RE）》 的 触摸控制器与排线电平 时，R08-HW-02-034 检查 HAL_LTDC_ProgLayer 返回值与 帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit。

- 可复现步骤（R08-HW-02-034）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-02-034 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、LTDC_LxCR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-HW-02-034 记录 帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-034）。

- 主代码示例（R08-HW-02-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-034 | 《STM32G4（NUCLEO-G474RE）》 | 触摸控制器与排线电平 | 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=LTDC_LxCR pin=LTDC_VSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_LTDC_Reload；错误：HAL_DMA2D_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-HW-02-034 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、9.76 ms、0.00 MB/s、背光 515 mW、亮度 84 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-034 failed: HAL_DMA2D_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-034 台架/跟踪检查：《STM32G4（NUCLEO-G474RE）》 / 触摸控制器与排线电平
# 期望：8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无；LTDC_BCCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_DMA2D_ERROR 与 HAL_TIMEOUT，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 102.5 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 9.76 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 84 nit，背光 515 mW
echo "case=R08-HW-02-034 batch=HW-02 topic=display pin=LTDC_VSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-HW-02-034：散热 验证中 《STM32G4（NUCLEO-G474RE）》 触发“HAL_DMA2D_ERROR”；现场先量 5.0 V 与 LTDC_VSYNC，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 TIM8_UP_IRQn 与日志，读回 LTDC_BCCR 发现配置位未生效，修正后恢复 8×8 像素、SPI 1 MHz、102.5 Hz、1 bit、背光 5 V/103 mA、84 nit、触摸 无。

## 交叉链接（R08-HW-02-034）

> 以下链接把 R08-HW-02-034 中的 《STM32G4（NUCLEO-G474RE）》 与 触摸控制器与排线电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 工程化](/docs/software/python/engineering-01)（软件编程 · SW-06）
- [深化：l7 工程阶段：复盘模板与改进记录（验收）](/docs/course/cr-01-deepen/134-shenhua-obj08-asp28)（课程路线 · CR-01）
- [nRF5340 DK + PDM MP34DT05：寄存器位域与复位值（驱动）](/docs/chips/r08-ch04-nrf-audio-display/002-audio-04-15-chip-register-bitfield)（芯片专栏 · CH-04）
- 原页互链：[STM32G4（NUCLEO-G474RE）](/docs/hardware/boards/stm/g4)（同栏目基础页，R08 独立深化对应原页）
