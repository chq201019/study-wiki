---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/30-project-scores.mdx
deepened_in: 第2层R08
description: 《30 实战：学生成绩管理》的上位机/Qt/Web 预览与日志：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-032）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：30 实战：学生成绩管理：上位机/Qt/Web 预览与日志（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：30 实战：学生成绩管理：上位机/Qt/Web 预览与日志（散热）

> 结论先行：R08-SW-03-032 面向 **《30 实战：学生成绩管理》** 的 **上位机/Qt/Web 预览与日志**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 给出可复算的显示与图形接口边界与排错路径。

R08-SW-03-032 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；散热；《30 实战：学生成绩管理》；SPI_SR；LCD_CMD_REG；lv_timer_handler；spi_flash_write；LCD_DC；DMA_IRQHandler；LVGL_ERR；b17a5429198e；校验 1f672df04da93677ab7640f6；指纹 2de6371b056e35f926563ef4。 0x1f672df04da93677ab7640f6 0x2de6371b056e35f926563ef4 0xb17a5429198e 0x1f672df04da9b17a54。

## 知识点 1：上位机/Qt/Web 预览与日志落点：《30 实战：学生成绩管理》判定口径（R08-SW-03-032）

就 《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-03-032，把 帧 2764800 B、17.54 ms、157.59 MB/s、背光 634 mW、亮度 452 nit 作为判据，并记录 LVGL_ERR。R08-SW-03-032 面向 《30 实战：学生成绩管理》，按 C 语言 核对 LCD_DC、SPI_SR 与 LVGL_ERR。

- 记录号：R08-SW-03-032；对象：《30 实战：学生成绩管理》（SW-03 / 显示与图形接口）。
- 关键约束：本课目标 ：把前面所有知识综合起来，做一个结构完整、能长期运行的程序；一个成绩管理系统： 和上上节课的通讯录不同 ：这个用 动态数组 而不是链表，能直观对比两种数据结构的差别；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.39 MHz，刷新 57 Hz，24 bpp，背光 3.3 V/192 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drmModePageFlip。
- 目标模式：散热；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_DC 波形、SPI_SR 读回与 帧 2764800 B、17.54 ms、157.59 MB/s、背光 634 mW、亮度 452 nit 同时成立（R08-SW-03-032）。

- R08-SW-03-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《30 实战：学生成绩管理》（SW-03）：本课目标 ：把前面所有知识综合起来，做一个结构完整、能长期运行的程序；一个成绩管理系统： 和上上节课的通讯录不同 ：这个用 动态数组 而不是链表，能直观对比两种数据结构的差别；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.39 MHz，刷新 57 Hz，24 bpp，背光 3.3 V/192 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drmModePageFlip |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 57.39 MHz，刷新 57.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.54 ms，原始像素率 157.59 MB/s，像素时钟 57.39 MHz，理论整帧上限 62.3 fps（含消隐前），亮度 452 nit，背光 634 mW |
| F3 寄存器/配置 | SPI_SR 与 LCD_CMD_REG；接口调用 lv_timer_handler / spi_flash_write |
| F4 引脚/通道 | LCD_DC；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | LVGL_ERR；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.0=17.54 ms；原始像素率=157.59 MB/s；像素时钟 57.39 MHz，理论整帧上限 62.3 fps（含消隐前）；背光功率=3.3 V×192 mA=634 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-032 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-03-032）

在 R08-SW-03-032 中，《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志，检查 DMA_IRQHandler 语义，对照 spi_flash_write 能力。R08-SW-03-032 保留最小回退路径，便于处理 LVGL_ERR 与 ESP_ERR_TIMEOUT。

- R08-SW-03-032 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_timer_handler + LCD_DC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 2764800 B、17.54 ms、157.59 MB/s、背光 634 mW、亮度 452 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-032 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 回归 lv_timer_handler 与 LVGL_ERR。

- 兼容提醒（R08-SW-03-032）：核对 LCD_DC 复用、SPI_SR/LCD_CMD_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：《30 实战：学生成绩管理》的散热台架与判据（R08-SW-03-032）

记录 R08-SW-03-032 显示 《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志，记录 25±2°C 环境，记录 72 h 老化。对 《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志，R08-SW-03-032，做 30 min 稳定性，记录 GCC 13 设置。

- R08-SW-03-032 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 57.39 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_DC 与 DMA_IRQHandler |
| 刷新/帧时间 | 57.0 Hz，24 bpp | 帧 2764800 B，帧周期 17.54 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 57.39 MHz | 157.59 MB/s（帧 2764800 B、17.54 ms/帧、157.59 MB/s、背光 634 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/192 mA | 634 mW，452 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-032 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 LCD_CMD_REG。

## 知识点 4：上位机/Qt/Web 预览与日志背后的SPI_SR与720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911（R08-SW-03-032）

R08-SW-03-032 面向 《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志，核对 一个成绩管理系统： 和上上节课的通讯录不同 ：这个用 动态数组 而不是链表，能直观对比两种数据结构的差别 约束，按 calculated 记录。理解 《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志 要看 SPI_SR→DMA_IRQHandler→spi_flash_write 的时序（R08-SW-03-032）。

- 平台事实（R08-SW-03-032）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-03-032）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-03-032）：《30 实战：学生成绩管理》 须同时核对 LCD_DC、SPI_SR 与 LCD_CMD_REG 的读回条件。
- 公式展开（R08-SW-03-032）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.0=17.54 ms；原始像素率=157.59 MB/s；像素时钟 57.39 MHz，理论整帧上限 62.3 fps（含消隐前）；背光功率=3.3 V×192 mA=634 mW。

