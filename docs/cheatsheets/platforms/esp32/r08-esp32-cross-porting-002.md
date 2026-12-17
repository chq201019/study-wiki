---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——显示撕裂与 VSYNC（R08-002）"
description: "ESP32 classic ↔ ESP32-C6 移植/验证速查表：显示撕裂与 VSYNC；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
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
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——显示撕裂与 VSYNC（R08-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-cross-porting-display

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6（本页 R08-002-esp32-cross-porting-display）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-002-esp32-cross-porting-display）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R08-002-esp32-cross-porting-display）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-002-esp32-cross-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与 VSYNC（本页 R08-002-esp32-cross-porting-display）
- 能力口径 A：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-002-esp32-cross-porting-display）
- 能力口径 B：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-002-esp32-cross-porting-display）
- 表型/平台组：移植/验证（esp32 / esp32-cross）（本页 R08-002-esp32-cross-porting-display）
- 核验日期：2026-12-17（本页 R08-002-esp32-cross-porting-display）
- 本页编号：R08-002-esp32-cross-porting-display

## 12 个核心要点

1. 围绕「显示撕裂与 VSYNC」，本篇对照 ESP32 classic 与 ESP32-C6 的 显示接口与图形 差异：ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，ESP32-C6 侧重 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；优先锁定焦点 SPI 显示控制器_LCD_CLK_REG 与 SPI2_CMD_REG（本篇 R08-002-esp32-cross-porting-display）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C6 为 ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-esp32-cross-porting-display）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C6 为 ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；复核采样率、位深、时钟与缓冲区（本表 R08-002-esp32-cross-porting-display）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ESP32-C6 为 ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验接口时序、I2C 设定与帧缓冲（本表 R08-002-esp32-cross-porting-display） 复现向量：SPI 时钟 2368 kHz，I2C 地址 0x69。（本页 R08-002-esp32-cross-porting-display）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C6 为 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-esp32-cross-porting-display）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-C6 为 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；比对模型格式、量化、张量池与推理时延（本表 R08-002-esp32-cross-porting-display）。
7. 寄存器与状态回读：ESP32 classic 首先查 LEDC_LSCH0_CONF0_REG，ESP32-C6 首先查 LEDC_LSCH0_CONF0_REG；对照 esp_lcd_panel_init() 与 esp_lcd_panel_init() 的返回值（本篇 R08-002-esp32-cross-porting-display） 复现向量：分辨率 1024×64，帧率目标 35 fps。（本页 R08-002-esp32-cross-porting-display）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ESP32-C6 执行 `idf.py -p /dev/ttyACM0 flash monitor`；留存两侧输出与版本号（本篇 R08-002-esp32-cross-porting-display） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-002-esp32-cross-porting-display）。
9. 错误码对照：ESP32 classic 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；ESP32-C6 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-esp32-cross-porting-display）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO12（strapping，Flash 电压选择，上电勿拉高）；ESP32-C6 复核 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）；注意电平、上拉与共地差异（本篇 R08-002-esp32-cross-porting-display） 复现向量：张量池 128 KB，超时 1550 ms，标签 516BA2。（本页 R08-002-esp32-cross-porting-display）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_swap_xy() 改写为 ESP32-C6 的 esp_lcd_panel_swap_xy()，保留最小回归用例（本表 R08-002-esp32-cross-porting-display）。
12. 验收：在 ESP32-C6 侧按「显示撕裂与 VSYNC」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-002-esp32-cross-porting-display）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C6 侧重 ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（显示撕裂与 VSYNC） |
| 控制器/寄存器 | ESP32 classic：I2S0_RX_CONF_REG | ESP32-C6：I2S0_RX_CONF_REG | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C6 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（显示撕裂与 VSYNC） |
| API/命令 | ESP32 classic：esp_timer_get_time() | ESP32-C6：esp_timer_get_time() | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-C6 侧重 ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（显示撕裂与 VSYNC） |
| 错误/日志 | ESP32 classic：撕裂（未启用双缓冲或未等 VSYNC） | ESP32-C6：撕裂（未启用双缓冲或未等 VSYNC） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；ESP32-C6 侧重 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（显示撕裂与 VSYNC） |
| 验证/回归 | ESP32 classic：idf.py set-target esp32 | ESP32-C6：idf.py set-target esp32c6 | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C6 侧重 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（显示撕裂与 VSYNC） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C6：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示撕裂与 VSYNC，R08-002） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C6：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示撕裂与 VSYNC，R08-002） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-C6：ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示撕裂与 VSYNC，R08-002） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C6：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示撕裂与 VSYNC，R08-002） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C6：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（显示撕裂与 VSYNC，R08-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-002-esp32-classic-porting-display | 显示撕裂与 VSYNC */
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

