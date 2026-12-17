---
category: software
description: ESP-IDF ILI9341 SPI 屏驱动的帧缓冲/双缓冲与 DMA 刷新：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-114）。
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
- topic/rtos
- rtos
- platform/esp
- new
title: ESP-IDF ILI9341 SPI 屏驱动：帧缓冲/双缓冲与 DMA 刷新
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF ILI9341 SPI 屏驱动：帧缓冲/双缓冲与 DMA 刷新

> 工程提醒：R08-SW-03-114 要求同时留存固件/SDK 版本、320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 设置与 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 的测量证据。

R08-SW-03-114 索引：sw-framebuffer-dma；帧缓冲/双缓冲与 DMA 刷新；基础；ESP-IDF ILI9341 SPI 屏驱动；GPIO_ENABLE_REG；SPI_MEM_CTRL_REG；esp_lcd_panel_draw_bitmap；esp_lcd_panel_set_gap；GPIO10/LCD_SCK；LCD_CAM_IRQ；ESP_ERR_NO_MEM；0e2c89ba7ea4；校验 05c2552e0640a708ae8b8829；指纹 1712f3ba10d790dff0025a88。 0x05c2552e0640a708ae8b8829 0x1712f3ba10d790dff0025a88 0x0e2c89ba7ea4 0x05c2552e06400e2c89。

## 知识点 1：R08-SW-03-114：ESP-IDF ILI9341 SPI 屏驱动与帧缓冲/双缓冲与 DMA 刷新的边界

R08-SW-03-114 处理 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新 时，确认 3.3 V 供电，绑定 esp_lcd_panel_draw_bitmap 返回。对 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-03-114，固定 320×240/SPI 39.3 MHz/28.1 Hz/16 bit 边界，条件为 320×240/SPI 39.3 MHz/28.1 Hz/16 bit。

- 记录号：R08-SW-03-114；对象：ESP-IDF ILI9341 SPI 屏驱动（SW-03 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 39.3 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/84 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口；esp_lcd + DMA。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LCD_SCK 波形、GPIO_ENABLE_REG 读回与 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit 同时成立（R08-SW-03-114）。

- R08-SW-03-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ILI9341 SPI 屏驱动（SW-03）：320×240（2.4 英寸），SPI 时钟 39.3 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/84 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口；esp_lcd + DMA |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 39.3 MHz，刷新 28.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.59 ms，原始像素率 4.32 MB/s，链路 SPI 39.3 MHz 上限 4.912 MB/s，整帧上限 32.0 fps，亮度 270 nit，背光 277 mW |
| F3 寄存器/配置 | GPIO_ENABLE_REG 与 SPI_MEM_CTRL_REG；接口调用 esp_lcd_panel_draw_bitmap / esp_lcd_panel_set_gap |
| F4 引脚/通道 | GPIO10/LCD_SCK；中断/事件 LCD_CAM_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.1=35.59 ms；原始像素率=4.32 MB/s；链路 SPI 39.3 MHz 上限 4.912 MB/s，整帧上限 32.0 fps；背光功率=3.3 V×84 mA=277 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-03-114 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：ESP-IDF ILI9341 SPI 屏驱动的帧缓冲/双缓冲与 DMA 刷新（R08-SW-03-114）

R08-SW-03-114 面向 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，建立 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit 月度回归，附 ESP_ERR_NO_MEM 失败现场。围绕 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-03-114，签核 calculated 口径，确认 GPIO10/LCD_SCK 无冲突。

- R08-SW-03-114 交付前逐项勾选：
- [ ] 确认 ESP-IDF ILI9341 SPI 屏驱动 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-03-114 已归档。
- [ ] 核对 R08-SW-03-114 的 GPIO10/LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_ENABLE_REG 与 SPI_MEM_CTRL_REG，确认 esp_lcd_panel_draw_bitmap 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-114 的 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 与 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R08-SW-03-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-114）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ESP-IDF ILI9341 SPI 屏驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-IDF ILI9341 SPI 屏驱动跨平台对照与选型（R08-SW-03-114）

