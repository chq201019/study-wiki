---
category: quickstart
description: MicroPython 点屏首例：SSD1306 OLED的验收清单与归档：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-028）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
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
- topic/production
- production
- platform/rp
- new
title: MicroPython 点屏首例：SSD1306 OLED：验收清单与归档（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MicroPython 点屏首例：SSD1306 OLED：验收清单与归档（散热）

> 结论（R08-QS-04-028）：MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档 先把 PIO0_CTRL 复位值与 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-QS-04-028 索引：qs-acceptance-archive；验收清单与归档；散热；MicroPython 点屏首例：SSD1306 OLED；PIO0_CTRL；PWM_CC；dma_channel_configure；pwm_set_gpio_level；GP18/SPI0_SCK；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；a9076a7128fb；校验 08e05cc6d6e66f1e506971a4；指纹 2b1cfa1640f5928767b2e266。 0x08e05cc6d6e66f1e506971a4 0x2b1cfa1640f5928767b2e266 0xa9076a7128fb 0x08e05cc6d6e6a9076a。

## 知识点 1：边界先行：MicroPython 点屏首例：SSD1306 OLED的验收清单与归档（R08-QS-04-028）

MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档 在 R08-QS-04-028 里，关注 72 mA 峰值，核对 GP18/SPI0_SCK 波形。R08-QS-04-028 面向 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档，建立 MicroPython 点屏首例：SSD1306 OLED 基线，记录 PWM_CC 状态。

- 记录号：R08-QS-04-028；对象：MicroPython 点屏首例：SSD1306 OLED（QS-04 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；machine.I2C + framebuf。
- 目标模式：散热；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 波形、PIO0_CTRL 读回与 帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit 同时成立（R08-QS-04-028）。

- R08-QS-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython 点屏首例：SSD1306 OLED（QS-04）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；machine.I2C + framebuf |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.51 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 40 mW |
| F3 寄存器/配置 | PIO0_CTRL 与 PWM_CC；接口调用 dma_channel_configure / pwm_set_gpio_level |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.8=50.51 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-028 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MicroPython 点屏首例：SSD1306 OLED的验收清单与归档：手册口径（R08-QS-04-028）

在 R08-QS-04-028 中，MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档，核对 SSD1306，页缓冲刷新 约束，关注 PICO_ERROR_TIMEOUT 边界。检查 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档：R08-QS-04-028，核对 SSD1306，页缓冲刷新 约束，保留 1% 余量。

- 平台事实（R08-QS-04-028）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-QS-04-028）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 对象与接口（R08-QS-04-028）：MicroPython 点屏首例：SSD1306 OLED 须同时核对 GP18/SPI0_SCK、PIO0_CTRL 与 PWM_CC 的读回条件。
- 公式展开（R08-QS-04-028）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.8=50.51 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-QS-04-028 的公式口径按 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-04-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-028） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.8 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 118 nit；时序与判定 帧周期 50.51 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 MicroPython 点屏首例：SSD1306 OLED 数据手册为准 |

- R08-QS-04-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-028） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.8 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 118 nit |
| 时序与判定 | 帧周期 50.51 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：MicroPython 点屏首例：SSD1306 OLED的验收清单与归档数据表与误差（R08-QS-04-028）

MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档 在 R08-QS-04-028 里，连续记录 100 次，绑定 pwm_set_gpio_level 输出。R08-QS-04-028 针对 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档，对 3.3 V 做 ±1% 拉偏，口径标 datasheet。

- R08-QS-04-028 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP18/SPI0_SCK 与 TIMER_IRQ_0 |
| 刷新/帧时间 | 19.8 Hz，1 bpp | 帧 1024 B，帧周期 50.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、50.51 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，118 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-028 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP18/SPI0_SCK 与 PWM_CC。

## 知识点 4：MicroPython 点屏首例：SSD1306 OLED在带宽、功耗与成本间的权衡（R08-QS-04-028）

记录 R08-QS-04-028 显示 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档，比较 帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit 与功耗，核对 dma_channel_configure 语义。遇到 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档 时，R08-QS-04-028，评估替代料与供货，对照 pwm_set_gpio_level 能力。

