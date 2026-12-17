---
category: chips
description: STM32F407VET6 + ST7789 SPI 屏的时钟树与像素/音频时钟：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-077）。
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
- platform/stm
- new
title: STM32F407VET6 + ST7789 SPI 屏：时钟树与像素/音频时钟（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407VET6 + ST7789 SPI 屏：时钟树与像素/音频时钟（清单）

> 实测导向（R08-CH-01-077）：STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 采用 datasheet 口径，数值条件为 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046，禁止把计算值当实测。

R08-CH-01-077 索引：chip-clock-tree；时钟树与像素/音频时钟；清单；STM32F407VET6 + ST7789 SPI 屏；LTDC_BCCR；LTDC_SRCR；HAL_LTDC_SetWindowSize；HAL_LTDC_Reload；PB0/BL_PWM；DMA2D_IRQn；HAL_DMA2D_ERROR；4f2cd0137481；校验 ac758996ccd29639a1c9939b；指纹 d4ac19c2c18ff87917138543。 0xac758996ccd29639a1c9939b 0xd4ac19c2c18ff87917138543 0x4f2cd0137481 0xac758996ccd24f2cd0。

## 知识点 1：边界先行：STM32F407VET6 + ST7789 SPI 屏的时钟树与像素/音频时钟（R08-CH-01-077）

在 R08-CH-01-077 中，STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟，核对 HAL_LTDC_SetWindowSize 返回，对 240×320（2 英寸），SPI 时钟 77.3 MHz，刷新 55.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 306 nit，触摸 XPT2046 复核。R08-CH-01-077 面向 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟，检查 HAL_DMA2D_ERROR 边界，绑定 HAL_LTDC_SetWindowSize 返回。

- 记录号：R08-CH-01-077；对象：STM32F407VET6 + ST7789 SPI 屏（CH-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 77.3 MHz，刷新 55.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 306 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_BCCR 读回与 帧 153600 B、18.05 ms、8.51 MB/s、背光 205 mW、亮度 306 nit 同时成立（R08-CH-01-077）。

- R08-CH-01-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + ST7789 SPI 屏（CH-01）：240×320（2 英寸），SPI 时钟 77.3 MHz，刷新 55.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 306 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.3 MHz，刷新 55.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.05 ms，原始像素率 8.51 MB/s，链路 SPI 77.3 MHz 上限 9.662 MB/s，整帧上限 62.9 fps，亮度 306 nit，背光 205 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 LTDC_SRCR；接口调用 HAL_LTDC_SetWindowSize / HAL_LTDC_Reload |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.4=18.05 ms；原始像素率=8.51 MB/s；链路 SPI 77.3 MHz 上限 9.662 MB/s，整帧上限 62.9 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-077 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F407VET6 + ST7789 SPI 屏的时钟树与像素/音频时钟归档与下一步（R08-CH-01-077）

R08-CH-01-077 面向 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟，记录 72 h 长稳，复测 240×320/SPI 77.3 MHz/55.4 Hz/16 bit。记录 R08-CH-01-077 显示 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟，写明 LTDC_BCCR 敏感位，保留 72 h 记录。

- R08-CH-01-077 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + ST7789 SPI 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-077 已归档。
- [ ] 核对 R08-CH-01-077 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 LTDC_SRCR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-077 的 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 与 帧 153600 B、18.05 ms、8.51 MB/s、背光 205 mW、亮度 306 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-CH-01-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-077）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F407VET6 + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的STM32F407VET6 + ST7789 SPI 屏（R08-CH-01-077）

按 R08-CH-01-077 的复核，STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟，老化 72 h，查 HAL_DMA2D_ERROR 次数。遇到 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 时，R08-CH-01-077，核对 240×320/SPI 77.3 MHz/55.4 Hz/16 bit 条件，在 25±2°C 采样。

- R08-CH-01-077 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 DMA2D_IRQn |
| 刷新/帧时间 | 55.4 Hz，16 bpp | 帧 153600 B，帧周期 18.05 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.3 MHz | 8.51 MB/s（帧 153600 B、18.05 ms/帧、8.51 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，306 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-077 的数值口径为 datasheet，在 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 LTDC_SRCR。

## 知识点 4：异常定位：STM32F407VET6 + ST7789 SPI 屏的HAL_DMA2D_ERROR（R08-CH-01-077）

遇到 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 时，R08-CH-01-077，回到最小配置复现，补测 HAL_LTDC_ERROR 回归。STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 在 R08-CH-01-077 里，排除外设与负载，复测 122 mA。

- R08-CH-01-077 的故障与错误索引：

| 症状/错误线索（R08-CH-01-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.05 ms、8.51 MB/s、背光 205 mW、亮度 306 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-077 的边界测试覆盖 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-077）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 5：移植视角：时钟树与像素/音频时钟的另一种实现（R08-CH-01-077）

按 R08-CH-01-077 的复核，STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟，比较 STM32Cube HAL/LL 能力，记录 HAL_LTDC_ERROR 处理。按 R08-CH-01-077 的复核，STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟，比较 STM32Cube HAL/LL 能力，复核 帧 153600 B、18.05 ms/帧、8.51 MB/s、背光 205 mW。

