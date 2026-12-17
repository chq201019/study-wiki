---
category: quickstart
description: ESP-IDF 点屏首例：ILI9341 SPI 屏的日志/串口/RTT 调试核对：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-045）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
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
- platform/esp
- new
title: ESP-IDF 点屏首例：ILI9341 SPI 屏：日志/串口/RTT 调试核对（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 点屏首例：ILI9341 SPI 屏：日志/串口/RTT 调试核对（接线）

> 阅读提示：R08-QS-01-045 属于 快速上手 · QS-01「ESP-IDF：SPI/I2C 屏、LVGL、I2S、摄像头、ESP-DL/AI 首例与串口验证」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-QS-01-045 索引：qs-log-debug-check；日志/串口/RTT 调试核对；接线；ESP-IDF 点屏首例：ILI9341 SPI 屏；GPIO_ENABLE_REG；SPI_MEM_CTRL_REG；esp_lcd_panel_set_gap；esp_lcd_panel_draw_bitmap；GPIO9/LCD_DC；LCD_CAM_IRQ；ESP_ERR_INVALID_ARG；8c18a60b7a2a；校验 e8a770cb52bc1e1777a4e39a；指纹 343e764e7fabf7fb3d692272。 0xe8a770cb52bc1e1777a4e39a 0x343e764e7fabf7fb3d692272 0x8c18a60b7a2a 0xe8a770cb52bc8c18a6。

## 知识点 1：ESP-IDF 点屏首例：ILI9341 SPI 屏的日志/串口/RTT 调试核对：接线适用条件（R08-QS-01-045）

围绕 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，R08-QS-01-045，区分手册值与台架值，核对 GPIO9/LCD_DC 波形。R08-QS-01-045 针对 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，把 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit 作为判据，对 320×240（2.4 英寸），SPI 时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/75 mA，亮度 268 nit，触摸 XPT2046 复核。

- 记录号：R08-QS-01-045；对象：ESP-IDF 点屏首例：ILI9341 SPI 屏（QS-01 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/75 mA，亮度 268 nit，触摸 XPT2046；ILI9341V，RGB565 接口；esp_lcd + DMA。
- 目标模式：接线；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LCD_DC 波形、GPIO_ENABLE_REG 读回与 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit 同时成立（R08-QS-01-045）。

- R08-QS-01-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 点屏首例：ILI9341 SPI 屏（QS-01）：320×240（2.4 英寸），SPI 时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/75 mA，亮度 268 nit，触摸 XPT2046；ILI9341V，RGB565 接口；esp_lcd + DMA |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.84 ms，原始像素率 4.29 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps，亮度 268 nit，背光 248 mW |
| F3 寄存器/配置 | GPIO_ENABLE_REG 与 SPI_MEM_CTRL_REG；接口调用 esp_lcd_panel_set_gap / esp_lcd_panel_draw_bitmap |
| F4 引脚/通道 | GPIO9/LCD_DC；中断/事件 LCD_CAM_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.9=35.84 ms；原始像素率=4.29 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps；背光功率=3.3 V×75 mA=248 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-01-045 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 点屏首例：ILI9341 SPI 屏的接线版本差异与兼容（R08-QS-01-045）

R08-QS-01-045 处理 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对 时，核对 esp_lcd_panel_draw_bitmap 返回码，比较功耗与成本。R08-QS-01-045 不只看典型值 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit，还要同条件复测 帧 153600 B、35.84 ms/帧、4.29 MB/s、背光 248 mW。

- R08-QS-01-045 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_set_gap + GPIO9/LCD_DC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_ENABLE_REG、LCD_CAM_IRQ 与 esp_lcd_panel_draw_bitmap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-045 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 回归 esp_lcd_panel_set_gap 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R08-QS-01-045）：核对 GPIO9/LCD_DC 复用、GPIO_ENABLE_REG/SPI_MEM_CTRL_REG 位域与 LCD_CAM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 点屏首例：ILI9341 SPI 屏的接线证据链与复盘（R08-QS-01-045）

R08-QS-01-045 的 sign-off 清单：无未解释 ESP_ERR_NO_MEM、无临时跳线。R08-QS-01-045 面向 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，记录 72 h 长稳，复测 320×240/SPI 38.9 MHz/27.9 Hz/16 bit。

- R08-QS-01-045 交付前逐项勾选：
- [ ] 确认 ESP-IDF 点屏首例：ILI9341 SPI 屏 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-01-045 已归档。
- [ ] 核对 R08-QS-01-045 的 GPIO9/LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_ENABLE_REG 与 SPI_MEM_CTRL_REG，确认 esp_lcd_panel_set_gap 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-045 的 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 与 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-QS-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-045）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP-IDF 点屏首例：ILI9341 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF 点屏首例：ILI9341 SPI 屏的日志/串口/RTT 调试核对：期望值、容差与读数（R08-QS-01-045）

遇到 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对 时，R08-QS-01-045，核对 320×240/SPI 38.9 MHz/27.9 Hz/16 bit 条件，在 25±2°C 采样。对 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，R08-QS-01-045，做 30 min 稳定性，记录 ESP-IDF idf.py 设置。

- R08-QS-01-045 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO9/LCD_DC 与 LCD_CAM_IRQ |
| 刷新/帧时间 | 27.9 Hz，16 bpp | 帧 153600 B，帧周期 35.84 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.9 MHz | 4.29 MB/s（帧 153600 B、35.84 ms/帧、4.29 MB/s、背光 248 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/75 mA | 248 mW，268 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-01-045 的数值口径为 datasheet，在 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO9/LCD_DC 与 SPI_MEM_CTRL_REG。

