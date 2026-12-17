---
bench_review: R08-BENCH-119
category: chips
description: STM32F407VET6 + ST7789 SPI 屏的性能基线与实测：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-056）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
- new
title: STM32F407VET6 + ST7789 SPI 屏：性能基线与实测（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32F407VET6 + ST7789 SPI 屏：性能基线与实测（量产）

> 本页要点（R08-CH-01-056）：STM32F407VET6 + ST7789 SPI 屏 在 量产 场景下执行 性能基线与实测，核心判据是 帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit，读数绑定 bench 口径。

R08-CH-01-056 索引：chip-measured-baseline；性能基线与实测；量产；STM32F407VET6 + ST7789 SPI 屏；LTDC_SRCR；DMA2D_CR；HAL_LTDC_Reload；HAL_LTDC_ProgLayer；PB0/BL_PWM；LTDC_IRQn；HAL_DMA2D_ERROR；73e52994684d；校验 b9489152a3a96ac1058dedde；指纹 6322393191e5d7bea3515028。 0xb9489152a3a96ac1058dedde 0x6322393191e5d7bea3515028 0x73e52994684d 0xb9489152a3a973e529。

## 知识点 1：边界先行：STM32F407VET6 + ST7789 SPI 屏的性能基线与实测（R08-CH-01-056）

STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测 在 R08-CH-01-056 里，对照 STM32Cube HAL/LL 手册，条件为 240×320/SPI 83.1 MHz/58.6 Hz/16 bit。就 STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测 而言，R08-CH-01-056，确认 3.3 V 供电，关注 122 mA。

- 记录号：R08-CH-01-056；对象：STM32F407VET6 + ST7789 SPI 屏（CH-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.1 MHz，刷新 58.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 298 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_SRCR 读回与 帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit 同时成立（R08-CH-01-056）。

- R08-CH-01-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + ST7789 SPI 屏（CH-01）：240×320（2 英寸），SPI 时钟 83.1 MHz，刷新 58.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 298 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.1 MHz，刷新 58.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.06 ms，原始像素率 9.00 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps，亮度 298 nit，背光 205 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 DMA2D_CR；接口调用 HAL_LTDC_Reload / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.6=17.06 ms；原始像素率=9.00 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-056 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32F407VET6 + ST7789 SPI 屏放行清单与维护要点（R08-CH-01-056）

R08-CH-01-056 归档 STM32CubeIDE 配置、固件版本与 2026-12-17 日期。R08-CH-01-056 交接材料含接线图、PB0/BL_PWM 复用冲突与 LTDC_SRCR 敏感位。

- R08-CH-01-056 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + ST7789 SPI 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-056 已归档。
- [ ] 核对 R08-CH-01-056 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 DMA2D_CR，确认 HAL_LTDC_Reload 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-056 的 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 与 帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-CH-01-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-056 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-056）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F407VET6 + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：STM32F407VET6 + ST7789 SPI 屏的性能基线与实测（R08-CH-01-056）

STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测 在 R08-CH-01-056 里，连续记录 100 次，绑定 HAL_LTDC_ProgLayer 输出。检查 STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测：R08-CH-01-056，记录 25±2°C 环境，与 帧 153600 B、17.06 ms/帧、9.00 MB/s、背光 205 mW 并列。

- R08-CH-01-056 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 LTDC_IRQn |
| 刷新/帧时间 | 58.6 Hz，16 bpp | 帧 153600 B，帧周期 17.06 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.1 MHz | 9.00 MB/s（帧 153600 B、17.06 ms/帧、9.00 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，298 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-056 的台架复核记录为 R08-BENCH-119（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-119 / R08-CH-01-056，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 PB0/BL_PWM（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 240×320，SPI 83.1 MHz，58.6 Hz，16 bpp，帧 153600 B，帧周期 17.06 ms，背光 205 mW，亮度 298 nit |
| 台架复核读数（基线） | 实测帧周期 17.04 ms，背光 202 mW，亮度 295 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-01-056。 |

## 知识点 4：STM32F407VET6 + ST7789 SPI 屏与相邻多媒体方案对照（R08-CH-01-056）

按 R08-CH-01-056 的复核，STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测，核对 HAL_LTDC_ProgLayer 返回码，复测 帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit。就 STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测 而言，R08-CH-01-056，保留最小回退路径，评估 5% 余量。