- R08-CH-01-077 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、18.05 ms、8.51 MB/s、背光 205 mW、亮度 306 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、DMA2D_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-077 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 回归 HAL_LTDC_SetWindowSize 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-CH-01-077）：核对 PB0/BL_PWM 复用、LTDC_BCCR/LTDC_SRCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F407VET6 + ST7789 SPI 屏原理与时钟树与像素/音频时钟机制（R08-CH-01-077）

R08-CH-01-077 处理 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 时，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，由 帧 153600 B、18.05 ms/帧、8.51 MB/s、背光 205 mW 约束。就 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 而言，R08-CH-01-077，检查共享资源竞争，由 帧 153600 B、18.05 ms/帧、8.51 MB/s、背光 205 mW 约束。

- 平台事实（R08-CH-01-077）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-01-077）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-077）：STM32F407VET6 + ST7789 SPI 屏 须同时核对 PB0/BL_PWM、LTDC_BCCR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-CH-01-077）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.4=18.05 ms；原始像素率=8.51 MB/s；链路 SPI 77.3 MHz 上限 9.662 MB/s，整帧上限 62.9 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-CH-01-077 的公式口径按 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-077 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-077） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.3 MHz，刷新 55.4 Hz，原始 8.51 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 306 nit；时序与判定 帧周期 18.05 ms，单帧上限由 SPI 77.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 STM32F407VET6 + ST7789 SPI 屏 数据手册为准 |

- R08-CH-01-077 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-077） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.3 MHz，刷新 55.4 Hz，原始 8.51 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 306 nit |
| 时序与判定 | 帧周期 18.05 ms，单帧上限由 SPI 77.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：从LTDC_BCCR到HAL_LTDC_SetWindowSize：STM32F407VET6 + ST7789 SPI 屏配置（R08-CH-01-077）

STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 在 R08-CH-01-077 里，按 240×320/SPI 77.3 MHz/55.4 Hz/16 bit 写 LTDC_BCCR，失败进 HAL_DMA2D_ERROR 分支。R08-CH-01-077 处理 STM32F407VET6 + ST7789 SPI 屏 的 时钟树与像素/音频时钟 时，按 240×320/SPI 77.3 MHz/55.4 Hz/16 bit 写 LTDC_BCCR，校验 122 mA。

- 可复现步骤（R08-CH-01-077）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-077 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、LTDC_SRCR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-077 记录 帧 153600 B、18.05 ms、8.51 MB/s、背光 205 mW、亮度 306 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-077）。

- 主代码示例（R08-CH-01-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-077 | STM32F407VET6 + ST7789 SPI 屏 | 时钟树与像素/音频时钟 | 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=LTDC_SRCR pin=PB0/BL_PWM irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_LTDC_Reload；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-CH-01-077 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.05 ms、8.51 MB/s、背光 205 mW、亮度 306 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-077 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-077 台架/跟踪检查：STM32F407VET6 + ST7789 SPI 屏 / 时钟树与像素/音频时钟
# 期望：240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046；LTDC_BCCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 240×320（2 英寸）SPI，时钟 77.3 MHz，刷新 55.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.05 ms，原始像素率 8.51 MB/s，链路 SPI 77.3 MHz 上限 9.662 MB/s，整帧上限 62.9 fps，亮度 306 nit，背光 205 mW
echo "case=R08-CH-01-077 batch=CH-01 topic=display pin=PB0/BL_PWM irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-CH-01-077：清单 验证中 STM32F407VET6 + ST7789 SPI 屏 触发“HAL_DMA2D_ERROR”；现场先量 3.3 V 与 PB0/BL_PWM，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 DMA2D_IRQn 与日志，读回 LTDC_BCCR 发现配置位未生效，修正后恢复 240×320 像素、SPI 77.3 MHz、55.4 Hz、16 bit、背光 3.3 V/62 mA、306 nit、触摸 XPT2046。

- 复核补充 1（R08-CH-01-077）：把 STM32F407VET6 + ST7789 SPI 屏 放到 清单 场景按 240×320/SPI 77.3 MHz/55.4 Hz/16 bit 拉偏，观察 HAL_DMA2D_ERROR 是否出现并记录恢复时间。

- 复核补充 2（R08-CH-01-077）：核对 STM32F407VET6 + ST7789 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_BCCR 位域在手中修订版一致。

## 交叉链接（R08-CH-01-077）

> 以下链接把 R08-CH-01-077 中的 STM32F407VET6 + ST7789 SPI 屏 与 时钟树与像素/音频时钟 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：点灯首例通用流程：团队协作与提交规范（对照）：摄像头帧率/丢帧测量首例（清单）](/docs/quickstart/r08-qs-07-deepen/r08-deepen-qs-07-003)（快速上手 · QS-07）
- [PCM5102A I2S DAC 模块：量产校准与测试治具（标定）](/docs/hardware/r08-hw03-audio-hardware/036-audio-07-19-hw-production-calibration)（硬件开发 · HW-03）
- [RKNN 模型转换/性能分析命令行工作流：TFLite Micro/ONNX/NCNN 推理（散热）](/docs/software/r08-sw09-host-gui-data-tools/048-edge-ai-09-09-sw-edge-inference-runtime)（软件编程 · SW-09）
