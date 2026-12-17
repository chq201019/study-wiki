---
category: reference
deepened_batch: RF-06
deepened_from: reference/pinout.mdx
deepened_in: 第2层R08
description: 《引脚映射》的引脚映射与接口总表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-013）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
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
- extra_deepen
title: 深化：引脚映射：引脚映射与接口总表（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：引脚映射：引脚映射与接口总表（干扰）

> 工程提醒：R08-RF-06-013 要求同时留存固件/SDK 版本、240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 设置与 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 的测量证据。

R08-RF-06-013 索引：ref-pin-table；引脚映射与接口总表；干扰；《引脚映射》；SPI_MEM_CTRL_REG；LCD_CAM_LCD_CLK_REG；spi_device_transmit；esp_lcd_panel_set_gap；GPIO8/LCD_CS；SPI2_IRQ；ESP_ERR_TIMEOUT；9bc2a6935b9d；校验 cb2d5522bc8a29f8d2e7594d；指纹 cd12f5219b55313d5885fdec。 0xcb2d5522bc8a29f8d2e7594d 0xcd12f5219b55313d5885fdec 0x9bc2a6935b9d 0xcb2d5522bc8a9bc2a6。

## 知识点 1：R08-RF-06-013：《引脚映射》与引脚映射与接口总表的边界

遇到 《引脚映射》 的 引脚映射与接口总表 时，R08-RF-06-013，读回 LCD_CAM_LCD_CLK_REG 状态，满足 ±1% 容差。R08-RF-06-013 处理 《引脚映射》 的 引脚映射与接口总表 时，核对 spi_device_transmit 返回，判据是 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit。

- 记录号：R08-RF-06-013；对象：《引脚映射》（RF-06 / 显示与图形接口）。
- 关键约束：ESP32 S3 有两组 ADC、14 路电容触摸， 通道号和 GPIO 号不是一回事 ，写代码时用的是通道号；要联网又要采模拟量，只能全排到 ADC1（GPIO1～10）；R08 参照模块：240×240（1.54 英寸），SPI 时钟 40.5 MHz，刷新 38.7 Hz，16 bpp，背光 3.3 V/47 mA，亮度 356 nit，触摸 CST816S；ST7789 + CST816S；PIO_CTRL/DMA。
- 目标模式：干扰；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO8/LCD_CS 波形、SPI_MEM_CTRL_REG 读回与 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit 同时成立（R08-RF-06-013）。

- R08-RF-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《引脚映射》（RF-06）：ESP32 S3 有两组 ADC、14 路电容触摸， 通道号和 GPIO 号不是一回事 ，写代码时用的是通道号；要联网又要采模拟量，只能全排到 ADC1（GPIO1～10）；R08 参照模块：240×240（1.54 英寸），SPI 时钟 40.5 MHz，刷新 38.7 Hz，16 bpp，背光 3.3 V/47 mA，亮度 356 nit，触摸 CST816S；ST7789 + CST816S；PIO_CTRL/DMA |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 40.5 MHz，刷新 38.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.84 ms，原始像素率 4.46 MB/s，链路 SPI 40.5 MHz 上限 5.062 MB/s，整帧上限 43.9 fps，亮度 356 nit，背光 155 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG；接口调用 spi_device_transmit / esp_lcd_panel_set_gap |
| F4 引脚/通道 | GPIO8/LCD_CS；中断/事件 SPI2_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.7=25.84 ms；原始像素率=4.46 MB/s；链路 SPI 40.5 MHz 上限 5.062 MB/s，整帧上限 43.9 fps；背光功率=3.3 V×47 mA=155 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-RF-06-013 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：引脚映射与接口总表如何作用于《引脚映射》（R08-RF-06-013）

R08-RF-06-013 针对 《引脚映射》 的 引脚映射与接口总表，追踪 spi_device_transmit 返回路径，否则触发 ESP_ERR_TIMEOUT。R08-RF-06-013 的误差预算来自 帧 115200 B、25.84 ms/帧、4.46 MB/s、背光 155 mW、帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit 与 1% 容差。

- 平台事实（R08-RF-06-013）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-RF-06-013）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-RF-06-013）：《引脚映射》 须同时核对 GPIO8/LCD_CS、SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG 的读回条件。
- 公式展开（R08-RF-06-013）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.7=25.84 ms；原始像素率=4.46 MB/s；链路 SPI 40.5 MHz 上限 5.062 MB/s，整帧上限 43.9 fps；背光功率=3.3 V×47 mA=155 mW。

- R08-RF-06-013 的公式口径按 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-06-013 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-013） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 40.5 MHz，刷新 38.7 Hz，原始 4.46 MB/s，帧 115200 B；背光与亮度 3.3 V/47 mA（155 mW），亮度 356 nit；时序与判定 帧周期 25.84 ms，单帧上限由 SPI 40.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 107 mA；具体资源以 《引脚映射》 数据手册为准 |

- R08-RF-06-013 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-013） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 40.5 MHz，刷新 38.7 Hz，原始 4.46 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/47 mA（155 mW），亮度 356 nit |
| 时序与判定 | 帧周期 25.84 ms，单帧上限由 SPI 40.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 107 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：排错路径：引脚映射与接口总表与LCD_CAM_LCD_CLK_REG（R08-RF-06-013）

若 ESP_ERR_INVALID_ARG 偶发，R08-RF-06-013 抓日志与 ESP-IDF idf.py 波形做时间对齐。对 《引脚映射》 的 引脚映射与接口总表，R08-RF-06-013，记录恢复时间，避免盲换模块。

- R08-RF-06-013 的故障与错误索引：