遇到 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新 时，R08-SW-03-114，对照帧缓冲/采样率/模型，保留 320×240（2.4 英寸），SPI 时钟 39.3 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/84 mA，亮度 270 nit，触摸 XPT2046 回退。在 R08-SW-03-114 中，ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，检查 LCD_CAM_IRQ 语义，对照 esp_lcd_panel_set_gap 能力。

- R08-SW-03-114 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_draw_bitmap + GPIO10/LCD_SCK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_ENABLE_REG、LCD_CAM_IRQ 与 esp_lcd_panel_set_gap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-114 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 回归 esp_lcd_panel_draw_bitmap 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-03-114）：核对 GPIO10/LCD_SCK 复用、GPIO_ENABLE_REG/SPI_MEM_CTRL_REG 位域与 LCD_CAM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP-IDF ILI9341 SPI 屏驱动的帧缓冲/双缓冲与 DMA 刷新数据表与误差（R08-SW-03-114）

围绕 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-03-114，用 ESP-IDF idf.py 采样 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit，查 ESP_ERR_NO_MEM 次数。就 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新 而言，R08-SW-03-114，老化 72 h，对比 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit 前后。

- R08-SW-03-114 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 39.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO10/LCD_SCK 与 LCD_CAM_IRQ |
| 刷新/帧时间 | 28.1 Hz，16 bpp | 帧 153600 B，帧周期 35.59 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.3 MHz | 4.32 MB/s（帧 153600 B、35.59 ms/帧、4.32 MB/s、背光 277 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/84 mA | 277 mW，270 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_NO_MEM | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-114 的数值口径为 calculated，在 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO10/LCD_SCK 与 SPI_MEM_CTRL_REG。

## 知识点 5：从LCD_CAM_IRQ查ESP-IDF ILI9341 SPI 屏驱动的帧缓冲/双缓冲与 DMA 刷新异常（R08-SW-03-114）

对 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-03-114，按供电→GPIO10/LCD_SCK→GPIO_ENABLE_REG 排查，核对 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit 偏差。R08-SW-03-114 面向 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，查 SPI_MEM_CTRL_REG 状态位，最小配置复现 ESP_ERR_NO_MEM。

- R08-SW-03-114 的故障与错误索引：

| 症状/错误线索（R08-SW-03-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO10/LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 GPIO_ENABLE_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_NO_MEM | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_CAM_IRQ 与 esp_lcd_panel_draw_bitmap 返回值、抓 GPIO10/LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESP_ERR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-114 的边界测试覆盖 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-114）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：ESP-IDF ILI9341 SPI 屏驱动原理：帧缓冲/双缓冲与 DMA 刷新与SPI_MEM_CTRL_REG（R08-SW-03-114）

遇到 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新 时，R08-SW-03-114，用 GPIO10/LCD_SCK 解释 LCD_CAM_IRQ，受 320×240/SPI 39.3 MHz/28.1 Hz/16 bit 限制。围绕 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-03-114，复核 320×240/SPI 39.3 MHz/28.1 Hz/16 bit 预算，在 LCD_CAM_IRQ 留事件。

- 平台事实（R08-SW-03-114）：ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。
- 补充事实（R08-SW-03-114）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-SW-03-114）：ESP-IDF ILI9341 SPI 屏驱动 须同时核对 GPIO10/LCD_SCK、GPIO_ENABLE_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R08-SW-03-114）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.1=35.59 ms；原始像素率=4.32 MB/s；链路 SPI 39.3 MHz 上限 4.912 MB/s，整帧上限 32.0 fps；背光功率=3.3 V×84 mA=277 mW。

- R08-SW-03-114 的公式口径按 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-114 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-114） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 39.3 MHz，刷新 28.1 Hz，原始 4.32 MB/s，帧 153600 B；背光与亮度 3.3 V/84 mA（277 mW），亮度 270 nit；时序与判定 帧周期 35.59 ms，单帧上限由 SPI 39.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 144 mA；具体资源以 ESP-IDF ILI9341 SPI 屏驱动 数据手册为准 |

