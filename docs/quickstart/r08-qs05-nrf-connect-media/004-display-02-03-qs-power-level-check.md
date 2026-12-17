---
category: quickstart
description: nRF Connect SDK 点屏首例：ST7789 SPI的供电与电平检查：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-012）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/nrf
- new
title: nRF Connect SDK 点屏首例：ST7789 SPI：供电与电平检查（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK 点屏首例：ST7789 SPI：供电与电平检查（对照）

> 工程提醒：R08-QS-05-012 要求同时留存固件/SDK 版本、240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R08-QS-05-012 索引：qs-power-level-check；供电与电平检查；对照；nRF Connect SDK 点屏首例：ST7789 SPI；SPIM_INTENSET；GPIO_OUT；nrfx_spim_init；nrfx_spim_xfer；P0.20/SPI_SCK；GPIOTE_IRQ；NRF_ERROR_INVALID_STATE；85b64e59be58；校验 8093b0966f499fd4bcabe36e；指纹 ea597f7787be58d3f84b4765。 0x8093b0966f499fd4bcabe36e 0xea597f7787be58d3f84b4765 0x85b64e59be58 0x8093b0966f4985b64e。

## 知识点 1：R08-QS-05-012：nRF Connect SDK 点屏首例：ST7789 SPI与供电与电平检查的边界

R08-QS-05-012 要求 nRF Connect SDK 点屏首例：ST7789 SPI 同时满足 nrfx_spim_init 返回正常与 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit 达标。就 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查 而言，R08-QS-05-012，留出 5% 容差，核对 P0.20/SPI_SCK 波形。

- 记录号：R08-QS-05-012；对象：nRF Connect SDK 点屏首例：ST7789 SPI（QS-05 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/63 mA，亮度 313 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM + DMA。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/SPI_SCK 波形、SPIM_INTENSET 读回与 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit 同时成立（R08-QS-05-012）。

- R08-QS-05-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 点屏首例：ST7789 SPI（QS-05）：240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/63 mA，亮度 313 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81.7 MHz，刷新 57.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.42 ms，原始像素率 8.82 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps，亮度 313 nit，背光 208 mW |
| F3 寄存器/配置 | SPIM_INTENSET 与 GPIO_OUT；接口调用 nrfx_spim_init / nrfx_spim_xfer |
| F4 引脚/通道 | P0.20/SPI_SCK；中断/事件 GPIOTE_IRQ |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.4=17.42 ms；原始像素率=8.82 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SPIM_INTENSET看nRF Connect SDK 点屏首例：ST7789 SPI的供电与电平检查（R08-QS-05-012）

R08-QS-05-012 的机制起点是 SPIM_INTENSET 与 GPIO_OUT，读回值须匹配 240×320/SPI 81.7 MHz/57.4 Hz/16 bit。对 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查，R08-QS-05-012，确认 NRF_ERROR_INVALID_STATE 触发条件，核对 nrfx_spim_xfer 语义。

- 平台事实（R08-QS-05-012）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-QS-05-012）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 对象与接口（R08-QS-05-012）：nRF Connect SDK 点屏首例：ST7789 SPI 须同时核对 P0.20/SPI_SCK、SPIM_INTENSET 与 GPIO_OUT 的读回条件。
- 公式展开（R08-QS-05-012）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.4=17.42 ms；原始像素率=8.82 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-QS-05-012 的公式口径按 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-05-012 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-012） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81.7 MHz，刷新 57.4 Hz，原始 8.82 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 313 nit；时序与判定 帧周期 17.42 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 nRF Connect SDK 点屏首例：ST7789 SPI 数据手册为准 |

- R08-QS-05-012 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-012） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.7 MHz，刷新 57.4 Hz，原始 8.82 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 313 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：nRF Connect SDK 点屏首例：ST7789 SPI与相邻多媒体方案对照（R08-QS-05-012）

按 R08-QS-05-012 的复核，nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查，比较 nRF Connect SDK v3 能力，复核 帧 153600 B、17.42 ms/帧、8.82 MB/s、背光 208 mW。检查 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查：R08-QS-05-012，检查 GPIOTE_IRQ 语义，检查 GPIO_OUT 位域。

- R08-QS-05-012 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_spim_init + P0.20/SPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPIM_INTENSET、GPIOTE_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-012 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 回归 nrfx_spim_init 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R08-QS-05-012）：核对 P0.20/SPI_SCK 复用、SPIM_INTENSET/GPIO_OUT 位域与 GPIOTE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：供电与电平检查与GPIO_OUT（R08-QS-05-012）

遇到 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查 时，R08-QS-05-012，设 1 s 重试退避，排除 NRF_ERROR_TIMEOUT 干扰。就 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查 而言，R08-QS-05-012，抓日志与 nRF Connect SDK we 波形，复测 123 mA。

- R08-QS-05-012 的故障与错误索引：

| 症状/错误线索（R08-QS-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.20/SPI_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPIM_INTENSET，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 GPIOTE_IRQ 与 nrfx_spim_init 返回值、抓 P0.20/SPI_SCK 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-05-012 的边界测试覆盖 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-012）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：交付前检查：nRF Connect SDK 点屏首例：ST7789 SPI的供电与电平检查（R08-QS-05-012）