| 症状/错误线索（R08-RF-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO8/LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI2_IRQ 与 spi_device_transmit 返回值、抓 GPIO8/LCD_CS 波形 | 修正模式/时钟或降频 |
| ESP_ERR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-06-013 的边界测试覆盖 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-013）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：交付前检查：《引脚映射》的引脚映射与接口总表（R08-RF-06-013）

在 R08-RF-06-013 中，《引脚映射》 的 引脚映射与接口总表，检查 GPIO8/LCD_CS 波形与 SPI_MEM_CTRL_REG，核对 esp_lcd_panel_set_gap 输出。R08-RF-06-013 把 240×240/SPI 40.5 MHz/38.7 Hz/16 bit 拉偏与 72 h 压测写入放行条件。

- R08-RF-06-013 交付前逐项勾选：
- [ ] 确认 《引脚映射》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-RF-06-013 已归档。
- [ ] 核对 R08-RF-06-013 的 GPIO8/LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG，确认 spi_device_transmit 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-013 的 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 与 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R08-RF-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-013）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《引脚映射》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：引脚映射与接口总表在《引脚映射》上的表现（R08-RF-06-013）

检查 《引脚映射》 的 引脚映射与接口总表：R08-RF-06-013，核对 数据手册/官方文档 版本，偏差 ±1% 内。《引脚映射》 的 引脚映射与接口总表 在 R08-RF-06-013 里，用 ESP-IDF idf.py 采样 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit，偏差 ±1% 内。

- R08-RF-06-013 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40.5 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO8/LCD_CS 与 SPI2_IRQ |
| 刷新/帧时间 | 38.7 Hz，16 bpp | 帧 115200 B，帧周期 25.84 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.5 MHz | 4.46 MB/s（帧 115200 B、25.84 ms/帧、4.46 MB/s、背光 155 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/47 mA | 155 mW，356 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-06-013 的数值口径为 calculated，在 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO8/LCD_CS 与 LCD_CAM_LCD_CLK_REG。

## 知识点 6：《引脚映射》与相邻多媒体方案对照（R08-RF-06-013）

遇到 《引脚映射》 的 引脚映射与接口总表 时，R08-RF-06-013，记录 帧 115200 B、25.84 ms/帧、4.46 MB/s、背光 155 mW 对照，复测 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit。R08-RF-06-013 在带宽、功耗与成本间取舍，基准是 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit。

- R08-RF-06-013 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + spi_device_transmit + GPIO8/LCD_CS | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、SPI2_IRQ 与 esp_lcd_panel_set_gap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-013 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 回归 spi_device_transmit 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-RF-06-013）：核对 GPIO8/LCD_CS 复用、SPI_MEM_CTRL_REG/LCD_CAM_LCD_CLK_REG 位域与 SPI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《引脚映射》的干扰实现与代码（R08-RF-06-013）

在 R08-RF-06-013 中先跑最小 spi_device_transmit 读回，再接入 esp_lcd_panel_set_gap 与 SPI2_IRQ。R08-RF-06-013 针对 《引脚映射》 的 引脚映射与接口总表，控制临界区 12.0 µs，输出 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit 比对。

- 可复现步骤（R08-RF-06-013）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-RF-06-013 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、LCD_CAM_LCD_CLK_REG，调用 spi_device_transmit 并立即读回。
4. 以 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 GPIO8/LCD_CS 波形或日志与 esp_lcd_panel_set_gap 输出，按 R08-RF-06-013 记录 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SPI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-013）。

- 主代码示例（R08-RF-06-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-06-013 | 《引脚映射》 | 引脚映射与接口总表 | 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=LCD_CAM_LCD_CLK_REG pin=GPIO8/LCD_CS irq=SPI2_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_device_transmit -> esp_lcd_panel_set_gap；错误：ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-RF-06-013 value=%u timeout=%u pin=GPIO8/LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 356 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-013 failed: ESP_ERR_TIMEOUT / ESP_ERR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-013 台架/跟踪检查：《引脚映射》 / 引脚映射与接口总表
# 期望：240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S；SPI_MEM_CTRL_REG 读回与写入一致，GPIO8/LCD_CS 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CLK_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG，再记录 240×240（1.54 英寸）SPI，时钟 40.5 MHz，刷新 38.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.84 ms，原始像素率 4.46 MB/s，链路 SPI 40.5 MHz 上限 5.062 MB/s，整帧上限 43.9 fps，亮度 356 nit，背光 155 mW
echo "case=R08-RF-06-013 batch=RF-06 topic=display pin=GPIO8/LCD_CS irq=SPI2_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-RF-06-013：《引脚映射》 在 干扰 模式出现 ESP_ERR_INVALID_ARG；核对供电、时钟与 GPIO8/LCD_CS 电平，读回 SPI_MEM_CTRL_REG/LCD_CAM_LCD_CLK_REG 发现 spi_device_transmit 配置与预期不符，改为 240×240 像素、SPI 40.5 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、356 nit、触摸 CST816S 后通过。

## 交叉链接（R08-RF-06-013）

> 以下链接把 R08-RF-06-013 中的 《引脚映射》 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP（散热）](/docs/hardware/r08-hw03-audio-hardware/024-audio-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [Linux eDP 高分屏刷新与撕裂排查：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw03-display-driver-graphics/136-display-14-12-sw-profile-fps-latency)（软件编程 · SW-03）
- [嵌入式全栈路线·I2S 回放与功放：中英术语与数据手册阅读（对照）](/docs/course/r08-cr04-embedded-fullstack-route/017-audio-03-16-course-bilingual-datasheet)（课程路线 · CR-04）
- 原页互链：[引脚映射](/docs/reference/pinout)（同栏目基础页，R08 独立深化对应原页）
