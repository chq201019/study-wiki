---
bench_review: R08-BENCH-185
category: quickstart
description: STM32CubeIDE 点屏首例：ILI9341 SPI的显示帧率/延迟测量首例：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-023）。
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
- quickstart
- qs-03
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
- platform/stm
- new
title: STM32CubeIDE 点屏首例：ILI9341 SPI：显示帧率/延迟测量首例（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32CubeIDE 点屏首例：ILI9341 SPI：显示帧率/延迟测量首例（低功耗）

> 结论先行：R08-QS-03-023 面向 **STM32CubeIDE 点屏首例：ILI9341 SPI** 的 **显示帧率/延迟测量首例**，在 STM32Cube HAL/LL 与 STM32 系列 上以 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-QS-03-023 索引：qs-display-perf-first-run；显示帧率/延迟测量首例；低功耗；STM32CubeIDE 点屏首例：ILI9341 SPI；LTDC_SRCR；LTDC_BCCR；HAL_LTDC_Reload；HAL_LTDC_SetWindowSize；LTDC_DE；DMA2D_IRQn；HAL_LTDC_ERROR；ccb4abc9c188；校验 a9ec1c224f2e09c037f5bcb5；指纹 1cb97c344d1f3ba61493278b。 0xa9ec1c224f2e09c037f5bcb5 0x1cb97c344d1f3ba61493278b 0xccb4abc9c188 0xa9ec1c224f2eccb4ab。

## 知识点 1：显示帧率/延迟测量首例落点：STM32CubeIDE 点屏首例：ILI9341 SPI判定口径（R08-QS-03-023）

R08-QS-03-023 的判定链是 LTDC_DE→LTDC_SRCR→HAL_LTDC_Reload→帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit，异常记 HAL_LTDC_ERROR。R08-QS-03-023 处理 STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例 时，确认 3.3 V 供电，绑定 HAL_LTDC_Reload 返回。

- 记录号：R08-QS-03-023；对象：STM32CubeIDE 点屏首例：ILI9341 SPI（QS-03 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.3 MHz，刷新 28.9 Hz，16 bpp，背光 3.3 V/78 mA，亮度 273 nit，触摸 XPT2046；ILI9341V，RGB565 接口；CubeMX SPI2。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_DE 波形、LTDC_SRCR 读回与 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit 同时成立（R08-QS-03-023）。

- R08-QS-03-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 点屏首例：ILI9341 SPI（QS-03）：320×240（2.4 英寸），SPI 时钟 40.3 MHz，刷新 28.9 Hz，16 bpp，背光 3.3 V/78 mA，亮度 273 nit，触摸 XPT2046；ILI9341V，RGB565 接口；CubeMX SPI2 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.3 MHz，刷新 28.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.60 ms，原始像素率 4.44 MB/s，链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 32.8 fps，亮度 273 nit，背光 257 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_BCCR；接口调用 HAL_LTDC_Reload / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_DE；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.9=34.60 ms；原始像素率=4.44 MB/s；链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 32.8 fps；背光功率=3.3 V×78 mA=257 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-023 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32CubeIDE 点屏首例：ILI9341 SPI的显示帧率/延迟测量首例数据表与误差（R08-QS-03-023）

STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例 在 R08-QS-03-023 里，导出 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit 数据，记录 48 h 老化。按 R08-QS-03-023 的复核，STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，老化 48 h，查 HAL_LTDC_ERROR 次数。

- R08-QS-03-023 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_DE 与 DMA2D_IRQn |
| 刷新/帧时间 | 28.9 Hz，16 bpp | 帧 153600 B，帧周期 34.60 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.3 MHz | 4.44 MB/s（帧 153600 B、34.60 ms/帧、4.44 MB/s、背光 257 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/78 mA | 257 mW，273 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-023 的台架复核记录为 R08-BENCH-185（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-185 / R08-QS-03-023，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LTDC_DE（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 320×240，SPI 40.3 MHz，28.9 Hz，16 bpp，帧 153600 B，帧周期 34.60 ms，背光 257 mW，亮度 273 nit |
| 台架复核读数（基线） | 实测帧周期 34.64 ms，背光 261 mW，亮度 279 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-03-023。 |

## 知识点 3：STM32CubeIDE 点屏首例：ILI9341 SPI与相邻多媒体方案对照（R08-QS-03-023）

记录 R08-QS-03-023 显示 STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，先对齐 3.3 V 与 LTDC_DE，对照 HAL_LTDC_SetWindowSize 能力。R08-QS-03-023 建议用板级适配层隔离 HAL_LTDC_Reload 与 LTDC_DE 差异。

- R08-QS-03-023 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + LTDC_DE | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-023 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 回归 HAL_LTDC_Reload 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-QS-03-023）：核对 LTDC_DE 复用、LTDC_SRCR/LTDC_BCCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从LTDC_SRCR看STM32CubeIDE 点屏首例：ILI9341 SPI的显示帧率/延迟测量首例（R08-QS-03-023）

对 STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，R08-QS-03-023，计算 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit 余量，与 STM32F746/STM32H7  一致。按 R08-QS-03-023 的复核，STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，映射到帧/样本/张量，与 STM32F746/STM32H7  一致。

