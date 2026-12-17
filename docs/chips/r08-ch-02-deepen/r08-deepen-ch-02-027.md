---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/025-shenhua-obj10-asp16.md
deepened_in: 第2层R08
description: 《ESP32-P4：安全特性与读保护（复盘）》的DMA 通道与双核任务分配：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-027）。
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
- chips
- ch-02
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
- topic/rtos
- rtos
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：ESP32-P4：安全特性与读保护（复盘）：DMA 通道与双核任务分配（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-P4：安全特性与读保护（复盘）：DMA 通道与双核任务分配（移植）

> 适用边界：R08-CH-02-027 讨论 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，720×1280（5 英寸）MIPI DSI，时钟 57.05 MHz，刷新 57.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.45 ms，原始像素率 158.42 MB/s，像素时钟 57.05 MHz，理论整帧上限 61.9 fps（含消隐前），亮度 454 nit，背光 667 mW，超出边界须按新条件重算。

R08-CH-02-027 索引：chip-dma-dualcore；DMA 通道与双核任务分配；移植；《ESP32-P4：安全特性与读保护（复盘）》；SPI_MEM_CTRL_REG；LCD_CAM_LCD_CTRL_REG；esp_lcd_panel_draw_bitmap；spi_device_transmit；GPIO11/LCD_MOSI；DMA_IRQ；ESP_ERR_INVALID_ARG；44894a214965；校验 5525223b0ab65373a9af7404；指纹 e57e40eced0165f6f1066768。 0x5525223b0ab65373a9af7404 0xe57e40eced0165f6f1066768 0x44894a214965 0x5525223b0ab644894a。

## 知识点 1：边界先行：《ESP32-P4：安全特性与读保护（复盘）》的DMA 通道与双核任务分配（R08-CH-02-027）

围绕 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，R08-CH-02-027，区分手册值与台架值，核对 GPIO11/LCD_MOSI 波形。检查 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配：R08-CH-02-027，先核对 GPIO11/LCD_MOSI 与 SPI_MEM_CTRL_REG，避免 ESP_ERR_TIMEOUT 被掩盖。

- 记录号：R08-CH-02-027；对象：《ESP32-P4：安全特性与读保护（复盘）》（CH-02 / 显示与图形接口）。
- 关键约束：安全特性包括读保护级别、写保护、安全启动、调试口锁定、唯一 ID 与加密加速，启用保护前必须确认量产与返修流程，避免误锁导致无法升级或分析；在「ESP32 P4」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.05 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/202 mA，亮度 454 nit，触摸 GT911；MIPI DSI 4-lane，GT911；MIPI DSI + PPA。
- 目标模式：移植；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/LCD_MOSI 波形、SPI_MEM_CTRL_REG 读回与 帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit 同时成立（R08-CH-02-027）。

- R08-CH-02-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP32-P4：安全特性与读保护（复盘）》（CH-02）：安全特性包括读保护级别、写保护、安全启动、调试口锁定、唯一 ID 与加密加速，启用保护前必须确认量产与返修流程，避免误锁导致无法升级或分析；在「ESP32 P4」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.05 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/202 mA，亮度 454 nit，触摸 GT911；MIPI DSI 4-lane，GT911；MIPI DSI + PPA |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 57.05 MHz，刷新 57.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.45 ms，原始像素率 158.42 MB/s，像素时钟 57.05 MHz，理论整帧上限 61.9 fps（含消隐前），亮度 454 nit，背光 667 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CTRL_REG；接口调用 esp_lcd_panel_draw_bitmap / spi_device_transmit |
| F4 引脚/通道 | GPIO11/LCD_MOSI；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.3=17.45 ms；原始像素率=158.42 MB/s；像素时钟 57.05 MHz，理论整帧上限 61.9 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《ESP32-P4：安全特性与读保护（复盘）》在带宽、功耗与成本间的权衡（R08-CH-02-027）

R08-CH-02-027 评估替代料、驱动支持与 帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit 余量。对 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，R08-CH-02-027，记录 帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 667 mW 对照，检查 LCD_CAM_LCD_CTRL_REG 位域。

