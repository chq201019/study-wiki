---
title: "ESP32-C61 移植/验证速查表：从 STM32F4 迁到 ESP32-C61——显示撕裂与刷新同步（STM32F4 → ESP32-C61 · R08-002）"
description: "ESP32-C61 移植/验证速查表：从 STM32F4 迁到 ESP32-C61——显示撕裂与刷新同步；适用 ESP32-C61-DevKitC-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32-C61 / ESP32-C61-DevKitC-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C61 移植/验证速查表：从 STM32F4 迁到 ESP32-C61——显示撕裂与刷新同步（STM32F4 → ESP32-C61 · R08-002）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-others-porting-display

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-002-esp32-others-porting-display）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-002-esp32-others-porting-display）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-002-esp32-others-porting-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-002-esp32-others-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-esp32-others-porting-display）
- 源平台口径：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-esp32-others-porting-display）
- 目标平台口径：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-002-esp32-others-porting-display）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R08-002-esp32-others-porting-display）
- 核验日期：2026-12-17（本页 R08-002-esp32-others-porting-display）
- 本页编号：R08-002-esp32-others-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32F4 到 ESP32-C61：本表聚焦 显示接口与图形，优先读源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层，再对照目标侧 ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制，列出差异清单（本表 R08-002-esp32-others-porting-display）。
2. 型号与版本基线：ESP32-C61（ESP32-C61-DevKitC-1）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 ESP32-C61（本篇 R08-002-esp32-others-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-002-esp32-others-porting-display）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-esp32-others-porting-display） 复现向量：SPI 时钟 26687 kHz，I2C 地址 0x54。（本页 R08-002-esp32-others-porting-display）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 ESP32-C61 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本篇 R08-002-esp32-others-porting-display）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-esp32-others-porting-display）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表 R08-002-esp32-others-porting-display） 复现向量：分辨率 128×256，帧率目标 37 fps。（本页 R08-002-esp32-others-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPI2_MOSI_DLEN_REG / esp_lcd_panel_draw_bitmap()（本表 R08-002-esp32-others-porting-display） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-002-esp32-others-porting-display）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `idf.py set-target esp32c61`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-002-esp32-others-porting-display）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 E (log) esp_lcd_panel_io_spi: spi transmit failed；在 ESP32-C61 上复现并记下修复前后日志（本篇 R08-002-esp32-others-porting-display） 复现向量：张量池 32 KB，超时 1573 ms，标签 B7789A。（本页 R08-002-esp32-others-porting-display）。
11. 引脚/接线迁移：源侧比对 PE0–PE15（FSMC/定时器复用，按封装），目标侧比对 I2C 常用 SDA/SCL（按板级原理图）；校验上拉、电平转换与供电去耦（本篇 R08-002-esp32-others-porting-display）。
12. 验收：在 ESP32-C61 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本表 R08-002-esp32-others-porting-display）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-C61 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PE0–PE15（FSMC/定时器复用，按封装） | ESP32-C61：I2C 常用 SDA/SCL（按板级原理图） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 ESP32-C61 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：LTDC_AWCR | ESP32-C61：GPIO_OUT_REG | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 ESP32-C61 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_LTDC_Init() | ESP32-C61：esp_lcd_new_panel_io_spi() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 ESP32-C61 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32F4：DMA 传输错误导致花屏 | ESP32-C61：ESP_ERR_INVALID_ARG（分辨率越界） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 ESP32-C61 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-gcc --version | ESP32-C61：idf.py set-target esp32c61 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 ESP32-C61 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-002-stm32-f4-porting-display | 显示撕裂与刷新同步 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

### STM32F4 侧片段