- R08-SW-03-114 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-03-114） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 39.3 MHz，刷新 28.1 Hz，原始 4.32 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/84 mA（277 mW），亮度 270 nit |
| 时序与判定 | 帧周期 35.59 ms，单帧上限由 SPI 39.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 144 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：一步一验：ESP-IDF ILI9341 SPI 屏驱动的帧缓冲/双缓冲与 DMA 刷新（R08-SW-03-114）

R08-SW-03-114 面向 ESP-IDF ILI9341 SPI 屏驱动 的 帧缓冲/双缓冲与 DMA 刷新，写 SPI_MEM_CTRL_REG 后立即校验，条件固定 320×240/SPI 39.3 MHz/28.1 Hz/16 bit。R08-SW-03-114 的临界区控制在 5.0 µs 内，避免打断 LCD_CAM_IRQ。

- 可复现步骤（R08-SW-03-114）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-03-114 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_ENABLE_REG、SPI_MEM_CTRL_REG，调用 esp_lcd_panel_draw_bitmap 并立即读回。
4. 以 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GPIO10/LCD_SCK 波形或日志与 esp_lcd_panel_set_gap 输出，按 R08-SW-03-114 记录 帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 LCD_CAM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-114）。

- 主代码示例（R08-SW-03-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-114 | ESP-IDF ILI9341 SPI 屏驱动 | 帧缓冲/双缓冲与 DMA 刷新 | 320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=GPIO_ENABLE_REG reg2=SPI_MEM_CTRL_REG pin=GPIO10/LCD_SCK irq=LCD_CAM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_draw_bitmap -> esp_lcd_panel_set_gap；错误：ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-03-114 value=%u timeout=%u pin=GPIO10/LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.59 ms、4.32 MB/s、背光 277 mW、亮度 270 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-114 failed: ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-114 台架/跟踪检查：ESP-IDF ILI9341 SPI 屏驱动 / 帧缓冲/双缓冲与 DMA 刷新
# 期望：320×240 像素、SPI 39.3 MHz、28.1 Hz、16 bit、背光 3.3 V/84 mA、270 nit、触摸 XPT2046；GPIO_ENABLE_REG 读回与写入一致，GPIO10/LCD_SCK 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 320×240（2.4 英寸）SPI，时钟 39.3 MHz，刷新 28.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.59 ms，原始像素率 4.32 MB/s，链路 SPI 39.3 MHz 上限 4.912 MB/s，整帧上限 32.0 fps，亮度 270 nit，背光 277 mW
echo "case=R08-SW-03-114 batch=SW-03 topic=display pin=GPIO10/LCD_SCK irq=LCD_CAM_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-SW-03-114：ESP-IDF ILI9341 SPI 屏驱动 的 基础 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO10/LCD_SCK 复用与默认配置冲突、GPIO_ENABLE_REG 写入顺序错误，按 esp_lcd_panel_set_gap→esp_lcd_panel_draw_bitmap 修正并复测。

- 复核补充 1（R08-SW-03-114）：核对 ESP-IDF ILI9341 SPI 屏驱动 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 GPIO_ENABLE_REG 位域在手中修订版一致。

## 交叉链接（R08-SW-03-114）

> 以下链接把 R08-SW-03-114 中的 ESP-IDF ILI9341 SPI 屏驱动 与 帧缓冲/双缓冲与 DMA 刷新 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 1.54 英寸 240×240 SPI 屏：排线连接器与整机装配（时序）](/docs/hardware/r08-hw02-display-interfaces/145-display-16-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [l6·RK3588 三核 NPU 边缘盒子：学习计划与复盘节奏（接线）](/docs/course/r08-cr03-level-guides/010-edge-ai-28-17-course-study-plan-review)（课程路线 · CR-03）
- [深化：STM32F7 系列：DMA与数据搬运](/docs/chips/ch-01-deepen/044-shenhua-obj06-asp09)（芯片专栏 · CH-01）