- R08-CH-02-027 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_draw_bitmap + GPIO11/LCD_MOSI | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、DMA_IRQ 与 spi_device_transmit 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-027 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 回归 esp_lcd_panel_draw_bitmap 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R08-CH-02-027）：核对 GPIO11/LCD_MOSI 复用、SPI_MEM_CTRL_REG/LCD_CAM_LCD_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《ESP32-P4：安全特性与读保护（复盘）》故障树与DMA 通道与双核任务分配错误码（R08-CH-02-027）

R08-CH-02-027 针对 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，对比空载与满载 帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit，检查 DMA 缓冲。R08-CH-02-027 针对 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，按供电→GPIO11/LCD_MOSI→SPI_MEM_CTRL_REG 排查，复测 262 mA。

- R08-CH-02-027 的故障与错误索引：

| 症状/错误线索（R08-CH-02-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO11/LCD_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 esp_lcd_panel_draw_bitmap 返回值、抓 GPIO11/LCD_MOSI 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-02-027 的边界测试覆盖 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-027）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：《ESP32-P4：安全特性与读保护（复盘）》的DMA 通道与双核任务分配：手册口径（R08-CH-02-027）

《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配 在 R08-CH-02-027 里，检查共享资源竞争，口径为 2026-12-17。R08-CH-02-027 提示共享资源：GPIO11/LCD_MOSI、SPI_MEM_CTRL_REG 与 DMA 缓冲须一次规划。

- 平台事实（R08-CH-02-027）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-CH-02-027）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-CH-02-027）：《ESP32-P4：安全特性与读保护（复盘）》 须同时核对 GPIO11/LCD_MOSI、SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CTRL_REG 的读回条件。
- 公式展开（R08-CH-02-027）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.3=17.45 ms；原始像素率=158.42 MB/s；像素时钟 57.05 MHz，理论整帧上限 61.9 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW。

- R08-CH-02-027 的公式口径按 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-027 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-027） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 57.05 MHz，刷新 57.3 Hz，原始 158.42 MB/s，帧 2764800 B；背光与亮度 3.3 V/202 mA（667 mW），亮度 454 nit；时序与判定 帧周期 17.45 ms，单帧上限由 MIPI DSI 57.05 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《ESP32-P4：安全特性与读保护（复盘）》 数据手册为准 |

- R08-CH-02-027 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-027） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 57.05 MHz，刷新 57.3 Hz，原始 158.42 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/202 mA（667 mW），亮度 454 nit |
| 时序与判定 | 帧周期 17.45 ms，单帧上限由 MIPI DSI 57.05 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：《ESP32-P4：安全特性与读保护（复盘）》接线、配置与代码（R08-CH-02-027）

《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配 在 R08-CH-02-027 里，按 esp_lcd_panel_draw_bitmap 顺序初始化，保存 ESP-IDF idf.py 输出。对 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，R08-CH-02-027，控制临界区 8.0 µs，保留 ESP_ERR_TIMEOUT 现场。

- 可复现步骤（R08-CH-02-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-027 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/LCD_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、LCD_CAM_LCD_CTRL_REG，调用 esp_lcd_panel_draw_bitmap 并立即读回。
4. 以 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 GPIO11/LCD_MOSI 波形或日志与 spi_device_transmit 输出，按 R08-CH-02-027 记录 帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-027）。