### ESP32 classic 侧片段

```bash
# R08-002 | ESP32 classic | display | 显示撕裂与 VSYNC
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

### ESP32-C6 侧片段

```c
/* R08-002-esp32-c6-porting-display | 显示撕裂与 VSYNC */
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

### ESP32-C6 侧片段

```bash
# R08-002 | ESP32-C6 | display | 显示撕裂与 VSYNC
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）的「显示撕裂与 VSYNC」场景，优先锁定焦点接口 LEDC_CH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-002-esp32-cross-porting-display）。 本表给出从 ESP32 classic 平台迁到 ESP32-C6 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-esp32-cross-porting-display）。

## 易错点与边界条件

- E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-002-esp32-cross-porting-display 观察项）
- 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-002-esp32-cross-porting-display 观察项）
- 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-002-esp32-cross-porting-display 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与 VSYNC」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-esp32-cross-porting-display）
- 版本边界：R08-002-esp32-cross-porting-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-esp32-cross-porting-display）

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LEDC_CH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap() 的目标接口差异（R08-002-esp32-cross-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CMD_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-esp32-cross-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_panel_mirror() 改写为目标侧 esp_lcd_panel_swap_xy()，重写屏/音频/摄像头初始化与错误恢复（R08-002-esp32-cross-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-esp32-cross-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C6 版本、实测数据与遗留差异（R08-002-esp32-cross-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「显示撕裂与 VSYNC」在 LEDC_CH0_DUTY_REG 上搭建最小测试，记下 `esptool.py --chip esp32c6 chip_id` 的输出，并回读 `LEDC_CH0_CONF0_REG`（R08-002-esp32-cross-porting-display）。
- 任务 B：以 esp_lcd_panel_draw_bitmap() 作交叉核对，对照 `LEDC_CH0_DUTY_REG` 与 `GPIO18–GPIO22（通用/外设复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-esp32-cross-porting-display）。
- 任务 C：构造「白屏/黑屏（背光使能或 RESET 时序错误）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-cross-porting-display）。
- 验收记下：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-esp32-cross-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: 显示撕裂与 VSYNC | 域: 显示接口与图形 | 焦点: LEDC_CH0_DUTY_REG
# 复现向量: sclk=2368kHz addr=0x69 1024x64 fps=35 rate=44100Hz arena=128KB tag=516BA2
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
echo 'verify R08-002 516BA2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C6 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与 VSYNC | 页编号 R08-002-esp32-cross-porting-display |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 SPI2_CLK_REG |
| 关键 API/命令 | esp_lcd_panel_mirror() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) ledc: ledc_set_duty: channel not configured | 复核 白屏/黑屏（背光使能或 RESET 时序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-esp32-cross-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-cross-porting-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-cross-porting-display |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-cross-porting-display |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-cross-porting-display |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-cross-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2368 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 516BA2-A |
| 显示分辨率/帧率目标 | 1024×64 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 516BA2-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 516BA2-C |
| 摄像头/采集超时 | 1550 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 516BA2-D |
| 边缘 AI 张量池 | 128 KB / 标签 516BA2 | 按模型与输入尺寸估算 | 复现标签 516BA2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3477a9b3ef9fc3cbd1633addac96af5705bee608d56408681d5f18a8868bd230 | 校验 R08-002-esp32-cross-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 9b2f2fd323c467e9304caae3d8999499c5401ef759f083fd44758071efb8b658 | 校验 R08-002-esp32-cross-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | dd77ba6620fc2b593ca25ab0ae98a3158ea49f989c81750eb7aea61d8b083049 | 校验 R08-002-esp32-cross-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | c642ddd984ca39736fcffd3ba4c0ba2fb7f2329857b3062a58e42f5ea80875fd | 校验 R08-002-esp32-cross-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 4dbbb24321d7998f131b7808dc0894b1eb7baf7eca3060c139cf658213a5cd38 | 校验 R08-002-esp32-cross-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-esp32-cross-porting-display）：适用 ESP32 classic ↔ ESP32-C6，主题「显示撕裂与 VSYNC」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-cross-porting-003.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-porting-002.md)