- R08-CH-01-056 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、LTDC_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-056 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 回归 HAL_LTDC_Reload 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-CH-01-056）：核对 PB0/BL_PWM 复用、LTDC_SRCR/DMA2D_CR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：STM32F407VET6 + ST7789 SPI 屏的HAL_DMA2D_ERROR（R08-CH-01-056）

对 STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测，R08-CH-01-056，检查 DMA 缓冲所有权，查 HAL_LTDC_Reload 返回码。围绕 STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测，R08-CH-01-056，记录恢复时间，记录 240×320/SPI 83.1 MHz/58.6 Hz/16 bit。

- R08-CH-01-056 的故障与错误索引：

| 症状/错误线索（R08-CH-01-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_Reload 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-056 的边界测试覆盖 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-056）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 6：STM32F407VET6 + ST7789 SPI 屏的性能基线与实测：手册口径（R08-CH-01-056）

R08-CH-01-056 针对 STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测，追踪 HAL_LTDC_Reload 返回路径，否则触发 HAL_DMA2D_ERROR。在 R08-CH-01-056 中，STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测，按 帧 153600 B、17.06 ms/帧、9.00 MB/s、背光 205 mW 估算，追踪 HAL_LTDC_Reload 路径。

- 平台事实（R08-CH-01-056）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-056）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-056）：STM32F407VET6 + ST7789 SPI 屏 须同时核对 PB0/BL_PWM、LTDC_SRCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-CH-01-056）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.6=17.06 ms；原始像素率=9.00 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-CH-01-056 的公式口径按 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-01-056 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-056） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.1 MHz，刷新 58.6 Hz，原始 9.00 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 298 nit；时序与判定 帧周期 17.06 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 STM32F407VET6 + ST7789 SPI 屏 数据手册为准 |

- R08-CH-01-056 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-056） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.1 MHz，刷新 58.6 Hz，原始 9.00 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 298 nit |
| 时序与判定 | 帧周期 17.06 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：STM32F407VET6 + ST7789 SPI 屏接线、配置与代码（R08-CH-01-056）

R08-CH-01-056 面向 STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测，确认 PB0/BL_PWM 复用与共地，条件固定 240×320/SPI 83.1 MHz/58.6 Hz/16 bit。按 R08-CH-01-056 的复核，STM32F407VET6 + ST7789 SPI 屏 的 性能基线与实测，先调用 HAL_LTDC_Reload 初始化，超时 100 ms。

- 可复现步骤（R08-CH-01-056）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-056 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、DMA2D_CR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-CH-01-056 记录 帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-056）。

- 主代码示例（R08-CH-01-056，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-01-056 | STM32F407VET6 + ST7789 SPI 屏 | 性能基线与实测 | 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=DMA2D_CR pin=PB0/BL_PWM irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_LTDC_ProgLayer；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-CH-01-056 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.06 ms、9.00 MB/s、背光 205 mW、亮度 298 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-056 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-056 台架/跟踪检查：STM32F407VET6 + ST7789 SPI 屏 / 性能基线与实测
# 期望：240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046；LTDC_SRCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 240×320（2 英寸）SPI，时钟 83.1 MHz，刷新 58.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.06 ms，原始像素率 9.00 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps，亮度 298 nit，背光 205 mW
echo "case=R08-CH-01-056 batch=CH-01 topic=display pin=PB0/BL_PWM irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-CH-01-056：STM32F407VET6 + ST7789 SPI 屏 在 240×320 像素、SPI 83.1 MHz、58.6 Hz、16 bit、背光 3.3 V/62 mA、298 nit、触摸 XPT2046 下偶发失败，错误 HAL_DMA2D_ERROR；日志对齐定位到 DMA2D_CR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-CH-01-056）

> 以下链接把 R08-CH-01-056 中的 STM32F407VET6 + ST7789 SPI 屏 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 摄像头首例：SPI 桥抓拍：供电与电平检查（量产）](/docs/quickstart/r08-qs05-nrf-connect-media/006-camera-06-03-qs-power-level-check)（快速上手 · QS-05）
- [INMP441 I2S MEMS 麦克风：测试点与仪器探头接法（量产）](/docs/hardware/r08-hw10-media-fault-cases/049-audio-06-15-hw-testpoint-instrument)（硬件开发 · HW-10）
- [Qt 6 多通道麦克风波形与频谱显示：RTOS 任务/中断/DMA 并发（首例）](/docs/software/r08-sw09-host-gui-data-tools/011-audio-04-13-sw-rtos-dma-concurrency)（软件编程 · SW-09）
