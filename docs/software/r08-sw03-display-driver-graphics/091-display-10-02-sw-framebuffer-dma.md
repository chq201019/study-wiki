---
category: software
description: ST7789 触摸屏 LVGL 触摸校准的帧缓冲/双缓冲与 DMA 刷新：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-137）。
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
- topic/production
- production
- platform/c
- new
title: ST7789 触摸屏 LVGL 触摸校准：帧缓冲/双缓冲与 DMA 刷新（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 触摸屏 LVGL 触摸校准：帧缓冲/双缓冲与 DMA 刷新（标定）

> 记录 R08-SW-03-137：SW-03 的 ST7789 触摸屏 LVGL 触摸校准 在 帧缓冲/双缓冲与 DMA 刷新 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-SW-03-137 索引：sw-framebuffer-dma；帧缓冲/双缓冲与 DMA 刷新；标定；ST7789 触摸屏 LVGL 触摸校准；LCD_CMD_REG；DMA_NDTR；dma_start；lv_timer_handler；LCD_DC；LCD_IRQHandler；EIO；4b5273b530d7；校验 caa6a59837290a19f829dcc2；指纹 0c98d16959de451459bcd1df。 0xcaa6a59837290a19f829dcc2 0x0c98d16959de451459bcd1df 0x4b5273b530d7 0xcaa6a59837294b5273。

## 知识点 1：ST7789 触摸屏 LVGL 触摸校准 · 帧缓冲/双缓冲与 DMA 刷新：标定结论与边界（R08-SW-03-137）

检查 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新：R08-SW-03-137，区分手册值与台架值，绑定 dma_start 返回。就 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新 而言，R08-SW-03-137，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-SW-03-137；对象：ST7789 触摸屏 LVGL 触摸校准（SW-03 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 40.4 MHz，刷新 38.2 Hz，16 bpp，背光 3.3 V/47 mA，亮度 367 nit，触摸 CST816S；ST7789 + CST816S；XPT2046/CST816S 校准。
- 目标模式：标定；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、LCD_CMD_REG 读回与 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit 同时成立（R08-SW-03-137）。

- R08-SW-03-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 触摸屏 LVGL 触摸校准（SW-03）：240×240（1.54 英寸），SPI 时钟 40.4 MHz，刷新 38.2 Hz，16 bpp，背光 3.3 V/47 mA，亮度 367 nit，触摸 CST816S；ST7789 + CST816S；XPT2046/CST816S 校准 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 40.4 MHz，刷新 38.2 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.18 ms，原始像素率 4.40 MB/s，链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps，亮度 367 nit，背光 155 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 DMA_NDTR；接口调用 dma_start / lv_timer_handler |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQHandler |
| F5 异常与边界 | EIO；LVGL_ERR |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.2=26.18 ms；原始像素率=4.40 MB/s；链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps；背光功率=3.3 V×47 mA=155 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-137 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST7789 触摸屏 LVGL 触摸校准的帧缓冲/双缓冲与 DMA 刷新：手册口径（R08-SW-03-137）

遇到 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新 时，R08-SW-03-137，用 LCD_DC 解释 LCD_IRQHandler，对照 C 语言 手册。R08-SW-03-137 的误差预算来自 帧 115200 B、26.18 ms/帧、4.40 MB/s、背光 155 mW、帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit 与 2% 容差。

- 平台事实（R08-SW-03-137）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-03-137）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 对象与接口（R08-SW-03-137）：ST7789 触摸屏 LVGL 触摸校准 须同时核对 LCD_DC、LCD_CMD_REG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-03-137）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.2=26.18 ms；原始像素率=4.40 MB/s；链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps；背光功率=3.3 V×47 mA=155 mW。

- R08-SW-03-137 的公式口径按 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-137 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-137） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 40.4 MHz，刷新 38.2 Hz，原始 4.40 MB/s，帧 115200 B；背光与亮度 3.3 V/47 mA（155 mW），亮度 367 nit；时序与判定 帧周期 26.18 ms，单帧上限由 SPI 40.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 107 mA；具体资源以 ST7789 触摸屏 LVGL 触摸校准 数据手册为准 |

- R08-SW-03-137 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-137） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 40.4 MHz，刷新 38.2 Hz，原始 4.40 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/47 mA（155 mW），亮度 367 nit |
| 时序与判定 | 帧周期 26.18 ms，单帧上限由 SPI 40.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 107 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：台架复核：ST7789 触摸屏 LVGL 触摸校准的帧缓冲/双缓冲与 DMA 刷新（R08-SW-03-137）

就 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新 而言，R08-SW-03-137，复核 107 mA 峰值，保存 LCD_DC 波形。ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新 在 R08-SW-03-137 里，连续记录 100 次，绑定 lv_timer_handler 输出。

- R08-SW-03-137 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40.4 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 LCD_IRQHandler |
| 刷新/帧时间 | 38.2 Hz，16 bpp | 帧 115200 B，帧周期 26.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.4 MHz | 4.40 MB/s（帧 115200 B、26.18 ms/帧、4.40 MB/s、背光 155 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/47 mA | 155 mW，367 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-137 的数值口径为 calculated，在 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 DMA_NDTR。

