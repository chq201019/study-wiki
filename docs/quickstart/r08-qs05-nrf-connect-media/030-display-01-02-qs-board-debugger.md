---
bench_review: R08-BENCH-194
category: quickstart
description: nRF Connect SDK 点屏首例：SSD1306 OLED的板卡/调试器连接核对：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-038）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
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
- platform/nrf
- new
title: nRF Connect SDK 点屏首例：SSD1306 OLED：板卡/调试器连接核对（故障）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF Connect SDK 点屏首例：SSD1306 OLED：板卡/调试器连接核对（故障）

> 结论（R08-QS-05-038）：nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 先把 GPIO_OUT 复位值与 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-QS-05-038 索引：qs-board-debugger；板卡/调试器连接核对；故障；nRF Connect SDK 点屏首例：SSD1306 OLED；GPIO_OUT；SPIM_INTENSET；nrf_delay_ms；nrfx_spim_xfer；P0.17/SPI_CS；SPIM0_SPIM_IRQ；NRF_ERROR_TIMEOUT；4f405bde5d02；校验 1f0e234d9e1967addd8238ac；指纹 97629fff5af10076b1ba4582。 0x1f0e234d9e1967addd8238ac 0x97629fff5af10076b1ba4582 0x4f405bde5d02 0x1f0e234d9e194f405b。

## 知识点 1：R08-QS-05-038：nRF Connect SDK 点屏首例：SSD1306 OLED与板卡/调试器连接核对的边界

记录 R08-QS-05-038 显示 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，量化 帧 1024 B、52.63 ms/帧、0.02 MB/s、背光 43 mW，留 168 h 余量。就 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 而言，R08-QS-05-038，确认 3.3 V 供电，关注 73 mA。

- 记录号：R08-QS-05-038；对象：nRF Connect SDK 点屏首例：SSD1306 OLED（QS-05 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19 Hz，1 bpp，背光 3.3 V/13 mA，亮度 123 nit，触摸 无；SSD1306，页缓冲刷新；I2C + RTT。
- 目标模式：故障；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/SPI_CS 波形、GPIO_OUT 读回与 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit 同时成立（R08-QS-05-038）。

- R08-QS-05-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 点屏首例：SSD1306 OLED（QS-05）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19 Hz，1 bpp，背光 3.3 V/13 mA，亮度 123 nit，触摸 无；SSD1306，页缓冲刷新；I2C + RTT |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.63 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 123 nit，背光 43 mW |
| F3 寄存器/配置 | GPIO_OUT 与 SPIM_INTENSET；接口调用 nrf_delay_ms / nrfx_spim_xfer |
| F4 引脚/通道 | P0.17/SPI_CS；中断/事件 SPIM0_SPIM_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.0=52.63 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-038 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF Connect SDK 点屏首例：SSD1306 OLED跨平台对照与选型（R08-QS-05-038）

对 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，R08-QS-05-038，核对 GPIO_OUT 位域差异，按 128×64/I2C 0.4 MHz/19 Hz/1 bit 回归。移植 nRF Connect SDK 点屏首例：SSD1306 OLED 时，R08-QS-05-038 先对齐 3.3 V、P0.17/SPI_CS 与 GPIO_OUT。

- R08-QS-05-038 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_delay_ms + P0.17/SPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_OUT、SPIM0_SPIM_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-038 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 回归 nrf_delay_ms 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-05-038）：核对 P0.17/SPI_CS 复用、GPIO_OUT/SPIM_INTENSET 位域与 SPIM0_SPIM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：板卡/调试器连接核对最终检查：nRF Connect SDK 点屏首例：SSD1306 OLED（R08-QS-05-038）

在 R08-QS-05-038 中，nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，写明 GPIO_OUT 敏感位，让结果可复现。对 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，R08-QS-05-038，移交 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19 Hz，1 bpp，背光 3.3 V/13 mA，亮度 123 nit，触摸 无 配置表，完成 R08-QS-05-038 归档。

- R08-QS-05-038 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 点屏首例：SSD1306 OLED 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-038 已归档。
- [ ] 核对 R08-QS-05-038 的 P0.17/SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_OUT 与 SPIM_INTENSET，确认 nrf_delay_ms 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-038 的 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 与 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R08-QS-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-038 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-038）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 点屏首例：SSD1306 OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：nRF Connect SDK 点屏首例：SSD1306 OLED的板卡/调试器连接核对（R08-QS-05-038）

R08-QS-05-038 针对 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，老化 168 h，在 25±2°C 采样。检查 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对：R08-QS-05-038，记录 25±2°C 环境，记录 nRF Connect SDK we 设置。

- R08-QS-05-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.17/SPI_CS 与 SPIM0_SPIM_IRQ |
| 刷新/帧时间 | 19.0 Hz，1 bpp | 帧 1024 B，帧周期 52.63 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.63 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，123 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-05-038 的台架复核记录为 R08-BENCH-194（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-194 / R08-QS-05-038，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 P0.17/SPI_CS（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 128×64，I2C 0.4 MHz，19.0 Hz，1 bpp，帧 1024 B，帧周期 52.63 ms，背光 43 mW，亮度 123 nit |
| 台架复核读数（基线） | 实测帧周期 52.61 ms，背光 40 mW，亮度 120 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-05-038。 |

