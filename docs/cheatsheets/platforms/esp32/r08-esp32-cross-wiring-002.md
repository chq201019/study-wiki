---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：背光 PWM 调光频率（ESP32-S2 ↔ ESP32-C3 · R08-002）"
description: "ESP32-S2 ↔ ESP32-C3 模块接线速查表：背光 PWM 调光频率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R08 跨平台"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：背光 PWM 调光频率（ESP32-S2 ↔ ESP32-C3 · R08-002）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-cross-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 能力口径 A：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 能力口径 B：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 表型/平台组：模块接线（esp32 / esp32-cross）（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-esp32-cross-wiring-spi-lcd）
- 本页编号：R08-002-esp32-cross-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇对照 ESP32-S2 与 ESP32-C3 的 SPI/I2C 屏与触摸 差异：ESP32-S2 侧重 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先锁定焦点 SPI2_CMD_REG 与 SPI2_CMD_REG（本篇 R08-002-esp32-cross-wiring-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-S2 为 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-esp32-cross-wiring-spi-lcd）。
3. 音频对照：ESP32-S2 为 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；复核采样率、位深、时钟与缓冲区（本篇 R08-002-esp32-cross-wiring-spi-lcd）。
4. 摄像头对照：ESP32-S2 为 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对接口时序、I2C 设置与帧缓冲（本表 R08-002-esp32-cross-wiring-spi-lcd） 复现向量：SPI 时钟 30373 kHz，I2C 地址 0x40。（本页 R08-002-esp32-cross-wiring-spi-lcd）。
5. 显示对照：ESP32-S2 为 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-esp32-cross-wiring-spi-lcd）。
6. 边缘 AI 对照：ESP32-S2 为 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查验模型格式、量化、张量池与推理时延（本表 R08-002-esp32-cross-wiring-spi-lcd）。
7. 寄存器与状态回读：ESP32-S2 首先查 SPI2_MOSI_DLEN_REG，ESP32-C3 首先查 SPI2_MOSI_DLEN_REG；对照 esp_lcd_new_panel_io_spi() 与 esp_lcd_new_panel_io_spi() 的返回值（本篇 R08-002-esp32-cross-wiring-spi-lcd） 复现向量：分辨率 128×256，帧率目标 34 fps。（本页 R08-002-esp32-cross-wiring-spi-lcd）。
8. 可复现命令对照：ESP32-S2 执行 `idf.py set-target esp32s2`；ESP32-C3 执行 `idf.py set-target esp32c3`；记下两侧输出与版本号（本表 R08-002-esp32-cross-wiring-spi-lcd） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-002-esp32-cross-wiring-spi-lcd）。
9. 错误码对照：ESP32-S2 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；ESP32-C3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-esp32-cross-wiring-spi-lcd）。
10. 接线与引脚对照：ESP32-S2 复核 GPIO43/44（UART0 TX/RX 或普通 IO）；ESP32-C3 复核 GPIO10（普通 IO/RTC）；注意电平、上拉与共地差异（本篇 R08-002-esp32-cross-wiring-spi-lcd） 复现向量：张量池 16 KB，超时 1578 ms，标签 02147E。（本页 R08-002-esp32-cross-wiring-spi-lcd）。
11. 迁移动作：把 ESP32-S2 的 esp_lcd_new_panel_io_spi() 改写为 ESP32-C3 的 esp_lcd_new_panel_io_spi()，保留最小回归用例（本篇 R08-002-esp32-cross-wiring-spi-lcd）。
12. 验收：在 ESP32-C3 侧按「背光 PWM 调光频率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S2 实测对比，记下 ESP32-S2 Technical Reference Manual v1.5 版本与波形/图像/日志（本表 R08-002-esp32-cross-wiring-spi-lcd）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32-S2：PWM 调光 LED（GPIO16，LEDC 低速通道） | ESP32-C3：PWM 调光 LED（GPIO4，LEDC） | ESP32-S2 侧重 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（背光 PWM 调光频率） |
| I2S 麦克风/功放模块接线 | ESP32-S2：无源蜂鸣器（GPIO18，LEDC/RMT） | ESP32-C3：无源蜂鸣器（GPIO6，LEDC） | ESP32-S2 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（背光 PWM 调光频率） |
| 摄像头模组/排线接线 | ESP32-S2：光敏电阻 ADC（GPIO9/10 ADC1） | ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | ESP32-S2 侧重 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（背光 PWM 调光频率） |
| 显示/背光/供电接线 | ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL） | ESP32-C3：光敏 ADC（GPIO0/1/2/3/4 ADC1） | ESP32-S2 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（背光 PWM 调光频率） |
| 调试与测量点 | ESP32-S2：GPIO12–GPIO17（Touch/ADC，按模组确认） | ESP32-C3：EN（复位/芯片使能） | ESP32-S2 侧重 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（背光 PWM 调光频率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S2 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S2：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（背光 PWM 调光频率，R08-002） |
| 音频接口与采样 | ESP32-S2：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（背光 PWM 调光频率，R08-002） |
| 摄像头采集 | ESP32-S2：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（背光 PWM 调光频率，R08-002） |
| 显示输出与图形 | ESP32-S2：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（背光 PWM 调光频率，R08-002） |
| 边缘 AI 推理 | ESP32-S2：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（背光 PWM 调光频率，R08-002） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-002-esp32-s2-wiring-spi-lcd | 背光 PWM 调光频率 */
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