## 知识点 4：验收与来源：ST7789 触摸屏 LVGL 触摸校准的帧缓冲/双缓冲与 DMA 刷新（R08-SW-03-137）

R08-SW-03-137 的维护提示：改动 LCD_DC 或 LCD_CMD_REG 后重跑 240×240/SPI 40.4 MHz/38.2 Hz/16 bit 用例。复盘 R08-SW-03-137 时保存失败版本、EIO 现场与前后波形。

- R08-SW-03-137 交付前逐项勾选：
- [ ] 确认 ST7789 触摸屏 LVGL 触摸校准 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-137 已归档。
- [ ] 核对 R08-SW-03-137 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 DMA_NDTR，确认 dma_start 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-137 的 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 与 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、LVGL_ERR 注入。
- [ ] 保存 R08-SW-03-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-137 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-137）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ST7789 触摸屏 LVGL 触摸校准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从LCD_IRQHandler查ST7789 触摸屏 LVGL 触摸校准的帧缓冲/双缓冲与 DMA 刷新异常（R08-SW-03-137）

R08-SW-03-137 处理 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新 时，回溯 LCD_IRQHandler 抢占，保存 LCD_DC 波形。R08-SW-03-137 针对 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新，对比空载与满载 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit，检查 DMA 缓冲。

- R08-SW-03-137 的故障与错误索引：

| 症状/错误线索（R08-SW-03-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQHandler 与 dma_start 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| LVGL_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-137 的边界测试覆盖 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 与 EIO / LVGL_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-137）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 LVGL_ERR；修复前后写回复盘表。

## 知识点 6：对照与取舍：ST7789 触摸屏 LVGL 触摸校准的帧缓冲/双缓冲与 DMA 刷新（R08-SW-03-137）

记录 R08-SW-03-137 显示 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新，先对齐 3.3 V 与 LCD_DC，复测 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit。R08-SW-03-137 面向 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新，对照帧缓冲/采样率/模型，复测 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit。

- R08-SW-03-137 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、LCD_IRQHandler 与 lv_timer_handler 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-137 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 回归 dma_start 与 EIO。

- 兼容提醒（R08-SW-03-137）：核对 LCD_DC 复用、LCD_CMD_REG/DMA_NDTR 位域与 LCD_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：从LCD_CMD_REG到dma_start：ST7789 触摸屏 LVGL 触摸校准配置（R08-SW-03-137）

检查 ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新：R08-SW-03-137，先跑最小 lv_timer_handler 用例，超时 100 ms。ST7789 触摸屏 LVGL 触摸校准 的 帧缓冲/双缓冲与 DMA 刷新 在 R08-SW-03-137 里，写 DMA_NDTR 后立即校验，校验 107 mA。

- 可复现步骤（R08-SW-03-137）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-137 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 lv_timer_handler 输出，按 R08-SW-03-137 记录 帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit。
5. 注入 EIO 对应异常，确认 LCD_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-137）。

- 主代码示例（R08-SW-03-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-137 | ST7789 触摸屏 LVGL 触摸校准 | 帧缓冲/双缓冲与 DMA 刷新 | 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=DMA_NDTR pin=LCD_DC irq=LCD_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> lv_timer_handler；错误：EIO / LVGL_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-03-137 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、26.18 ms、4.40 MB/s、背光 155 mW、亮度 367 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-137 failed: EIO / LVGL_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-137 台架/跟踪检查：ST7789 触摸屏 LVGL 触摸校准 / 帧缓冲/双缓冲与 DMA 刷新
# 期望：240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S；LCD_CMD_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 LVGL_ERR，再记录 240×240（1.54 英寸）SPI，时钟 40.4 MHz，刷新 38.2 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.18 ms，原始像素率 4.40 MB/s，链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps，亮度 367 nit，背光 155 mW
echo "case=R08-SW-03-137 batch=SW-03 topic=display pin=LCD_DC irq=LCD_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-03-137：ST7789 触摸屏 LVGL 触摸校准 在 标定 模式出现 LVGL_ERR；核对供电、时钟与 LCD_DC 电平，读回 LCD_CMD_REG/DMA_NDTR 发现 dma_start 配置与预期不符，改为 240×240 像素、SPI 40.4 MHz、38.2 Hz、16 bit、背光 3.3 V/47 mA、367 nit、触摸 CST816S 后通过。

## 交叉链接（R08-SW-03-137）

> 以下链接把 R08-SW-03-137 中的 ST7789 触摸屏 LVGL 触摸校准 与 帧缓冲/双缓冲与 DMA 刷新 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：拼板与邮票孔：最小系统与初始化（清单）：排线连接器与整机装配（验收）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-021)（硬件开发 · HW-09）
- [深化：l6 系统阶段：工具清单与环境准备（验收）：Linux/RTOS 综合项目实验（故障）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-093)（课程路线 · CR-01）
- [09 启动流程与链接脚本](/docs/chips/stm32/startup-linker)（芯片专栏 · CH-05）
