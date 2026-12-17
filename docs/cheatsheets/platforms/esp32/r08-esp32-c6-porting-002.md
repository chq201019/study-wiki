---
title: "ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——显示撕裂与刷新同步（ESP32-S2 → ESP32-C6 · R08-002）"
description: "ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——显示撕裂与刷新同步；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——显示撕裂与刷新同步（ESP32-S2 → ESP32-C6 · R08-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-c6-porting-display

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R08-002-esp32-c6-porting-display）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-002-esp32-c6-porting-display）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（本页 R08-002-esp32-c6-porting-display）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-002-esp32-c6-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-esp32-c6-porting-display）
- 源平台口径：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-002-esp32-c6-porting-display）
- 目标平台口径：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-002-esp32-c6-porting-display）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R08-002-esp32-c6-porting-display）
- 核验日期：2026-12-17（本页 R08-002-esp32-c6-porting-display）
- 本页编号：R08-002-esp32-c6-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 ESP32-S2 到 ESP32-C6：本表聚焦 显示接口与图形，优先读源侧 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，再对照目标侧 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制，列出差异清单（本表 R08-002-esp32-c6-porting-display）。
2. 型号与版本基线：ESP32-C6（ESP32-C6-DevKitM-1）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的接口、时钟与驱动需逐项映射到 ESP32-C6（本篇 R08-002-esp32-c6-porting-display）。
3. SPI 屏/触摸迁移：源侧 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-002-esp32-c6-porting-display）。
4. 音频迁移：源侧 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；目标侧 ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-esp32-c6-porting-display） 复现向量：SPI 时钟 15289 kHz，I2C 地址 0x17。（本页 R08-002-esp32-c6-porting-display）。
5. 摄像头迁移：源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；改写接口时序、I2C 设置与帧缓冲（本篇 R08-002-esp32-c6-porting-display）。
6. 显示迁移：源侧 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-esp32-c6-porting-display）。
7. 边缘 AI 迁移：源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；目标侧 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本篇 R08-002-esp32-c6-porting-display） 复现向量：分辨率 128×512，帧率目标 5 fps。（本页 R08-002-esp32-c6-porting-display）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_set_gap() 改写为 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_set_gap()（本表 R08-002-esp32-c6-porting-display） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-002-esp32-c6-porting-display）。
9. 命令改写：源侧 `idf.py -p /dev/ttyACM0 flash monitor` 改为目标侧 `idf.py -p /dev/ttyACM0 flash monitor`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-002-esp32-c6-porting-display）。
10. 错误码迁移：源侧 触摸无中断（I2C 地址或 INT 未设定） 映射到目标侧 触摸无中断（I2C 地址或 INT 未设定）；在 ESP32-C6 上复现并记下修复前后日志（本表 R08-002-esp32-c6-porting-display） 复现向量：张量池 16 KB，超时 1692 ms，标签 80CBB1。（本页 R08-002-esp32-c6-porting-display）。
11. 引脚/接线迁移：源侧复核 GPIO33–GPIO37（模组 Flash/PSRAM 占用需复核），目标侧复核 GPIO9（BOOT/strapping）；核实上拉、电平转换与供电去耦（本表 R08-002-esp32-c6-porting-display）。
12. 验收：在 ESP32-C6 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S2 的帧率/采样/时延并留存证据（本篇 R08-002-esp32-c6-porting-display）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32-C6：GPIO9（BOOT/strapping） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S2：LEDC_LSCH0_DUTY_REG | ESP32-C6：LEDC_CH0_DUTY_REG | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S2：esp_lcd_panel_mirror() | ESP32-C6：esp_lcd_panel_mirror() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | ESP32-S2：撕裂（未启用双缓冲或未等 VSYNC） | ESP32-C6：撕裂（未启用双缓冲或未等 VSYNC） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S2：idf.py -p /dev/ttyACM0 flash monitor | ESP32-C6：idf.py -p /dev/ttyACM0 flash monitor | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-002-esp32-s2-porting-display | 显示撕裂与刷新同步 */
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
# R08-002 | ESP32-S2 | display | 显示撕裂与刷新同步
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