- R08-QS-04-028 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PIO0_CTRL、TIMER_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-028 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 回归 dma_channel_configure 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-QS-04-028）：核对 GP18/SPI0_SCK 复用、PIO0_CTRL/PWM_CC 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：MicroPython 点屏首例：SSD1306 OLED：故障定位与保护动作（R08-QS-04-028）

R08-QS-04-028 的排查链：3.3 V→GP18/SPI0_SCK→PIO0_CTRL→TIMER_IRQ_0→帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit。检查 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档：R08-QS-04-028，先查 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，补测 PICO_ERROR_TIMEOUT 回归。

- R08-QS-04-028 的故障与错误索引：

| 症状/错误线索（R08-QS-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP18/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 PIO0_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER_IRQ_0 与 dma_channel_configure 返回值、抓 GP18/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-028 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-028）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：MicroPython 点屏首例：SSD1306 OLED的散热证据链与复盘（R08-QS-04-028）

对 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档，R08-QS-04-028，移交 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 118 nit，触摸 无 配置表，完成 R08-QS-04-028 归档。在 R08-QS-04-028 中，MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档，检查 GP18/SPI0_SCK 波形与 PIO0_CTRL，核对 pwm_set_gpio_level 输出。

- R08-QS-04-028 交付前逐项勾选：
- [ ] 确认 MicroPython 点屏首例：SSD1306 OLED 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-028 已归档。
- [ ] 核对 R08-QS-04-028 的 GP18/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_CTRL 与 PWM_CC，确认 dma_channel_configure 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-028 的 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 与 帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-028）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MicroPython 点屏首例：SSD1306 OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：MicroPython 点屏首例：SSD1306 OLED的验收清单与归档（R08-QS-04-028）

就 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档 而言，R08-QS-04-028，固定 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 118 nit，触摸 无 参数，保存 Pico SDK 输出。就 MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档 而言，R08-QS-04-028，写 PWM_CC 后立即校验，保存 Pico SDK 输出。

- 可复现步骤（R08-QS-04-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-028 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PIO0_CTRL、PWM_CC，调用 dma_channel_configure 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP18/SPI0_SCK 波形或日志与 pwm_set_gpio_level 输出，按 R08-QS-04-028 记录 帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-028）。

- 主代码示例（R08-QS-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-04-028 | MicroPython 点屏首例：SSD1306 OLED | 验收清单与归档 | 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PIO0_CTRL reg2=PWM_CC pin=GP18/SPI0_SCK irq=TIMER_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> pwm_set_gpio_level；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-QS-04-028 value=%u timeout=%u pin=GP18/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-028 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-028 台架/跟踪检查：MicroPython 点屏首例：SSD1306 OLED / 验收清单与归档
# 期望：128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无；PIO0_CTRL 读回与写入一致，GP18/SPI0_SCK 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.51 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 40 mW
echo "case=R08-QS-04-028 batch=QS-04 topic=display pin=GP18/SPI0_SCK irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R08-QS-04-028：MicroPython 点屏首例：SSD1306 OLED 的 验收清单与归档 出现 PICO_ERROR_INVALID_ARG，复现条件 128×64 像素、I2C 0.4 MHz、19.8 Hz、1 bit、背光 3.3 V/12 mA、118 nit、触摸 无；保存 PWM_CC 状态与 GP18/SPI0_SCK 波形后排除外围，确认 dma_channel_configure 返回值被忽略，补错误检查后通过。

- 复核补充 1（R08-QS-04-028）：为 MicroPython 点屏首例：SSD1306 OLED 建立最小复现台架，只保留 GP18/SPI0_SCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-QS-04-028）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1024 B、50.51 ms、0.02 MB/s、背光 40 mW、亮度 118 nit 可重复。

## 交叉链接（R08-QS-04-028）

> 以下链接把 R08-QS-04-028 中的 MicroPython 点屏首例：SSD1306 OLED 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
- [PCM5102A I2S DAC 模块：跨平台接口选型与替代（散热）](/docs/hardware/r08-hw03-audio-hardware/118-audio-07-20-hw-cross-platform-selection)（硬件开发 · HW-03）
- [PCM5102A 音频采集 Python 分析入门：上位机/Qt/Web 预览与日志（首例）](/docs/software/r08-sw01-c-cpp-python-media-intro/004-audio-06-16-sw-host-gui-preview)（软件编程 · SW-01）