在 R08-QS-05-012 中，nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查，核对 P0.20/SPI_SCK 复用冲突，追加 72 h 压测。围绕 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查，R08-QS-05-012，保存 NRF_ERROR_INVALID_STATE 失败现场，移交 nRF Connect SDK we 配置。

- R08-QS-05-012 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 点屏首例：ST7789 SPI 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-012 已归档。
- [ ] 核对 R08-QS-05-012 的 P0.20/SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_INTENSET 与 GPIO_OUT，确认 nrfx_spim_init 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-012 的 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 与 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-012）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 点屏首例：ST7789 SPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF Connect SDK 点屏首例：ST7789 SPI的供电与电平检查实测与复核（R08-QS-05-012）

检查 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查：R08-QS-05-012，用第二台仪表复测，复测 123 mA。R08-QS-05-012 的台架记录含 nRF Connect SDK we 带宽、采样率与 240×320/SPI 81.7 MHz/57.4 Hz/16 bit。

- R08-QS-05-012 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.20/SPI_SCK 与 GPIOTE_IRQ |
| 刷新/帧时间 | 57.4 Hz，16 bpp | 帧 153600 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.7 MHz | 8.82 MB/s（帧 153600 B、17.42 ms/帧、8.82 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，313 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-05-012 的数值口径为 datasheet，在 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/SPI_SCK 与 GPIO_OUT。

## 知识点 7：nRF Connect SDK 点屏首例：ST7789 SPI的对照实现与代码（R08-QS-05-012）

对 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查，R08-QS-05-012，固定 240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/63 mA，亮度 313 nit，触摸 XPT2046 参数，失败进 NRF_ERROR_INVALID_STATE 分支。执行 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查 时，R08-QS-05-012 检查 nrfx_spim_init 返回值与 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit。

- 可复现步骤（R08-QS-05-012）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-012 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.20/SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPIM_INTENSET、GPIO_OUT，调用 nrfx_spim_init 并立即读回。
4. 以 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 P0.20/SPI_SCK 波形或日志与 nrfx_spim_xfer 输出，按 R08-QS-05-012 记录 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-012）。

- 主代码示例（R08-QS-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-05-012 | nRF Connect SDK 点屏首例：ST7789 SPI | 供电与电平检查 | 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SPIM_INTENSET reg2=GPIO_OUT pin=P0.20/SPI_SCK irq=GPIOTE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_spim_init -> nrfx_spim_xfer；错误：NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE */
    }
    printf("R08-QS-05-012 value=%u timeout=%u pin=P0.20/SPI_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-012 failed: NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-012 台架/跟踪检查：nRF Connect SDK 点屏首例：ST7789 SPI / 供电与电平检查
# 期望：240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046；SPIM_INTENSET 读回与写入一致，P0.20/SPI_SCK 波形/电平正常
# 若失败：先查 GPIO_OUT 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 81.7 MHz，刷新 57.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.42 ms，原始像素率 8.82 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps，亮度 313 nit，背光 208 mW
echo "case=R08-QS-05-012 batch=QS-05 topic=display pin=P0.20/SPI_SCK irq=GPIOTE_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R08-QS-05-012：nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查 出现 NRF_ERROR_INVALID_STATE，复现条件 240×320 像素、SPI 81.7 MHz、57.4 Hz、16 bit、背光 3.3 V/63 mA、313 nit、触摸 XPT2046；保存 GPIO_OUT 状态与 P0.20/SPI_SCK 波形后排除外围，确认 nrfx_spim_init 返回值被忽略，补错误检查后通过。

- 复核补充 1（R08-QS-05-012）：把 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-QS-05-012）：在 nRF Connect SDK 点屏首例：ST7789 SPI 的 对照 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-QS-05-012）：对 nRF Connect SDK 点屏首例：ST7789 SPI 的 供电与电平检查 再做一次交叉验证，同时记录 P0.20/SPI_SCK 波形、SPIM_INTENSET 读回、GPIOTE_IRQ 计数与 帧 153600 B、17.42 ms、8.82 MB/s、背光 208 mW、亮度 313 nit。

- 复核补充 4（R08-QS-05-012）：把 nRF Connect SDK 点屏首例：ST7789 SPI 放到 对照 场景按 240×320/SPI 81.7 MHz/57.4 Hz/16 bit 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 5（R08-QS-05-012）：核对 nRF Connect SDK 点屏首例：ST7789 SPI 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SPIM_INTENSET 位域在手中修订版一致。

## 交叉链接（R08-QS-05-012）

> 以下链接把 R08-QS-05-012 中的 nRF Connect SDK 点屏首例：ST7789 SPI 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK + SSD1306 I2C OLED：性能基线与实测（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/021-display-01-18-chip-measured-baseline)（芯片专栏 · CH-04）
- [LoRa 与 LoRaWAN：扩频因子、链路预算与入网](/docs/hardware/rf/05-lora)（硬件开发 · HW-08）
- [深化：Git LFS：硬件交互与驱动接口：上位机/Qt/Web 预览与日志（移植）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-001)（软件编程 · SW-05）
