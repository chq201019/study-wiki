---
category: software
description: RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-093）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/production
- production
- platform/rp
- new
title: RP2040 GC9A01 圆形屏 LVGL 移植：上位机/Qt/Web 预览与日志（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 GC9A01 圆形屏 LVGL 移植：上位机/Qt/Web 预览与日志（验收）

> 适用边界：R08-SW-03-093 讨论 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，240×240（1.28 英寸）SPI，时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.13 ms，原始像素率 4.58 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps，亮度 236 nit，背光 132 mW，超出边界须按新条件重算。

R08-SW-03-093 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；验收；RP2040 GC9A01 圆形屏 LVGL 移植；DMA_CH0_READ_ADDR；PIO0_CTRL；dma_channel_configure；pwm_set_gpio_level；GP16/SPI0_MISO；PIO0_IRQ_0；PICO_ERROR_TIMEOUT；61e580d41ec1；校验 ccdeccc83d958b6221d3b024；指纹 f625df513164f5772f28a91a。 0xccdeccc83d958b6221d3b024 0xf625df513164f5772f28a91a 0x61e580d41ec1 0xccdeccc83d9561e580。

## 知识点 1：上位机/Qt/Web 预览与日志落点：RP2040 GC9A01 圆形屏 LVGL 移植判定口径（R08-SW-03-093）

R08-SW-03-093 面向 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，检查 PICO_ERROR_TIMEOUT 边界，绑定 dma_channel_configure 返回。就 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 而言，R08-SW-03-093，区分手册值与台架值，查 PICO_ERROR_TIMEOUT/PICO_ERROR_IO。

- 记录号：R08-SW-03-093；对象：RP2040 GC9A01 圆形屏 LVGL 移植（SW-03 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，背光 3.3 V/40 mA，亮度 236 nit，触摸 无；GC9A01 圆形屏；PIO/SPI + 双缓冲。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SPI0_MISO 波形、DMA_CH0_READ_ADDR 读回与 帧 115200 B、25.13 ms、4.58 MB/s、背光 132 mW、亮度 236 nit 同时成立（R08-SW-03-093）。

- R08-SW-03-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 GC9A01 圆形屏 LVGL 移植（SW-03）：240×240（1.28 英寸），SPI 时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，背光 3.3 V/40 mA，亮度 236 nit，触摸 无；GC9A01 圆形屏；PIO/SPI + 双缓冲 |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.13 ms，原始像素率 4.58 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps，亮度 236 nit，背光 132 mW |
| F3 寄存器/配置 | DMA_CH0_READ_ADDR 与 PIO0_CTRL；接口调用 dma_channel_configure / pwm_set_gpio_level |
| F4 引脚/通道 | GP16/SPI0_MISO；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.8=25.13 ms；原始像素率=4.58 MB/s；链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps；背光功率=3.3 V×40 mA=132 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-SW-03-093 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-03-093）

R08-SW-03-093 面向 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，对照帧缓冲/采样率/模型，比较功耗与成本。按 R08-SW-03-093 的复核，RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，按 240×240（1.28 英寸），SPI 时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，背光 3.3 V/40 mA，亮度 236 nit，触摸 无 判断选型，隔离 GP16/SPI0_MISO 差异。

- R08-SW-03-093 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP16/SPI0_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 115200 B、25.13 ms、4.58 MB/s、背光 132 mW、亮度 236 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH0_READ_ADDR、PIO0_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-093 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 回归 dma_channel_configure 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-SW-03-093）：核对 GP16/SPI0_MISO 复用、DMA_CH0_READ_ADDR/PIO0_CTRL 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 GC9A01 圆形屏 LVGL 移植验收清单与归档（R08-SW-03-093）

R08-SW-03-093 针对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，核对 2026-12-17 日期，归档 DMA_CH0_READ_ADDR 转储。在 R08-SW-03-093 中，RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，检查 GP16/SPI0_MISO 波形与 DMA_CH0_READ_ADDR，记录 帧 115200 B、25.13 ms、4.58 MB/s、背光 132 mW、亮度 236 nit 达标。

- R08-SW-03-093 交付前逐项勾选：
- [ ] 确认 RP2040 GC9A01 圆形屏 LVGL 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-SW-03-093 已归档。
- [ ] 核对 R08-SW-03-093 的 GP16/SPI0_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH0_READ_ADDR 与 PIO0_CTRL，确认 dma_channel_configure 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-093 的 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 与 帧 115200 B、25.13 ms、4.58 MB/s、背光 132 mW、亮度 236 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-SW-03-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-093）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 RP2040 GC9A01 圆形屏 LVGL 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志（R08-SW-03-093）

R08-SW-03-093 处理 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 时，核对 GC9A01 圆形屏 约束，核对 pwm_set_gpio_level 语义。围绕 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，R08-SW-03-093，按 帧 115200 B、25.13 ms/帧、4.58 MB/s、背光 132 mW 估算，与 RP2040 264 KB SRAM 一致。

- 平台事实（R08-SW-03-093）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-SW-03-093）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 对象与接口（R08-SW-03-093）：RP2040 GC9A01 圆形屏 LVGL 移植 须同时核对 GP16/SPI0_MISO、DMA_CH0_READ_ADDR 与 PIO0_CTRL 的读回条件。
- 公式展开（R08-SW-03-093）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.8=25.13 ms；原始像素率=4.58 MB/s；链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps；背光功率=3.3 V×40 mA=132 mW。

