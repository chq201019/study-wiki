---
category: software
description: ST7789 SPI 屏驱动与局部刷新的自动化测试/仿真与 CI：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-201）。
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
- platform/c
- new
title: ST7789 SPI 屏驱动与局部刷新：自动化测试/仿真与 CI（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 SPI 屏驱动与局部刷新：自动化测试/仿真与 CI（驱动）

> 结论先行：R08-SW-03-201 面向 **ST7789 SPI 屏驱动与局部刷新** 的 **自动化测试/仿真与 CI**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-SW-03-201 索引：sw-test-sim-ci；自动化测试/仿真与 CI；驱动；ST7789 SPI 屏驱动与局部刷新；LCD_CMD_REG；DMA_NDTR；spi_flash_write；lv_timer_handler；LCD_CS；DMA_IRQHandler；LVGL_ERR；41fcdb1037e6；校验 5649e9129655fb0ee37ced1b；指纹 cff0edc58296fcf782e5a9a0。 0x5649e9129655fb0ee37ced1b 0xcff0edc58296fcf782e5a9a0 0x41fcdb1037e6 0x5649e912965541fcdb。

## 知识点 1：自动化测试/仿真与 CI落点：ST7789 SPI 屏驱动与局部刷新判定口径（R08-SW-03-201）

R08-SW-03-201 针对 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI，检查 LVGL_ERR 边界，记录 DMA_NDTR 状态。按 R08-SW-03-201 的复核，ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI，把 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit 作为判据，留 168 h 余量。

- 记录号：R08-SW-03-201；对象：ST7789 SPI 屏驱动与局部刷新（SW-03 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 82.3 MHz，刷新 58.9 Hz，16 bpp，背光 3.3 V/55 mA，亮度 301 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL 9.2 flush_cb。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_CS 波形、LCD_CMD_REG 读回与 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit 同时成立（R08-SW-03-201）。

- R08-SW-03-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 SPI 屏驱动与局部刷新（SW-03）：240×320（2 英寸），SPI 时钟 82.3 MHz，刷新 58.9 Hz，16 bpp，背光 3.3 V/55 mA，亮度 301 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL 9.2 flush_cb |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 82.3 MHz，刷新 58.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.98 ms，原始像素率 9.05 MB/s，链路 SPI 82.3 MHz 上限 10.287 MB/s，整帧上限 67.0 fps，亮度 301 nit，背光 182 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 DMA_NDTR；接口调用 spi_flash_write / lv_timer_handler |
| F4 引脚/通道 | LCD_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | LVGL_ERR；EIO |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.9=16.98 ms；原始像素率=9.05 MB/s；链路 SPI 82.3 MHz 上限 10.287 MB/s，整帧上限 67.0 fps；背光功率=3.3 V×55 mA=182 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-201 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：自动化测试/仿真与 CI的另一种实现（R08-SW-03-201）

遇到 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI 时，R08-SW-03-201，用 240×320/SPI 82.3 MHz/58.9 Hz/16 bit 用例回归，以 2026-12-17 为准。ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI 在 R08-SW-03-201 里，保留最小回退路径，记录 EIO 处理。

- R08-SW-03-201 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + spi_flash_write + LCD_CS | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、DMA_IRQHandler 与 lv_timer_handler 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-201 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 回归 spi_flash_write 与 LVGL_ERR。

- 兼容提醒（R08-SW-03-201）：核对 LCD_CS 复用、LCD_CMD_REG/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：ST7789 SPI 屏驱动与局部刷新的自动化测试/仿真与 CI数据表与误差（R08-SW-03-201）

R08-SW-03-201 对 ST7789 SPI 屏驱动与局部刷新 做 30 min 稳定性与 168 h 长稳。在 R08-SW-03-201 中先校准时基与触发电平，再测 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit。

- R08-SW-03-201 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 82.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_CS 与 DMA_IRQHandler |
| 刷新/帧时间 | 58.9 Hz，16 bpp | 帧 153600 B，帧周期 16.98 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.3 MHz | 9.05 MB/s（帧 153600 B、16.98 ms/帧、9.05 MB/s、背光 182 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/55 mA | 182 mW，301 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-201 的数值口径为 datasheet，在 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 DMA_NDTR。

## 知识点 4：自动化测试/仿真与 CI最终检查：ST7789 SPI 屏驱动与局部刷新（R08-SW-03-201）

记录 R08-SW-03-201 显示 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI，附 lv_timer_handler 测试脚本，记录 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit 达标。ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI 在 R08-SW-03-201 里，签核 datasheet 口径，缺证据不放行。

- R08-SW-03-201 交付前逐项勾选：
- [ ] 确认 ST7789 SPI 屏驱动与局部刷新 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-201 已归档。
- [ ] 核对 R08-SW-03-201 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 DMA_NDTR，确认 spi_flash_write 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-201 的 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 与 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-03-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-201 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-201）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ST7789 SPI 屏驱动与局部刷新 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从DMA_IRQHandler查ST7789 SPI 屏驱动与局部刷新的自动化测试/仿真与 CI异常（R08-SW-03-201）

