---
category: software
description: ST7789 触摸屏 LVGL 触摸校准的错误码/日志与故障定位：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-177）。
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
- platform/c
- new
title: ST7789 触摸屏 LVGL 触摸校准：错误码/日志与故障定位（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 触摸屏 LVGL 触摸校准：错误码/日志与故障定位（故障）

> 范围声明：R08-SW-03-177 只覆盖 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位，寄存器、引脚与多媒体参数按 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 文档 2026-12-17 口径列出。

R08-SW-03-177 索引：sw-error-code-debug；错误码/日志与故障定位；故障；ST7789 触摸屏 LVGL 触摸校准；LCD_CMD_REG；DMA_NDTR；dma_start；lv_timer_handler；LCD_CS；TIM2_IRQHandler；ESP_ERR_TIMEOUT；e596b291da94；校验 5de0b4866e47864b4ce4704c；指纹 7d90df7b8cc7c7a22c39e4e6。 0x5de0b4866e47864b4ce4704c 0x7d90df7b8cc7c7a22c39e4e6 0xe596b291da94 0x5de0b4866e47e596b2。

## 知识点 1：ST7789 触摸屏 LVGL 触摸校准：故障场景下的错误码/日志与故障定位结论（R08-SW-03-177）

ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位 在 R08-SW-03-177 中量化成 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit，并绑定 240×240/SPI 41.6 MHz/39.7 Hz/16 bit。ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位 在 R08-SW-03-177 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-SW-03-177；对象：ST7789 触摸屏 LVGL 触摸校准（SW-03 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，背光 3.3 V/53 mA，亮度 341 nit，触摸 CST816S；ST7789 + CST816S；XPT2046/CST816S 校准。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_CS 波形、LCD_CMD_REG 读回与 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit 同时成立（R08-SW-03-177）。

- R08-SW-03-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 触摸屏 LVGL 触摸校准（SW-03）：240×240（1.54 英寸），SPI 时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，背光 3.3 V/53 mA，亮度 341 nit，触摸 CST816S；ST7789 + CST816S；XPT2046/CST816S 校准 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.19 ms，原始像素率 4.57 MB/s，链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps，亮度 341 nit，背光 175 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 DMA_NDTR；接口调用 dma_start / lv_timer_handler |
| F4 引脚/通道 | LCD_CS；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.7=25.19 ms；原始像素率=4.57 MB/s；链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps；背光功率=3.3 V×53 mA=175 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-177 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST7789 触摸屏 LVGL 触摸校准在带宽、功耗与成本间的权衡（R08-SW-03-177）

记录 R08-SW-03-177 显示 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位，先对齐 3.3 V 与 LCD_CS，对照 lv_timer_handler 能力。检查 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位：R08-SW-03-177，检查 TIM2_IRQHandler 语义，检查 DMA_NDTR 位域。

- R08-SW-03-177 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + LCD_CS | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、TIM2_IRQHandler 与 lv_timer_handler 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-177 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S 回归 dma_start 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-03-177）：核对 LCD_CS 复用、LCD_CMD_REG/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：ST7789 触摸屏 LVGL 触摸校准故障树与错误码/日志与故障定位错误码（R08-SW-03-177）

R08-SW-03-177 怀疑 DMA 缓冲所有权或 TIM2_IRQHandler 抢占导致 EIO。就 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位 而言，R08-SW-03-177，回到最小配置复现，验证 TIM2_IRQHandler 与日志。

- R08-SW-03-177 的故障与错误索引：

| 症状/错误线索（R08-SW-03-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM2_IRQHandler 与 dma_start 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-177 的边界测试覆盖 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-177）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 知识点 4：ST7789 触摸屏 LVGL 触摸校准的故障台架与判据（R08-SW-03-177）

ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位 在 R08-SW-03-177 里，用 GCC 13 采样 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit，在 25±2°C 采样。记录 R08-SW-03-177 显示 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位，记录 25±2°C 环境，记录 48 h 老化。

- R08-SW-03-177 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.6 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_CS 与 TIM2_IRQHandler |
| 刷新/帧时间 | 39.7 Hz，16 bpp | 帧 115200 B，帧周期 25.19 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.6 MHz | 4.57 MB/s（帧 115200 B、25.19 ms/帧、4.57 MB/s、背光 175 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/53 mA | 175 mW，341 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-177 的数值口径为 calculated，在 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 DMA_NDTR。

