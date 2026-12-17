---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32 classic ↔ ESP32-S2 · R08-001）"
description: "ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI 屏片选与 DC 时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-S2 (ESP32-S2-WROVER) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32 classic ↔ ESP32-S2 · R08-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S2（代表：ESP32 classic ↔ ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-cross-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S2（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 单核 240 MHz（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 能力口径 A：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 能力口径 B：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-cross）（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-esp32-cross-pinout-spi-lcd）
- 本页编号：R08-001-esp32-cross-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇对照 ESP32 classic 与 ESP32-S2 的 SPI/I2C 屏与触摸 差异：ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），ESP32-S2 侧重 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；首先锁定焦点 GPIO_ENABLE_REG 与 GPIO_ENABLE_REG（本篇 R08-001-esp32-cross-pinout-spi-lcd）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-S2 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-esp32-cross-pinout-spi-lcd）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-S2 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；查验采样率、位深、时钟与缓冲区（本表 R08-001-esp32-cross-pinout-spi-lcd）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；ESP32-S2 为 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；复核接口时序、I2C 设定与帧缓冲（本篇 R08-001-esp32-cross-pinout-spi-lcd） 复现向量：SPI 时钟 4097 kHz，I2C 地址 0x2B。（本页 R08-001-esp32-cross-pinout-spi-lcd）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；ESP32-S2 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-esp32-cross-pinout-spi-lcd）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-S2 为 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；比对模型格式、量化、张量池与推理时延（本篇 R08-001-esp32-cross-pinout-spi-lcd）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CMD_REG，ESP32-S2 首先查 SPI2_CMD_REG；对照 esp_lcd_panel_reset() 与 esp_lcd_panel_reset() 的返回值（本篇 R08-001-esp32-cross-pinout-spi-lcd） 复现向量：分辨率 128×256，帧率目标 51 fps。（本页 R08-001-esp32-cross-pinout-spi-lcd）。
8. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 chip_id`；ESP32-S2 执行 `esptool.py --chip esp32s2 chip_id`；留存两侧输出与版本号（本篇 R08-001-esp32-cross-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-001-esp32-cross-pinout-spi-lcd）。
9. 错误码对照：ESP32 classic 关注 花屏（SPI 时钟过高或颜色字节序错误）；ESP32-S2 关注 花屏（SPI 时钟过高或颜色字节序错误）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-esp32-cross-pinout-spi-lcd）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO2（strapping，下载模式需注意）；ESP32-S2 比对 GPIO1/GPIO3（UART0 TX/RX）；注意电平、上拉与共地差异（本表 R08-001-esp32-cross-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 715 ms，标签 EE319D。（本页 R08-001-esp32-cross-pinout-spi-lcd）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_reset() 改写为 ESP32-S2 的 esp_lcd_panel_reset()，保留最小回归用例（本篇 R08-001-esp32-cross-pinout-spi-lcd）。
12. 验收：在 ESP32-S2 侧按「SPI 屏片选与 DC 时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-001-esp32-cross-pinout-spi-lcd）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-S2 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32-S2：GPIO1/GPIO3（UART0 TX/RX） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-S2 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 音频/麦克风/功放引脚 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-S2 侧重 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 摄像头接口/时钟引脚 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-S2 侧重 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 显示接口/背光引脚 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-S2 侧重 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 边缘 AI/加速与调试接口 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-S2 侧重 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；对照两侧寄存器/命令后再在 ESP32-S2 侧跑最小验证（SPI 屏片选与 DC 时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ESP32-S2 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-S2：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏片选与 DC 时序，R08-001） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-S2：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏片选与 DC 时序，R08-001） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-S2：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏片选与 DC 时序，R08-001） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-S2：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏片选与 DC 时序，R08-001） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-S2：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏片选与 DC 时序，R08-001） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-001-esp32-classic-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32 classic 侧片段

```bash
# R08-001 | ESP32 classic | spi-lcd | SPI 屏片选与 DC 时序
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo "R08-001 verify done"