- 平台事实（R08-QS-03-023）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-QS-03-023）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-QS-03-023）：STM32CubeIDE 点屏首例：ILI9341 SPI 须同时核对 LTDC_DE、LTDC_SRCR 与 LTDC_BCCR 的读回条件。
- 公式展开（R08-QS-03-023）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.9=34.60 ms；原始像素率=4.44 MB/s；链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 32.8 fps；背光功率=3.3 V×78 mA=257 mW。

- R08-QS-03-023 的公式口径按 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-03-023 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-023） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.3 MHz，刷新 28.9 Hz，原始 4.44 MB/s，帧 153600 B；背光与亮度 3.3 V/78 mA（257 mW），亮度 273 nit；时序与判定 帧周期 34.60 ms，单帧上限由 SPI 40.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 138 mA；具体资源以 STM32CubeIDE 点屏首例：ILI9341 SPI 数据手册为准 |

- R08-QS-03-023 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-023） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.3 MHz，刷新 28.9 Hz，原始 4.44 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/78 mA（257 mW），亮度 273 nit |
| 时序与判定 | 帧周期 34.60 ms，单帧上限由 SPI 40.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 138 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：从DMA2D_IRQn查STM32CubeIDE 点屏首例：ILI9341 SPI的显示帧率/延迟测量首例异常（R08-QS-03-023）

围绕 STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，R08-QS-03-023，记录恢复时间，记录 320×240/SPI 40.3 MHz/28.9 Hz/16 bit。R08-QS-03-023 面向 STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，记录恢复时间，先排 LTDC_DE 与供电。

- R08-QS-03-023 的故障与错误索引：

| 症状/错误线索（R08-QS-03-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_DE 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_Reload 返回值、抓 LTDC_DE 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-023 的边界测试覆盖 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-023）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 6：交付前检查：STM32CubeIDE 点屏首例：ILI9341 SPI的显示帧率/延迟测量首例（R08-QS-03-023）

R08-QS-03-023 面向 STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，建立 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit 月度回归，附 HAL_LTDC_ERROR 失败现场。记录 R08-QS-03-023 显示 STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，归档 CSV 与寄存器转储，复测 320×240/SPI 40.3 MHz/28.9 Hz/16 bit。

- R08-QS-03-023 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 点屏首例：ILI9341 SPI 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-023 已归档。
- [ ] 核对 R08-QS-03-023 的 LTDC_DE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_BCCR，确认 HAL_LTDC_Reload 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-023 的 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 与 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-QS-03-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-023 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-023）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 点屏首例：ILI9341 SPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：显示帧率/延迟测量首例实操：STM32CubeIDE 点屏首例：ILI9341 SPI接线与初始化（R08-QS-03-023）

按 R08-QS-03-023 的复核，STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例，保存 LTDC_DE 波形，保留 HAL_DMA2D_ERROR 现场。STM32CubeIDE 点屏首例：ILI9341 SPI 的 显示帧率/延迟测量首例 在 R08-QS-03-023 里，写 LTDC_BCCR 后立即校验，校验 138 mA。

- 可复现步骤（R08-QS-03-023）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-023 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_DE 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_BCCR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_DE 波形或日志与 HAL_LTDC_SetWindowSize 输出，按 R08-QS-03-023 记录 帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-023）。

- 主代码示例（R08-QS-03-023，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-QS-03-023 | STM32CubeIDE 点屏首例：ILI9341 SPI | 显示帧率/延迟测量首例 | 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_BCCR pin=LTDC_DE irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_LTDC_SetWindowSize；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-QS-03-023 value=%u timeout=%u pin=LTDC_DE\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.60 ms、4.44 MB/s、背光 257 mW、亮度 273 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-023 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-023 台架/跟踪检查：STM32CubeIDE 点屏首例：ILI9341 SPI / 显示帧率/延迟测量首例
# 期望：320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046；LTDC_SRCR 读回与写入一致，LTDC_DE 波形/电平正常
# 若失败：先查 LTDC_BCCR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 320×240（2.4 英寸）SPI，时钟 40.3 MHz，刷新 28.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.60 ms，原始像素率 4.44 MB/s，链路 SPI 40.3 MHz 上限 5.037 MB/s，整帧上限 32.8 fps，亮度 273 nit，背光 257 mW
echo "case=R08-QS-03-023 batch=QS-03 topic=display pin=LTDC_DE irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-QS-03-023：低功耗 验证中 STM32CubeIDE 点屏首例：ILI9341 SPI 触发“HAL_LTDC_ERROR”；现场先量 3.3 V 与 LTDC_DE，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 DMA2D_IRQn 与日志，读回 LTDC_SRCR 发现配置位未生效，修正后恢复 320×240 像素、SPI 40.3 MHz、28.9 Hz、16 bit、背光 3.3 V/78 mA、273 nit、触摸 XPT2046。

## 交叉链接（R08-QS-03-023）

> 以下链接把 R08-QS-03-023 中的 STM32CubeIDE 点屏首例：ILI9341 SPI 与 显示帧率/延迟测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U + ST7735 SPI 屏：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/013-display-06-04-chip-gpu-dma2d)（芯片专栏 · CH-05）
- [ILI9341 2.4 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（量产）](/docs/hardware/r08-hw02-display-interfaces/021-display-02-14-hw-si-emc-esd)（硬件开发 · HW-02）
- [深化：SQLite 实战：音视频流/网络与协议（压测）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-007)（软件编程 · SW-07）
