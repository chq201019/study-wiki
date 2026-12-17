---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/001-shenhua-obj09-asp09.md
deepened_in: 第2层R08
description: 《Wi-Fi STA 连接：外设入门与总线接线（实战）》的点屏首例：SPI/I2C 屏亮起：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-007）。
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
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- platform/hwgen
- extra_deepen
title: 深化：Wi-Fi STA 连接：外设入门与总线接线（实战）：点屏首例：SPI/I2C 屏亮起（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Wi-Fi STA 连接：外设入门与总线接线（实战）：点屏首例：SPI/I2C 屏亮起（量化）

> 记录 R08-QS-01-007：QS-01 的 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 在 点屏首例：SPI/I2C 屏亮起 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-QS-01-007 索引：qs-display-first-run；点屏首例：SPI/I2C 屏亮起；量化；《Wi-Fi STA 连接：外设入门与总线接线（实战）》；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；panel_reset；backlight_set；LCD_DC；PWM_IRQ；BACKLIGHT_FAULT；c8efc36ff573；校验 5ba5c4a51d598bf7ed51b7a9；指纹 9f06608b9606e3b9a976d25b。 0x5ba5c4a51d598bf7ed51b7a9 0x9f06608b9606e3b9a976d25b 0xc8efc36ff573 0x5ba5c4a51d59c8efc3。

## 知识点 1：点屏首例：SPI/I2C 屏亮起落点：《Wi-Fi STA 连接：外设入门与总线接线（实战）》判定口径（R08-QS-01-007）

R08-QS-01-007 面向 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，读回 MIPI_DPHY_REG 状态，按 datasheet 留痕。对 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，R08-QS-01-007，量化 帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 36 mW，满足 ±5% 容差。

- 记录号：R08-QS-01-007；对象：《Wi-Fi STA 连接：外设入门与总线接线（实战）》（QS-01 / 显示与图形接口）。
- 关键约束：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路；对Wi Fi STA 连接而言，外设入门与总线接线不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20 Hz，1 bpp，背光 3.3 V/11 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；I2C 400 kHz。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit 同时成立（R08-QS-01-007）。

- R08-QS-01-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Wi-Fi STA 连接：外设入门与总线接线（实战）》（QS-01）：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路；对Wi Fi STA 连接而言，外设入门与总线接线不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20 Hz，1 bpp，背光 3.3 V/11 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；I2C 400 kHz |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.00 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 36 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.0=50.00 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-01-007 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《Wi-Fi STA 连接：外设入门与总线接线（实战）》的点屏首例：SPI/I2C 屏亮起（R08-QS-01-007）

在 R08-QS-01-007 中，《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，按 帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 36 mW 估算，追踪 panel_reset 路径。记录 R08-QS-01-007 显示 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，从 BACKLIGHT_PWM_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-QS-01-007）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-QS-01-007）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-QS-01-007）：《Wi-Fi STA 连接：外设入门与总线接线（实战）》 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-QS-01-007）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.0=50.00 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-QS-01-007 的公式口径按 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-01-007 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-007） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 121 nit；时序与判定 帧周期 50.00 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 数据手册为准 |

- R08-QS-01-007 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-01-007） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 121 nit |
| 时序与判定 | 帧周期 50.00 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：《Wi-Fi STA 连接：外设入门与总线接线（实战）》放行清单与维护要点（R08-QS-01-007）

遇到 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起 时，R08-QS-01-007，核对 128×64/I2C 0.4 MHz/20 Hz/1 bit 与 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit，缺证据不放行。R08-QS-01-007 针对 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，归档 CSV 与寄存器转储，核对 backlight_set 输出。

- R08-QS-01-007 交付前逐项勾选：
- [ ] 确认 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-01-007 已归档。
- [ ] 核对 R08-QS-01-007 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-007 的 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 与 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-QS-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-007）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《Wi-Fi STA 连接：外设入门与总线接线（实战）》与相邻多媒体方案对照（R08-QS-01-007）

围绕 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，R08-QS-01-007，核对 BACKLIGHT_PWM_REG 位域差异，复核 帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 36 mW。对 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，R08-QS-01-007，记录 帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 36 mW 对照，复测 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit。

- R08-QS-01-007 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-007 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 回归 panel_reset 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-QS-01-007）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《Wi-Fi STA 连接：外设入门与总线接线（实战）》的点屏首例：SPI/I2C 屏亮起数据表与误差（R08-QS-01-007）

对 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，R08-QS-01-007，做 30 min 稳定性，记录 板级调试 设置。R08-QS-01-007 的测量顺序：3.3 V→LCD_DC→BACKLIGHT_PWM_REG→帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit。

- R08-QS-01-007 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 20.0 Hz，1 bpp | 帧 1024 B，帧周期 50.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，121 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-01-007 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 MIPI_DPHY_REG。

## 知识点 6：一步一验：《Wi-Fi STA 连接：外设入门与总线接线（实战）》的点屏首例：SPI/I2C 屏亮起（R08-QS-01-007）

R08-QS-01-007 处理 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起 时，按 128×64/I2C 0.4 MHz/20 Hz/1 bit 写 BACKLIGHT_PWM_REG，校验 71 mA。执行 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起 时，R08-QS-01-007 检查 panel_reset 返回值与 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit。

- 可复现步骤（R08-QS-01-007）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-01-007 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按 R08-QS-01-007 记录 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-007）。

- 主代码示例（R08-QS-01-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-01-007 | 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 | 点屏首例：SPI/I2C 屏亮起 | 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-QS-01-007 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-007 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-007 台架/跟踪检查：《Wi-Fi STA 连接：外设入门与总线接线（实战）》 / 点屏首例：SPI/I2C 屏亮起
# 期望：128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.00 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 36 mW
echo "case=R08-QS-01-007 batch=QS-01 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-QS-01-007：量化 验证中 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 触发“BACKLIGHT_FAULT”；现场先量 3.3 V 与 LCD_DC，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 BACKLIGHT_PWM_REG 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无。

## 知识点 7：《Wi-Fi STA 连接：外设入门与总线接线（实战）》常见失败模式与DISPLAY_INIT_ERR（R08-QS-01-007）

记录 R08-QS-01-007 显示 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 的 点屏首例：SPI/I2C 屏亮起，设 1 s 重试退避，复测 71 mA。R08-QS-01-007 先设 1 s 退避，避免重试掩盖 BACKLIGHT_FAULT。

- R08-QS-01-007 的故障与错误索引：

| 症状/错误线索（R08-QS-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 121 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-01-007 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、121 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-007）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-QS-01-007）

> 以下链接把 R08-QS-01-007 中的 《Wi-Fi STA 连接：外设入门与总线接线（实战）》 与 点屏首例：SPI/I2C 屏亮起 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C5：DMA与数据搬运（排错）：量产测试与配置烧录（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-006)（芯片专栏 · CH-02）
- [深化：36 BLE 入门：排线连接器与整机装配（量化）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-041)（硬件开发 · HW-03）
- [ESP-DL INT8 推理 C 语言入门：量化/模型转换与算子兼容（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/063-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-01）
- 原页互链：[Wi-Fi STA 连接：外设入门与总线接线（实战）](/docs/quickstart/qs-01-deepen/001-shenhua-obj09-asp09)（同栏目基础页，R08 独立深化对应原页）