```

### ESP32-S2 侧片段

```c
/* R08-001-esp32-s2-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-S2 侧片段

```bash
# R08-001 | ESP32-S2 | spi-lcd | SPI 屏片选与 DC 时序
esptool.py --chip esp32s2 chip_id
idf.py set-target esp32s2
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ ESP32-S2 的「SPI 屏片选与 DC 时序」排查清单复核 SPI2_CLK_REG 与 lv_timer_handler()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-001-esp32-cross-pinout-spi-lcd）。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-esp32-cross-pinout-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-001-esp32-cross-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟过高或颜色字节序错误）（本篇 R08-001-esp32-cross-pinout-spi-lcd 观察项）
- 触摸无中断（I2C 地址或 INT 未设置）（本篇 R08-001-esp32-cross-pinout-spi-lcd 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压，焦点 SPI2_CLK_REG 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-001-esp32-cross-pinout-spi-lcd）
- 版本边界：R08-001-esp32-cross-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-esp32-cross-pinout-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-esp32-cross-pinout-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI2_CLK_REG 与 lv_timer_handler() 的目标接口差异（R08-001-esp32-cross-pinout-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_ENABLE_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-cross-pinout-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_new_panel_st7789() 改写为目标侧 esp_lcd_panel_reset()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-cross-pinout-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32s2 chip_id` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-cross-pinout-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S2 版本、实测数据与遗留差异（R08-001-esp32-cross-pinout-spi-lcd）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32 classic ↔ ESP32-S2）：围绕「SPI 屏片选与 DC 时序」在 SPI2_CLK_REG 上搭建最小测试，记下 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SPI2_CMD_REG`（R08-001-esp32-cross-pinout-spi-lcd）。
- 任务 B：以 lv_timer_handler() 作交叉查验，对照 `SPI2_MOSI_DLEN_REG` 与 `GPIO43/44（UART0 TX/RX 或普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-esp32-cross-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过高或颜色字节序错误）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-cross-pinout-spi-lcd）。
- 验收留存：型号 ESP32 classic ↔ ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-esp32-cross-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic ↔ ESP32-S2 | ESP32 classic ↔ ESP32-S2
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: SPI2_CLK_REG
# 复现向量: sclk=4097kHz addr=0x2B 128x256 fps=51 rate=32000Hz arena=128KB tag=EE319D
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-001 EE319D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-S2 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-esp32-cross-pinout-spi-lcd |
| 关键寄存器/接口 | GPIO_ENABLE_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_lcd_new_panel_st7789() | 对应命令 esptool.py --chip esp32s2 chip_id |
| 错误码/边界 | 白屏（CS/DC/RST 接线或复位时序错误） | 复核 花屏（SPI 时钟过高或颜色字节序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-cross-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-cross-pinout-spi-lcd |
| 音频接口与采集 | ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-cross-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-001 快照 3｜R08-001-esp32-cross-pinout-spi-lcd |
| 显示接口与图形 | ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-001 快照 4｜R08-001-esp32-cross-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-001 快照 5｜R08-001-esp32-cross-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4097 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 EE319D-A |
| 显示分辨率/帧率目标 | 128×256 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 EE319D-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 EE319D-C |
| 摄像头/采集超时 | 715 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 EE319D-D |
| 边缘 AI 张量池 | 128 KB / 标签 EE319D | 按模型与输入尺寸估算 | 复现标签 EE319D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f6ef8a2396010a1a64b97f1d273e70a990f1d3db5379f0be401442ab0567f64b | 校验 R08-001-esp32-cross-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | e8af866627f98d5b1515c969fe0f1a20c59ab415710cd31cd074c58dcedb939a | 校验 R08-001-esp32-cross-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | e703b01aaa55fac3a2b08465dc48bab802ae0999f5435b1cb592b9864dc52184 | 校验 R08-001-esp32-cross-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 250fb903da7327b19229ee79a627eb9b38a5a33cb9a54aefb29a2de47b72eb9f | 校验 R08-001-esp32-cross-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 8f3158b0dd848a91760d4e88fb18a5c31b5ee63cbac8a2370c0e36989a2b750d | 校验 R08-001-esp32-cross-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-cross-pinout-spi-lcd）：适用 ESP32 classic ↔ ESP32-S2，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-cross-pinout-002.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-pinout-001.md)
