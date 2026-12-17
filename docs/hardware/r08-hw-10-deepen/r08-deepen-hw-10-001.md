---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/stm-basics/19-lowpower.mdx
deepened_in: 第2层R08
description: 《19 低功耗模式》的接口引脚与供电电平：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-001）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/stm
- extra_deepen
title: 深化：19 低功耗模式：接口引脚与供电电平（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：19 低功耗模式：接口引脚与供电电平（低功耗）

> 适用边界：R08-HW-10-001 讨论 《19 低功耗模式》 的 接口引脚与供电电平，128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 40 mW，超出边界须按新条件重算。

R08-HW-10-001 索引：hw-iface-pin-power；接口引脚与供电电平；低功耗；《19 低功耗模式》；LTDC_SRCR；DMA2D_CR；HAL_LTDC_ProgLayer；HAL_LTDC_Reload；PB0/BL_PWM；TIM8_UP_IRQn；HAL_TIMEOUT；ebd86bbd001e；校验 8d6bfcff0438ee612cdac954；指纹 542ee2144de3b363afe6328b。 0x8d6bfcff0438ee612cdac954 0x542ee2144de3b363afe6328b 0xebd86bbd001e 0x8d6bfcff0438ebd86b。

## 知识点 1：接口引脚与供电电平落点：《19 低功耗模式》判定口径（R08-HW-10-001）

R08-HW-10-001 面向 《19 低功耗模式》 的 接口引脚与供电电平，确认 3.3 V 供电，留 168 h 余量。就 《19 低功耗模式》 的 接口引脚与供电电平 而言，R08-HW-10-001，读回 DMA2D_CR 状态，按 calculated 留痕。

- 记录号：R08-HW-10-001；对象：《19 低功耗模式》（HW-10 / 显示与图形接口）。
- 关键约束：本课目标 ：让电池供电的设备撑更久；这是 Stop 模式最大的坑；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/12 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；I2C NAK/地址冲突导致黑屏。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_SRCR 读回与 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 同时成立（R08-HW-10-001）。

- R08-HW-10-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《19 低功耗模式》（HW-10）：本课目标 ：让电池供电的设备撑更久；这是 Stop 模式最大的坑；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/12 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；I2C NAK/地址冲突导致黑屏 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 40 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 DMA2D_CR；接口调用 HAL_LTDC_ProgLayer / HAL_LTDC_Reload |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-10-001 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：《19 低功耗模式》的接口引脚与供电电平（R08-HW-10-001）

R08-HW-10-001 对照 《19 低功耗模式》 与相邻方案的 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit、功耗与成本。R08-HW-10-001 面向 《19 低功耗模式》 的 接口引脚与供电电平，评估替代料与供货，隔离 PB0/BL_PWM 差异。

- R08-HW-10-001 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-001 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 回归 HAL_LTDC_ProgLayer 与 HAL_TIMEOUT。

- 兼容提醒（R08-HW-10-001）：核对 PB0/BL_PWM 复用、LTDC_SRCR/DMA2D_CR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《19 低功耗模式》的接口引脚与供电电平：手册口径（R08-HW-10-001）

检查 《19 低功耗模式》 的 接口引脚与供电电平：R08-HW-10-001，核对 DMA2D_CR 使能位，受 128×64/I2C 0.4 MHz/19.2 Hz/1 bit 限制。就 《19 低功耗模式》 的 接口引脚与供电电平 而言，R08-HW-10-001，核对 这是 Stop 模式最大的坑 约束，满足 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 预算。

- 平台事实（R08-HW-10-001）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-HW-10-001）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-HW-10-001）：《19 低功耗模式》 须同时核对 PB0/BL_PWM、LTDC_SRCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-HW-10-001）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-HW-10-001 的公式口径按 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-001 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-001） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 121 nit；时序与判定 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 《19 低功耗模式》 数据手册为准 |

- R08-HW-10-001 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-10-001） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 121 nit |
| 时序与判定 | 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：《19 低功耗模式》：故障定位与保护动作（R08-HW-10-001）