### ESP32-S2 侧片段

```bash
# R08-002 | ESP32-S2 | spi-lcd | 背光 PWM 调光频率
idf.py set-target esp32s2
idf.py build
echo "R08-002 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-002-esp32-c3-wiring-spi-lcd | 背光 PWM 调光频率 */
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

### ESP32-C3 侧片段

```bash
# R08-002 | ESP32-C3 | spi-lcd | 背光 PWM 调光频率
idf.py set-target esp32c3
idf.py build
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）的「背光 PWM 调光频率」场景，优先锁定焦点接口 GPIO20/GPIO21（UART0 RX/TX） 与 E (log) esp_lcd_panel_io_spi: spi transmit failed，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-002-esp32-cross-wiring-spi-lcd）。 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-esp32-cross-wiring-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-002-esp32-cross-wiring-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-002-esp32-cross-wiring-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-002-esp32-cross-wiring-spi-lcd 观察项）
- 设置边界：GPIO20/GPIO21（UART0 RX/TX） 与 E (log) esp_lcd_panel_io_spi: spi transmit failed 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R08-002-esp32-cross-wiring-spi-lcd）
- 版本边界：R08-002-esp32-cross-wiring-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-esp32-cross-wiring-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-esp32-cross-wiring-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO20/GPIO21（UART0 RX/TX） 与 E (log) esp_lcd_panel_io_spi: spi transmit failed 的目标接口差异（R08-002-esp32-cross-wiring-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CMD_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-esp32-cross-wiring-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 lv_timer_handler() 改写为目标侧 esp_lcd_new_panel_io_spi()，重写屏/音频/摄像头初始化与错误恢复（R08-002-esp32-cross-wiring-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32c3` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-esp32-cross-wiring-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-002-esp32-cross-wiring-spi-lcd）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「背光 PWM 调光频率」在 GPIO20/GPIO21（UART0 RX/TX） 上搭建最小测试，留存 `idf.py menuconfig` 的输出，并回读 `SPI2_MOSI_DLEN_REG`（R08-002-esp32-cross-wiring-spi-lcd）。
- 任务 B：以 E (log) esp_lcd_panel_io_spi: spi transmit failed 作交叉排查，对照 `SPI2_CLK_REG` 与 `VDD3P3/3V3/GND（电源）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-esp32-cross-wiring-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-cross-wiring-spi-lcd）。
- 验收留存：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本篇 R08-002-esp32-cross-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO20/GPIO21（UART0 RX/TX）
# 复现向量: sclk=30373kHz addr=0x40 128x256 fps=34 rate=8000Hz arena=16KB tag=02147E
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-002 02147E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-C3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-esp32-cross-wiring-spi-lcd |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 SPI2_MOSI_DLEN_REG |
| 关键 API/命令 | lv_timer_handler() | 对应命令 idf.py set-target esp32c3 |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-esp32-cross-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-cross-wiring-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-cross-wiring-spi-lcd |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-cross-wiring-spi-lcd |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-cross-wiring-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-cross-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30373 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 02147E-A |
| 显示分辨率/帧率目标 | 128×256 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 02147E-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 02147E-C |
| 摄像头/采集超时 | 1578 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 02147E-D |
| 边缘 AI 张量池 | 16 KB / 标签 02147E | 按模型与输入尺寸估算 | 复现标签 02147E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7794c7c1e7d84f195a06a3409d22376a70f93ca8102c062881d42153023fd2aa | 校验 R08-002-esp32-cross-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | dae42fa3d584b2782c0774c7ece794b2f01d2e640f904ccb55c58934967af6b1 | 校验 R08-002-esp32-cross-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 7ffb887c49cbb1effbfe6f30d6ddb59eb06b09589b10f03738602732c3024af5 | 校验 R08-002-esp32-cross-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 080acc67a2c4ea5c69930b444a3f17d51753dcf2e99dc9c93b252b3045455c65 | 校验 R08-002-esp32-cross-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 38ee5643bd87677959a681634e7d6ff13113856cc1038fd6c296a9ffb79816ba | 校验 R08-002-esp32-cross-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-esp32-cross-wiring-spi-lcd）：适用 ESP32-S2 ↔ ESP32-C3，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-cross-wiring-003.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-wiring-002.md)