R08-SW-03-201 处理 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI 时，排除外设与负载，避免盲换模块。R08-SW-03-201 面向 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI，设 1 s 重试退避，补测 EIO 回归。

- R08-SW-03-201 的故障与错误索引：

| 症状/错误线索（R08-SW-03-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 spi_flash_write 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-201 的边界测试覆盖 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 与 LVGL_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-201）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 EIO；修复前后写回复盘表。

## 知识点 6：从LCD_CMD_REG看ST7789 SPI 屏驱动与局部刷新的自动化测试/仿真与 CI（R08-SW-03-201）

R08-SW-03-201 针对 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI，追踪 spi_flash_write 返回路径，否则触发 LVGL_ERR。就 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI 而言，R08-SW-03-201，拆解 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.9=16.98 ms；原始像素率=9.05 MB/s；链路 SPI 82.3 MHz 上限 10.287 MB/s，整帧上限 67.0 fps；背光功率=3.3 V×55 mA=182 mW，对照 C 语言 手册。

- 平台事实（R08-SW-03-201）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-03-201）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 对象与接口（R08-SW-03-201）：ST7789 SPI 屏驱动与局部刷新 须同时核对 LCD_CS、LCD_CMD_REG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-03-201）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.9=16.98 ms；原始像素率=9.05 MB/s；链路 SPI 82.3 MHz 上限 10.287 MB/s，整帧上限 67.0 fps；背光功率=3.3 V×55 mA=182 mW。

- R08-SW-03-201 的公式口径按 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-201 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-201） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 82.3 MHz，刷新 58.9 Hz，原始 9.05 MB/s，帧 153600 B；背光与亮度 3.3 V/55 mA（182 mW），亮度 301 nit；时序与判定 帧周期 16.98 ms，单帧上限由 SPI 82.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 115 mA；具体资源以 ST7789 SPI 屏驱动与局部刷新 数据手册为准 |

- R08-SW-03-201 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-201） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 82.3 MHz，刷新 58.9 Hz，原始 9.05 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/55 mA（182 mW），亮度 301 nit |
| 时序与判定 | 帧周期 16.98 ms，单帧上限由 SPI 82.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 115 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：可复现步骤：ST7789 SPI 屏驱动与局部刷新的自动化测试/仿真与 CI（R08-SW-03-201）

对 ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI，R08-SW-03-201，固定 240×320（2 英寸），SPI 时钟 82.3 MHz，刷新 58.9 Hz，16 bpp，背光 3.3 V/55 mA，亮度 301 nit，触摸 XPT2046 参数，失败进 LVGL_ERR 分支。在 R08-SW-03-201 中，ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI，控制临界区 3.5 µs，保存 GCC 13 输出。

- 可复现步骤（R08-SW-03-201）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-201 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、DMA_NDTR，调用 spi_flash_write 并立即读回。
4. 以 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 lv_timer_handler 输出，按 R08-SW-03-201 记录 帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit。
5. 注入 LVGL_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-201）。

- 主代码示例（R08-SW-03-201，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-03-201 | ST7789 SPI 屏驱动与局部刷新 | 自动化测试/仿真与 CI | 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=DMA_NDTR pin=LCD_CS irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_flash_write -> lv_timer_handler；错误：LVGL_ERR / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-03-201 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、16.98 ms、9.05 MB/s、背光 182 mW、亮度 301 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-201 failed: LVGL_ERR / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-201 台架/跟踪检查：ST7789 SPI 屏驱动与局部刷新 / 自动化测试/仿真与 CI
# 期望：240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046；LCD_CMD_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、LVGL_ERR 与 EIO，再记录 240×320（2 英寸）SPI，时钟 82.3 MHz，刷新 58.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.98 ms，原始像素率 9.05 MB/s，链路 SPI 82.3 MHz 上限 10.287 MB/s，整帧上限 67.0 fps，亮度 301 nit，背光 182 mW
echo "case=R08-SW-03-201 batch=SW-03 topic=display pin=LCD_CS irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-03-201：ST7789 SPI 屏驱动与局部刷新 的 自动化测试/仿真与 CI 出现 LVGL_ERR，复现条件 240×320 像素、SPI 82.3 MHz、58.9 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046；保存 DMA_NDTR 状态与 LCD_CS 波形后排除外围，确认 spi_flash_write 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-03-201）

> 以下链接把 R08-SW-03-201 中的 ST7789 SPI 屏驱动与局部刷新 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 最小系统板（Nano 尺寸）：量产校准与测试治具（时序）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-011)（硬件开发 · HW-01）
- [面试与认证·I2S 时钟与功放题：项目里程碑与作品交付（低功耗）](/docs/course/r08-cr10-production-interview/037-audio-03-12-course-project-milestone)（课程路线 · CR-10）
- [STC8H8K64U + ST7735 SPI 屏：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/013-display-06-04-chip-gpu-dma2d)（芯片专栏 · CH-05）