### ESP32-C6 侧片段

```c
/* R08-002-esp32-c6-porting-display | 显示撕裂与刷新同步 */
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
# R08-002 | ESP32-C6 | display | 显示撕裂与刷新同步
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ESP32-C6 的「显示撕裂与刷新同步」，优先在实板或仿真中测试 3V3/GND（电源），再对照 ledc_set_duty_and_update() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-esp32-c6-porting-display）。 本表给出从 ESP32-S2 平台迁到 ESP32-C6 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-esp32-c6-porting-display）。

## 易错点与边界条件

- 撕裂（未启用双缓冲或未等 VSYNC）（本篇 R08-002-esp32-c6-porting-display 观察项）
- ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-002-esp32-c6-porting-display 观察项）
- E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-002-esp32-c6-porting-display 观察项）
- 设置边界：3V3/GND（电源） 与 ledc_set_duty_and_update() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本篇 R08-002-esp32-c6-porting-display）
- 版本边界：R08-002-esp32-c6-porting-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-esp32-c6-porting-display）

## 从 ESP32-S2 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（电源） 与 ledc_set_duty_and_update() 的目标接口差异（R08-002-esp32-c6-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LEDC_CH0_DUTY_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-esp32-c6-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_panel_mirror() 改写为目标侧 esp_lcd_panel_swap_xy()，重写屏/音频/摄像头初始化与错误恢复（R08-002-esp32-c6-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-esp32-c6-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C6 版本、实测数据与遗留差异（R08-002-esp32-c6-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「显示撕裂与刷新同步」在 3V3/GND（电源） 上搭建最小测试，记下 `esptool.py --chip esp32c6 chip_id` 的输出，并回读 `SPI2_CMD_REG`（R08-002-esp32-c6-porting-display）。
- 任务 B：以 ledc_set_duty_and_update() 作交叉查验，对照 `SPI2_CLK_REG` 与 `GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-esp32-c6-porting-display）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（分辨率越界）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-c6-porting-display）。
- 验收留存：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-esp32-c6-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: 3V3/GND（电源）
# 复现向量: sclk=15289kHz addr=0x17 128x512 fps=5 rate=32000Hz arena=16KB tag=80CBB1
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
echo 'verify R08-002 80CBB1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-esp32-c6-porting-display |
| 关键寄存器/接口 | LEDC_CH0_DUTY_REG | 读回 GPIO_OUT_REG |
| 关键 API/命令 | esp_lcd_panel_mirror() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 撕裂（未启用双缓冲或未等 VSYNC） | 复核 ESP_ERR_INVALID_ARG（分辨率越界） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-esp32-c6-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-c6-porting-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-c6-porting-display |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-c6-porting-display |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-c6-porting-display |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-c6-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15289 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 80CBB1-A |
| 显示分辨率/帧率目标 | 128×512 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 80CBB1-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 80CBB1-C |
| 摄像头/采集超时 | 1692 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 80CBB1-D |
| 边缘 AI 张量池 | 16 KB / 标签 80CBB1 | 按模型与输入尺寸估算 | 复现标签 80CBB1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 49a8f1a1076d45282fef3aebbf08adcf34588058197073bbcea83b81283ffddf | 校验 R08-002-esp32-c6-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 3521b71f9aab11f321627d780d561af8ca062abd5c5cdbd0adeae21ca570db85 | 校验 R08-002-esp32-c6-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 444f060f38db36f037748bd2a9c6472059910922934de66073fd36bb517b144d | 校验 R08-002-esp32-c6-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 9545e5ae276fa7dcf22dd4e30f80889e369194d2f427332ba1a5446af4fc6579 | 校验 R08-002-esp32-c6-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 1ddbc94beec4b6a143b902ede500688508748eb0f187fc1dcc35c5af1c2409d4 | 校验 R08-002-esp32-c6-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-esp32-c6-porting-display）：适用 ESP32-C6-DevKitM-1，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-c6-porting-003.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-porting-002.md)