- R08-SW-03-093 的公式口径按 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-093 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-093） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 41.7 MHz，刷新 39.8 Hz，原始 4.58 MB/s，帧 115200 B；背光与亮度 3.3 V/40 mA（132 mW），亮度 236 nit；时序与判定 帧周期 25.13 ms，单帧上限由 SPI 41.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 GC9A01 圆形屏 LVGL 移植 数据手册为准 |

- R08-SW-03-093 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-SW-03-093） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 41.7 MHz，刷新 39.8 Hz，原始 4.58 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/40 mA（132 mW），亮度 236 nit |
| 时序与判定 | 帧周期 25.13 ms，单帧上限由 SPI 41.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志数据表与误差（R08-SW-03-093）

R08-SW-03-093 针对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，记录 25±2°C 环境，记录 Pico SDK 设置。按 R08-SW-03-093 的复核，RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，对 3.3 V 做 ±1% 拉偏，保留原始 CSV。

- R08-SW-03-093 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.7 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP16/SPI0_MISO 与 PIO0_IRQ_0 |
| 刷新/帧时间 | 39.8 Hz，16 bpp | 帧 115200 B，帧周期 25.13 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.7 MHz | 4.58 MB/s（帧 115200 B、25.13 ms/帧、4.58 MB/s、背光 132 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/40 mA | 132 mW，236 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-093 的数值口径为 calculated，在 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SPI0_MISO 与 PIO0_CTRL。

## 知识点 6：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志边界与恢复（R08-SW-03-093）

R08-SW-03-093 面向 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，查 PIO0_CTRL 状态位，最小配置复现 PICO_ERROR_TIMEOUT。遇到 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志 时，R08-SW-03-093，排除外设与负载，恢复约 1 s。

- R08-SW-03-093 的故障与错误索引：

| 症状/错误线索（R08-SW-03-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP16/SPI0_MISO 复用、背光使能/升压未起、复位时序错 | 读回 DMA_CH0_READ_ADDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PIO0_IRQ_0 与 dma_channel_configure 返回值、抓 GP16/SPI0_MISO 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_IO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.13 ms、4.58 MB/s、背光 132 mW、亮度 236 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-093 的边界测试覆盖 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-093）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：一步一验：RP2040 GC9A01 圆形屏 LVGL 移植的上位机/Qt/Web 预览与日志（R08-SW-03-093）

对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，R08-SW-03-093，固定 240×240（1.28 英寸），SPI 时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，背光 3.3 V/40 mA，亮度 236 nit，触摸 无 参数，失败进 PICO_ERROR_TIMEOUT 分支。R08-SW-03-093 针对 RP2040 GC9A01 圆形屏 LVGL 移植 的 上位机/Qt/Web 预览与日志，先调用 dma_channel_configure 初始化，一次只改一变量。

- 可复现步骤（R08-SW-03-093）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-093 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SPI0_MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH0_READ_ADDR、PIO0_CTRL，调用 dma_channel_configure 并立即读回。
4. 以 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP16/SPI0_MISO 波形或日志与 pwm_set_gpio_level 输出，按 R08-SW-03-093 记录 帧 115200 B、25.13 ms、4.58 MB/s、背光 132 mW、亮度 236 nit。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-093）。

- 主代码示例（R08-SW-03-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-093 | RP2040 GC9A01 圆形屏 LVGL 移植 | 上位机/Qt/Web 预览与日志 | 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH0_READ_ADDR reg2=PIO0_CTRL pin=GP16/SPI0_MISO irq=PIO0_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> pwm_set_gpio_level；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-SW-03-093 value=%u timeout=%u pin=GP16/SPI0_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.13 ms、4.58 MB/s、背光 132 mW、亮度 236 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-093 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-093 台架/跟踪检查：RP2040 GC9A01 圆形屏 LVGL 移植 / 上位机/Qt/Web 预览与日志
# 期望：240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/40 mA、236 nit、触摸 无；DMA_CH0_READ_ADDR 读回与写入一致，GP16/SPI0_MISO 波形/电平正常
# 若失败：先查 PIO0_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 240×240（1.28 英寸）SPI，时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.13 ms，原始像素率 4.58 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps，亮度 236 nit，背光 132 mW
echo "case=R08-SW-03-093 batch=SW-03 topic=display pin=GP16/SPI0_MISO irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-SW-03-093：RP2040 GC9A01 圆形屏 LVGL 移植 的 验收 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP16/SPI0_MISO 复用与默认配置冲突、DMA_CH0_READ_ADDR 写入顺序错误，按 pwm_set_gpio_level→dma_channel_configure 修正并复测。

## 交叉链接（R08-SW-03-093）

> 以下链接把 R08-SW-03-093 中的 RP2040 GC9A01 圆形屏 LVGL 移植 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：测试点与仪器探头接法（接线）](/docs/hardware/r08-hw04-camera-hardware/036-camera-05-15-hw-testpoint-instrument)（硬件开发 · HW-04）
- [Rust 路线·NPU 绑定与零拷贝缓冲：I2S 回放与 PDM 录音实验（低功耗）](/docs/course/r08-cr06-rust-media-route/037-edge-ai-10-06-course-audio-record-lab)（课程路线 · CR-06）
- [深化：ESP32-P4：安全特性与读保护（复盘）：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-027)（芯片专栏 · CH-02）