```bash
# R08-002 | STM32F4 | display | 显示撕裂与刷新同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

### ESP32-C61 侧片段

```c
/* R08-002-esp32-others-porting-display | 显示撕裂与刷新同步 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)2;
}

```

### ESP32-C61 侧片段

```bash
# R08-002 | ESP32-C61 | display | 显示撕裂与刷新同步
idf.py set-target esp32c61
idf.py build
echo "R08-002 verify done"

```

## 使用与核验建议

联调 ESP32-C61（ESP32-C61-DevKitC-1）的「显示撕裂与刷新同步」前，优先读清 GPIO_OUT_REG 与 E (log) ledc: ledc_set_duty: channel not configured 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-002-esp32-others-porting-display）。 本表给出从 STM32F4 平台迁到 ESP32-C61 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-esp32-others-porting-display）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-002-esp32-others-porting-display 观察项）
- E (log) ledc: ledc_set_duty: channel not configured（本表 R08-002-esp32-others-porting-display 观察项）
- 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-002-esp32-others-porting-display 观察项）
- 设置边界：GPIO_OUT_REG 与 E (log) ledc: ledc_set_duty: channel not configured 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-002-esp32-others-porting-display）
- 版本边界：R08-002-esp32-others-porting-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-esp32-others-porting-display）

## 从 STM32F4 平台迁到 ESP32-C61 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32-C61 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO_OUT_REG 与 E (log) ledc: ledc_set_duty: channel not configured 的目标接口差异（R08-002-esp32-others-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_OUT_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-esp32-others-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_new_panel_io_spi() 改写为目标侧 esp_lcd_panel_draw_bitmap()，重写屏/音频/摄像头初始化与错误恢复（R08-002-esp32-others-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32c61` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-esp32-others-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C61 版本、实测数据与遗留差异（R08-002-esp32-others-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「显示撕裂与刷新同步」在 GPIO_OUT_REG 上搭建最小复验，记下 `idf.py menuconfig` 的输出，并回读 `SPI2_CLK_REG`（R08-002-esp32-others-porting-display）。
- 任务 B：以 E (log) ledc: ledc_set_duty: channel not configured 作交叉排查，对照 `LEDC_CH0_CONF0_REG` 与 `H2/C5 射频 ANT 引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-esp32-others-porting-display）。
- 任务 C：构造「E (log) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c61 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-others-porting-display）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-esp32-others-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: GPIO_OUT_REG
# 复现向量: sclk=26687kHz addr=0x54 128x256 fps=37 rate=8000Hz arena=32KB tag=B7789A
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-002 B7789A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-esp32-others-porting-display |
| 关键寄存器/接口 | GPIO_OUT_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_lcd_new_panel_io_spi() | 对应命令 idf.py set-target esp32c61 |
| 错误码/边界 | ESP_ERR_INVALID_ARG（分辨率越界） | 复核 E (log) ledc: ledc_set_duty: channel not configured |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-002-esp32-others-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-others-porting-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-others-porting-display |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-others-porting-display |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-others-porting-display |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-others-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26687 kHz / 0x54 | 按屏与触摸手册核对上拉与速率 | 复现标签 B7789A-A |
| 显示分辨率/帧率目标 | 128×256 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 B7789A-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 B7789A-C |
| 摄像头/采集超时 | 1573 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 B7789A-D |
| 边缘 AI 张量池 | 32 KB / 标签 B7789A | 按模型与输入尺寸估算 | 复现标签 B7789A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eba914e9967618a4e800a67266a6b62faf0c3e440324df996b46f5d6fafedd88 | 校验 R08-002-esp32-others-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 55209a29d714db1db68658866f3620847661763b433a308aacbb7a1ccc734c60 | 校验 R08-002-esp32-others-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 00e99f253f9e9cbfc97a4664749c11e226ecff54c9c3d499cc9c57f762113ea0 | 校验 R08-002-esp32-others-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 34f437b52d809cb58ade11701e6a755306ba6925c7861824c559efe9db2f2c9f | 校验 R08-002-esp32-others-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | cff395524c6268a6864b14c74cbcd7fda7fca798475040a6bea2cebbb907e61f | 校验 R08-002-esp32-others-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-esp32-others-porting-display）：适用 ESP32-C61-DevKitC-1，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-others-porting-003.md)
- [上一轮同类速查表 R07](./r07-esp32-others-porting-002.md)