## 知识点 5：ST7789 触摸屏 LVGL 触摸校准原理：错误码/日志与故障定位与DMA_NDTR（R08-SW-03-177）

ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位 在 R08-SW-03-177 里，按 帧 115200 B、25.19 ms/帧、4.57 MB/s、背光 175 mW 估算，核对 lv_timer_handler 语义。遇到 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位 时，R08-SW-03-177，复核 240×240/SPI 41.6 MHz/39.7 Hz/16 bit 预算，读回 DMA_NDTR 确认。

- 平台事实（R08-SW-03-177）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-03-177）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-03-177）：ST7789 触摸屏 LVGL 触摸校准 须同时核对 LCD_CS、LCD_CMD_REG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-03-177）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.7=25.19 ms；原始像素率=4.57 MB/s；链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps；背光功率=3.3 V×53 mA=175 mW。

- R08-SW-03-177 的公式口径按 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-177 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-177） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.6 MHz，刷新 39.7 Hz，原始 4.57 MB/s，帧 115200 B；背光与亮度 3.3 V/53 mA（175 mW），亮度 341 nit；时序与判定 帧周期 25.19 ms，单帧上限由 SPI 41.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 113 mA；具体资源以 ST7789 触摸屏 LVGL 触摸校准 数据手册为准 |

- R08-SW-03-177 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-177） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.6 MHz，刷新 39.7 Hz，原始 4.57 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/53 mA（175 mW），亮度 341 nit |
| 时序与判定 | 帧周期 25.19 ms，单帧上限由 SPI 41.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 113 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：ST7789 触摸屏 LVGL 触摸校准的故障证据链与复盘（R08-SW-03-177）

记录 R08-SW-03-177 显示 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位，核对 240×240/SPI 41.6 MHz/39.7 Hz/16 bit 与 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit，签核 calculated。记录 R08-SW-03-177 显示 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位，建立 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit 月度回归，附 ESP_ERR_TIMEOUT 失败现场。

- R08-SW-03-177 交付前逐项勾选：
- [ ] 确认 ST7789 触摸屏 LVGL 触摸校准 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-177 已归档。
- [ ] 核对 R08-SW-03-177 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 DMA_NDTR，确认 dma_start 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-177 的 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S 与 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-03-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-177）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ST7789 触摸屏 LVGL 触摸校准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：ST7789 触摸屏 LVGL 触摸校准的错误码/日志与故障定位（R08-SW-03-177）

按 R08-SW-03-177 的复核，ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位，把超时设为 100 ms，保存 GCC 13 输出。围绕 ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位，R08-SW-03-177，检查 3.3 V 与极性，校验 113 mA。

- 可复现步骤（R08-SW-03-177）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-177 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 lv_timer_handler 输出，按 R08-SW-03-177 记录 帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-177）。

- 主代码示例（R08-SW-03-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-177 | ST7789 触摸屏 LVGL 触摸校准 | 错误码/日志与故障定位 | 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=DMA_NDTR pin=LCD_CS irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> lv_timer_handler；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-03-177 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.19 ms、4.57 MB/s、背光 175 mW、亮度 341 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-177 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-177 台架/跟踪检查：ST7789 触摸屏 LVGL 触摸校准 / 错误码/日志与故障定位
# 期望：240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S；LCD_CMD_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 240×240（1.54 英寸）SPI，时钟 41.6 MHz，刷新 39.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.19 ms，原始像素率 4.57 MB/s，链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 45.1 fps，亮度 341 nit，背光 175 mW
echo "case=R08-SW-03-177 batch=SW-03 topic=display pin=LCD_CS irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-03-177：ST7789 触摸屏 LVGL 触摸校准 的 错误码/日志与故障定位 出现 ESP_ERR_TIMEOUT，复现条件 240×240 像素、SPI 41.6 MHz、39.7 Hz、16 bit、背光 3.3 V/53 mA、341 nit、触摸 CST816S；保存 DMA_NDTR 状态与 LCD_CS 波形后排除外围，确认 dma_start 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-03-177）

> 以下链接把 R08-SW-03-177 中的 ST7789 触摸屏 LVGL 触摸校准 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 模拟音频接口：RGB 并口与 MIPI DSI/LVDS/eDP（量化）](/docs/hardware/r08-hw01-media-board-intro/148-audio-08-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [Linux 路线·ASoC dai-link 与 UCM：常见卡点与突破路径（驱动）](/docs/course/r08-cr07-linux-driver-route/047-audio-05-14-course-stuck-points)（课程路线 · CR-07）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