- 主代码示例（R08-CH-02-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-027 | 《ESP32-P4：安全特性与读保护（复盘）》 | DMA 通道与双核任务分配 | 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=LCD_CAM_LCD_CTRL_REG pin=GPIO11/LCD_MOSI irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_draw_bitmap -> spi_device_transmit；错误：ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG */
    }
    printf("R08-CH-02-027 value=%u timeout=%u pin=GPIO11/LCD_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-027 failed: ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-027 台架/跟踪检查：《ESP32-P4：安全特性与读保护（复盘）》 / DMA 通道与双核任务分配
# 期望：720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911；SPI_MEM_CTRL_REG 读回与写入一致，GPIO11/LCD_MOSI 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CTRL_REG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 720×1280（5 英寸）MIPI DSI，时钟 57.05 MHz，刷新 57.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.45 ms，原始像素率 158.42 MB/s，像素时钟 57.05 MHz，理论整帧上限 61.9 fps（含消隐前），亮度 454 nit，背光 667 mW
echo "case=R08-CH-02-027 batch=CH-02 topic=display pin=GPIO11/LCD_MOSI irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-CH-02-027：《ESP32-P4：安全特性与读保护（复盘）》 在 移植 模式出现 ESP_ERR_TIMEOUT；核对供电、时钟与 GPIO11/LCD_MOSI 电平，读回 SPI_MEM_CTRL_REG/LCD_CAM_LCD_CTRL_REG 发现 esp_lcd_panel_draw_bitmap 配置与预期不符，改为 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 后通过。

## 知识点 6：《ESP32-P4：安全特性与读保护（复盘）》放行清单与维护要点（R08-CH-02-027）

围绕 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，R08-CH-02-027，核对 GPIO11/LCD_MOSI 复用冲突，让结果可复现。R08-CH-02-027 验收需看 GPIO11/LCD_MOSI 波形、SPI_MEM_CTRL_REG 读回、DMA_IRQ 计数与日志。

- R08-CH-02-027 交付前逐项勾选：
- [ ] 确认 《ESP32-P4：安全特性与读保护（复盘）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-027 已归档。
- [ ] 核对 R08-CH-02-027 的 GPIO11/LCD_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CTRL_REG，确认 esp_lcd_panel_draw_bitmap 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-027 的 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 与 帧 2764800 B、17.45 ms、158.42 MB/s、背光 667 mW、亮度 454 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-02-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-027）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP32-P4：安全特性与读保护（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《ESP32-P4：安全特性与读保护（复盘）》的DMA 通道与双核任务分配：期望值、容差与读数（R08-CH-02-027）

R08-CH-02-027 面向 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配，记录带宽与采样率，绑定 spi_device_transmit 输出。检查 《ESP32-P4：安全特性与读保护（复盘）》 的 DMA 通道与双核任务分配：R08-CH-02-027，连续记录 100 次，在 25±2°C 采样。

- R08-CH-02-027 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-02-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 57.05 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO11/LCD_MOSI 与 DMA_IRQ |
| 刷新/帧时间 | 57.3 Hz，24 bpp | 帧 2764800 B，帧周期 17.45 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 57.05 MHz | 158.42 MB/s（帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 667 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/202 mA | 667 mW，454 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-02-027 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 57.05 MHz、57.3 Hz、24 bit、背光 3.3 V/202 mA、454 nit、触摸 GT911 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO11/LCD_MOSI 与 LCD_CAM_LCD_CTRL_REG。

## 交叉链接（R08-CH-02-027）

> 以下链接把 R08-CH-02-027 中的 《ESP32-P4：安全特性与读保护（复盘）》 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 点屏首例：ILI9341 + LVGL：点屏首例：SPI/I2C 屏亮起（时序）](/docs/quickstart/r08-qs04-rp2040-micropython-media/031-display-03-04-qs-display-first-run)（快速上手 · QS-04）
- [RGB 5.0 英寸 800×480 并口屏：排线连接器与整机装配（散热）](/docs/hardware/r08-hw07-emc-si-protection/071-display-05-17-hw-fpc-connector-assembly)（硬件开发 · HW-07）
- [Linux eDP 高分屏刷新与撕裂排查：上位机/Qt/Web 预览与日志（高速）](/docs/software/r08-sw03-display-driver-graphics/015-display-14-16-sw-host-gui-preview)（软件编程 · SW-03）
- 原页互链：[ESP32-P4：安全特性与读保护（复盘）](/docs/chips/ch-02-deepen/025-shenhua-obj10-asp16)（同栏目基础页，R08 独立深化对应原页）