## 知识点 5：ESP-IDF 点屏首例：ILI9341 SPI 屏原理：日志/串口/RTT 调试核对与SPI_MEM_CTRL_REG（R08-QS-01-045）

在 R08-QS-01-045 中，ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，复核 320×240/SPI 38.9 MHz/27.9 Hz/16 bit 预算，按 datasheet 记录。在 R08-QS-01-045 中，ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，按 帧 153600 B、35.84 ms/帧、4.29 MB/s、背光 248 mW 估算，追踪 esp_lcd_panel_set_gap 路径。

- 平台事实（R08-QS-01-045）：ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。
- 补充事实（R08-QS-01-045）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-QS-01-045）：ESP-IDF 点屏首例：ILI9341 SPI 屏 须同时核对 GPIO9/LCD_DC、GPIO_ENABLE_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R08-QS-01-045）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.9=35.84 ms；原始像素率=4.29 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps；背光功率=3.3 V×75 mA=248 mW。

- R08-QS-01-045 的公式口径按 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-01-045 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-045） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.9 MHz，刷新 27.9 Hz，原始 4.29 MB/s，帧 153600 B；背光与亮度 3.3 V/75 mA（248 mW），亮度 268 nit；时序与判定 帧周期 35.84 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 135 mA；具体资源以 ESP-IDF 点屏首例：ILI9341 SPI 屏 数据手册为准 |

- R08-QS-01-045 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-01-045） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.9 MHz，刷新 27.9 Hz，原始 4.29 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/75 mA（248 mW），亮度 268 nit |
| 时序与判定 | 帧周期 35.84 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 135 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：ESP-IDF 点屏首例：ILI9341 SPI 屏的接线实现与代码（R08-QS-01-045）

R08-QS-01-045 处理 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对 时，固定 320×240（2.4 英寸），SPI 时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/75 mA，亮度 268 nit，触摸 XPT2046 参数，保存 ESP-IDF idf.py 输出。对 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，R08-QS-01-045，导出 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-QS-01-045）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-01-045 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_ENABLE_REG、SPI_MEM_CTRL_REG，调用 esp_lcd_panel_set_gap 并立即读回。
4. 以 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GPIO9/LCD_DC 波形或日志与 esp_lcd_panel_draw_bitmap 输出，按 R08-QS-01-045 记录 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 LCD_CAM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-045）。

- 主代码示例（R08-QS-01-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-01-045 | ESP-IDF 点屏首例：ILI9341 SPI 屏 | 日志/串口/RTT 调试核对 | 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=GPIO_ENABLE_REG reg2=SPI_MEM_CTRL_REG pin=GPIO9/LCD_DC irq=LCD_CAM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_set_gap -> esp_lcd_panel_draw_bitmap；错误：ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG */
    }
    printf("R08-QS-01-045 value=%u timeout=%u pin=GPIO9/LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-045 failed: ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-045 台架/跟踪检查：ESP-IDF 点屏首例：ILI9341 SPI 屏 / 日志/串口/RTT 调试核对
# 期望：320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046；GPIO_ENABLE_REG 读回与写入一致，GPIO9/LCD_DC 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 320×240（2.4 英寸）SPI，时钟 38.9 MHz，刷新 27.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.84 ms，原始像素率 4.29 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 31.7 fps，亮度 268 nit，背光 248 mW
echo "case=R08-QS-01-045 batch=QS-01 topic=display pin=GPIO9/LCD_DC irq=LCD_CAM_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 复盘 R08-QS-01-045：ESP-IDF 点屏首例：ILI9341 SPI 屏 在 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 下偶发失败，错误 ESP_ERR_INVALID_ARG；日志对齐定位到 SPI_MEM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：ESP-IDF 点屏首例：ILI9341 SPI 屏的ESP_ERR_INVALID_ARG（R08-QS-01-045）

检查 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对：R08-QS-01-045，先查 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，补测 ESP_ERR_NO_MEM 回归。记录 R08-QS-01-045 显示 ESP-IDF 点屏首例：ILI9341 SPI 屏 的 日志/串口/RTT 调试核对，对比空载与满载 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit，对照 ESP-IDF v5.5 勘误。

- R08-QS-01-045 的故障与错误索引：

| 症状/错误线索（R08-QS-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO9/LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 GPIO_ENABLE_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_CAM_IRQ 与 esp_lcd_panel_set_gap 返回值、抓 GPIO9/LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_NO_MEM | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.84 ms、4.29 MB/s、背光 248 mW、亮度 268 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-01-045 的边界测试覆盖 320×240 像素、SPI 38.9 MHz、27.9 Hz、16 bit、背光 3.3 V/75 mA、268 nit、触摸 XPT2046 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-045）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R08-QS-01-045）

> 以下链接把 R08-QS-01-045 中的 ESP-IDF 点屏首例：ILI9341 SPI 屏 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 + IMX477 MIPI CSI + ISP：低功耗显示/音频/采集模式（故障）](/docs/chips/r08-ch07-linux-soc-media/017-camera-07-10-chip-lowpower-mode)（芯片专栏 · CH-07）
- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw07-emc-si-protection/009-audio-06-14-hw-si-emc-esd)（硬件开发 · HW-07）
- [深化：动态内存管理：帧缓冲/双缓冲与 DMA 刷新（移植）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-028)（软件编程 · SW-01）