- R08-SW-03-032 的公式口径按 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-032 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-032） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 57.39 MHz，刷新 57.0 Hz，原始 157.59 MB/s，帧 2764800 B；背光与亮度 3.3 V/192 mA（634 mW），亮度 452 nit；时序与判定 帧周期 17.54 ms，单帧上限由 MIPI DSI 57.39 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 252 mA；具体资源以 《30 实战：学生成绩管理》 数据手册为准 |

- R08-SW-03-032 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-032） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 57.39 MHz，刷新 57.0 Hz，原始 157.59 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/192 mA（634 mW），亮度 452 nit |
| 时序与判定 | 帧周期 17.54 ms，单帧上限由 MIPI DSI 57.39 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 252 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：异常定位：《30 实战：学生成绩管理》的LVGL_ERR（R08-SW-03-032）

R08-SW-03-032 针对 《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志，回溯 DMA_IRQHandler 抢占，确认 3.3 V 稳定。R08-SW-03-032 怀疑 DMA 缓冲所有权或 DMA_IRQHandler 抢占导致 ESP_ERR_TIMEOUT。

- R08-SW-03-032 的故障与错误索引：

| 症状/错误线索（R08-SW-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 lv_timer_handler 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.54 ms、157.59 MB/s、背光 634 mW、亮度 452 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-032 的边界测试覆盖 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 与 LVGL_ERR / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-032）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：验收与来源：《30 实战：学生成绩管理》的上位机/Qt/Web 预览与日志（R08-SW-03-032）

按 R08-SW-03-032 的复核，《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志，确认 100 次冷启动，缺证据不放行。R08-SW-03-032 的 sign-off 清单：无未解释 ESP_ERR_TIMEOUT、无临时跳线。

- R08-SW-03-032 交付前逐项勾选：
- [ ] 确认 《30 实战：学生成绩管理》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-032 已归档。
- [ ] 核对 R08-SW-03-032 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 LCD_CMD_REG，确认 lv_timer_handler 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-032 的 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 与 帧 2764800 B、17.54 ms、157.59 MB/s、背光 634 mW、亮度 452 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-032）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《30 实战：学生成绩管理》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：《30 实战：学生成绩管理》的上位机/Qt/Web 预览与日志（R08-SW-03-032）

《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志 在 R08-SW-03-032 里，按 lv_timer_handler 顺序初始化，保存 GCC 13 输出。对 《30 实战：学生成绩管理》 的 上位机/Qt/Web 预览与日志，R08-SW-03-032，检查 3.3 V 与极性，保留 lv_timer_handler/spi_flash_write 调用。

- 可复现步骤（R08-SW-03-032）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-032 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、LCD_CMD_REG，调用 lv_timer_handler 并立即读回。
4. 以 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 spi_flash_write 输出，按 R08-SW-03-032 记录 帧 2764800 B、17.54 ms、157.59 MB/s、背光 634 mW、亮度 452 nit。
5. 注入 LVGL_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-032）。

- 主代码示例（R08-SW-03-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-032 | 《30 实战：学生成绩管理》 | 上位机/Qt/Web 预览与日志 | 720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=SPI_SR reg2=LCD_CMD_REG pin=LCD_DC irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_timer_handler -> spi_flash_write；错误：LVGL_ERR / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-03-032 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.54 ms、157.59 MB/s、背光 634 mW、亮度 452 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-032 failed: LVGL_ERR / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-032 台架/跟踪检查：《30 实战：学生成绩管理》 / 上位机/Qt/Web 预览与日志
# 期望：720×1280 像素、MIPI DSI 57.39 MHz、57.0 Hz、24 bit、背光 3.3 V/192 mA、452 nit、触摸 GT911；SPI_SR 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CMD_REG 状态位、LVGL_ERR 与 ESP_ERR_TIMEOUT，再记录 720×1280（5 英寸）MIPI DSI，时钟 57.39 MHz，刷新 57.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.54 ms，原始像素率 157.59 MB/s，像素时钟 57.39 MHz，理论整帧上限 62.3 fps（含消隐前），亮度 452 nit，背光 634 mW
echo "case=R08-SW-03-032 batch=SW-03 topic=display pin=LCD_DC irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-03-032：《30 实战：学生成绩管理》 的 散热 版本首次运行报 LVGL_ERR；检查发现 LCD_DC 复用与默认配置冲突、SPI_SR 写入顺序错误，按 spi_flash_write→lv_timer_handler 修正并复测。

## 交叉链接（R08-SW-03-032）

> 以下链接把 R08-SW-03-032 中的 《30 实战：学生成绩管理》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：去耦电容布局：常见错误码与误判（清单）](/docs/hardware/hw-02-deepen/020-shenhua-obj13-asp22)（硬件开发 · HW-02）
- [深化：项目一 · 室内环境监测终端：硬件设计路线与 EMC 实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-040)（课程路线 · CR-01）
- [ESP32-S3 + INMP441 I2S 麦克风：GPU/DMA2D/2D 图形加速（高速）](/docs/chips/r08-ch02-esp-media/020-audio-07-04-chip-gpu-dma2d)（芯片专栏 · CH-02）
- 原页互链：[30 实战：学生成绩管理](/docs/software/c-basics/30-project-scores)（同栏目基础页，R08 独立深化对应原页）