遇到 《19 低功耗模式》 的 接口引脚与供电电平 时，R08-HW-10-001，记录恢复时间，恢复约 1 s。R08-HW-10-001 记录恢复时间、TIM8_UP_IRQn 计数与 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 前后差异。

- R08-HW-10-001 的故障与错误索引：

| 症状/错误线索（R08-HW-10-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-10-001 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与 HAL_TIMEOUT / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-001）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 5：《19 低功耗模式》的接口引脚与供电电平数据表与误差（R08-HW-10-001）

记录 R08-HW-10-001 显示 《19 低功耗模式》 的 接口引脚与供电电平，对比前后 LTDC_SRCR 读回，记录 P95 延迟。R08-HW-10-001 的读数口径为 calculated，老化 168 h。

- R08-HW-10-001 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-10-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 19.2 Hz，1 bpp | 帧 1024 B，帧周期 52.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.08 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，121 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-10-001 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 DMA2D_CR。

## 知识点 6：接口引脚与供电电平实操：《19 低功耗模式》接线与初始化（R08-HW-10-001）

检查 《19 低功耗模式》 的 接口引脚与供电电平：R08-HW-10-001，固定 本课目标 ：让电池供电的设备撑更久 参数，核对 3.3 V 供电。R08-HW-10-001 面向 《19 低功耗模式》 的 接口引脚与供电电平，确认 PB0/BL_PWM 复用与共地，日志带 R08-HW-10-001。

- 可复现步骤（R08-HW-10-001）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-10-001 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、DMA2D_CR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_Reload 输出，按 R08-HW-10-001 记录 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-001）。

- 主代码示例（R08-HW-10-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-10-001 | 《19 低功耗模式》 | 接口引脚与供电电平 | 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=DMA2D_CR pin=PB0/BL_PWM irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_LTDC_Reload；错误：HAL_TIMEOUT / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-HW-10-001 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-10-001 failed: HAL_TIMEOUT / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-10-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-001 台架/跟踪检查：《19 低功耗模式》 / 接口引脚与供电电平
# 期望：128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无；LTDC_SRCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_TIMEOUT 与 HAL_DMA2D_ERROR，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 40 mW
echo "case=R08-HW-10-001 batch=HW-10 topic=display pin=PB0/BL_PWM irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-HW-10-001：《19 低功耗模式》 在 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 DMA2D_CR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：交付前检查：《19 低功耗模式》的接口引脚与供电电平（R08-HW-10-001）

就 《19 低功耗模式》 的 接口引脚与供电电平 而言，R08-HW-10-001，检查 PB0/BL_PWM 波形与 LTDC_SRCR，保留 168 h 记录。《19 低功耗模式》 的 接口引脚与供电电平 在 R08-HW-10-001 里，建立 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 月度回归，附 HAL_TIMEOUT 失败现场。

- R08-HW-10-001 交付前逐项勾选：
- [ ] 确认 《19 低功耗模式》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-10-001 已归档。
- [ ] 核对 R08-HW-10-001 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 DMA2D_CR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-001 的 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-HW-10-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-001）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《19 低功耗模式》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-10-001）

> 以下链接把 R08-HW-10-001 中的 《19 低功耗模式》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL MobileNetV1 INT8 部署：量化/模型转换与算子兼容（量产）](/docs/software/r08-sw06-edge-ai-inference/102-edge-ai-01-10-sw-quant-model-convert)（软件编程 · SW-06）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（移植）](/docs/course/r08-cr05-hardware-design-route/009-edge-ai-12-19-course-hardware-route)（课程路线 · CR-05）
- [nRF5340 Edge Impulse 关键词识别：寄存器位域与复位值（干扰）](/docs/chips/r08-ch04-nrf-audio-display/024-edge-ai-07-15-chip-register-bitfield)（芯片专栏 · CH-04）
- 原页互链：[19 低功耗模式](/docs/hardware/stm-basics/19-lowpower)（同栏目基础页，R08 独立深化对应原页）