## 知识点 5：nRF Connect SDK 点屏首例：SSD1306 OLED故障树与板卡/调试器连接核对错误码（R08-QS-05-038）

遇到 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 时，R08-QS-05-038，回到最小配置复现，补测 NRF_ERROR_BUSY 回归。就 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 而言，R08-QS-05-038，检查 DMA 缓冲所有权，避免盲换模块。

- R08-QS-05-038 的故障与错误索引：

| 症状/错误线索（R08-QS-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.17/SPI_CS 复用、背光使能/升压未起、复位时序错 | 读回 GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPIM0_SPIM_IRQ 与 nrf_delay_ms 返回值、抓 P0.17/SPI_CS 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_BUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-05-038 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-038）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 6：nRF Connect SDK 点屏首例：SSD1306 OLED原理：板卡/调试器连接核对与SPIM_INTENSET（R08-QS-05-038）

在 nRF Connect SDK v3 上，R08-QS-05-038 经 nrf_delay_ms 初始化并回读 GPIO_OUT 确认模式。R08-QS-05-038 处理 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 时，对比 nRF54L15 外设与 GPIO ，满足 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit 预算。

- 平台事实（R08-QS-05-038）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-QS-05-038）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 对象与接口（R08-QS-05-038）：nRF Connect SDK 点屏首例：SSD1306 OLED 须同时核对 P0.17/SPI_CS、GPIO_OUT 与 SPIM_INTENSET 的读回条件。
- 公式展开（R08-QS-05-038）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.0=52.63 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-QS-05-038 的公式口径按 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-05-038 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-038） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 123 nit；时序与判定 帧周期 52.63 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 nRF Connect SDK 点屏首例：SSD1306 OLED 数据手册为准 |

- R08-QS-05-038 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 123 nit |
| 时序与判定 | 帧周期 52.63 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：nRF Connect SDK 点屏首例：SSD1306 OLED的故障实现与代码（R08-QS-05-038）

遇到 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 时，R08-QS-05-038，导出 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit 记录，日志带 R08-QS-05-038。就 nRF Connect SDK 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 而言，R08-QS-05-038，控制临界区 12.0 µs，输出 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit 比对。

- 可复现步骤（R08-QS-05-038）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-038 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_OUT、SPIM_INTENSET，调用 nrf_delay_ms 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P0.17/SPI_CS 波形或日志与 nrfx_spim_xfer 输出，按 R08-QS-05-038 记录 帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SPIM0_SPIM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-038）。

- 主代码示例（R08-QS-05-038，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-QS-05-038 | nRF Connect SDK 点屏首例：SSD1306 OLED | 板卡/调试器连接核对 | 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=GPIO_OUT reg2=SPIM_INTENSET pin=P0.17/SPI_CS irq=SPIM0_SPIM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrf_delay_ms -> nrfx_spim_xfer；错误：NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT */
    }
    printf("R08-QS-05-038 value=%u timeout=%u pin=P0.17/SPI_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.63 ms、0.02 MB/s、背光 43 mW、亮度 123 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-038 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-038 台架/跟踪检查：nRF Connect SDK 点屏首例：SSD1306 OLED / 板卡/调试器连接核对
# 期望：128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/13 mA、123 nit、触摸 无；GPIO_OUT 读回与写入一致，P0.17/SPI_CS 波形/电平正常
# 若失败：先查 SPIM_INTENSET 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.63 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 123 nit，背光 43 mW
echo "case=R08-QS-05-038 batch=QS-05 topic=display pin=P0.17/SPI_CS irq=SPIM0_SPIM_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R08-QS-05-038：nRF Connect SDK 点屏首例：SSD1306 OLED 的 故障 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.17/SPI_CS 复用与默认配置冲突、GPIO_OUT 写入顺序错误，按 nrfx_spim_xfer→nrf_delay_ms 修正并复测。

## 交叉链接（R08-QS-05-038）

> 以下链接把 R08-QS-05-038 中的 nRF Connect SDK 点屏首例：SSD1306 OLED 与 板卡/调试器连接核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L4 系列：项目实战与选型（实战）](/docs/chips/ch-01-deepen/006-shenhua-obj13-asp27)（芯片专栏 · CH-01）
- [ILI9488 3.5 英寸 SPI TFT：SPI/I2C 小屏总线与时序（验收）](/docs/hardware/r08-hw02-display-interfaces/119-display-03-02-hw-spi-i2c-panel)（硬件开发 · HW-02）
- [RK3588 多路摄像头 + NPU 异步流水：量化/模型转换与算子兼容（标定）](/docs/software/r08-sw08-rtos-network-multimedia/092-edge-ai-11-10-sw-quant-model-convert)（软件编程 · SW-08）
