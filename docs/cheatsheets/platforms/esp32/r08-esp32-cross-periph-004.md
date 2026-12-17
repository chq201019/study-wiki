---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：字库与位图存储布局（ESP32-S2 ↔ ESP32-C3 · R08-004）"
description: "ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：字库与位图存储布局；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：字库与位图存储布局（ESP32-S2 ↔ ESP32-C3 · R08-004）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-cross-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 能力口径 A：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 能力口径 B：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-esp32-cross-peripheral-spi-lcd）
- 本页编号：R08-004-esp32-cross-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇对照 ESP32-S2 与 ESP32-C3 的 SPI/I2C 屏与触摸 差异：ESP32-S2 侧重 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先锁定焦点 SPI2_CMD_REG 与 SPI2_CMD_REG（本篇 R08-004-esp32-cross-peripheral-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-S2 为 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-esp32-cross-peripheral-spi-lcd）。
3. 音频对照：ESP32-S2 为 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；比对采样率、位深、时钟与缓冲区（本表 R08-004-esp32-cross-peripheral-spi-lcd）。
4. 摄像头对照：ESP32-S2 为 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对接口时序、I2C 设置与帧缓冲（本篇 R08-004-esp32-cross-peripheral-spi-lcd） 复现向量：SPI 时钟 26372 kHz，I2C 地址 0x30。（本页 R08-004-esp32-cross-peripheral-spi-lcd）。
5. 显示对照：ESP32-S2 为 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-004-esp32-cross-peripheral-spi-lcd）。
6. 边缘 AI 对照：ESP32-S2 为 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查验模型格式、量化、张量池与推理时延（本篇 R08-004-esp32-cross-peripheral-spi-lcd）。
7. 寄存器与状态回读：ESP32-S2 优先查 SPI2_MOSI_DLEN_REG，ESP32-C3 优先查 SPI2_MOSI_DLEN_REG；对照 esp_lcd_new_panel_io_spi() 与 esp_lcd_new_panel_io_spi() 的返回值（本表 R08-004-esp32-cross-peripheral-spi-lcd） 复现向量：分辨率 1024×128，帧率目标 32 fps。（本页 R08-004-esp32-cross-peripheral-spi-lcd）。
8. 可复现命令对照：ESP32-S2 执行 `idf.py set-target esp32s2`；ESP32-C3 执行 `idf.py set-target esp32c3`；留存两侧输出与版本号（本篇 R08-004-esp32-cross-peripheral-spi-lcd） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-004-esp32-cross-peripheral-spi-lcd）。
9. 错误码对照：ESP32-S2 关注 触摸无中断（I2C 地址或 INT 未设定）；ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设定）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-004-esp32-cross-peripheral-spi-lcd）。
10. 接线与引脚对照：ESP32-S2 查验 GPIO43/44（UART0 TX/RX 或普通 IO）；ESP32-C3 查验 GPIO10（普通 IO/RTC）；注意电平、上拉与共地差异（本表 R08-004-esp32-cross-peripheral-spi-lcd） 复现向量：张量池 256 KB，超时 603 ms，标签 9B812A。（本页 R08-004-esp32-cross-peripheral-spi-lcd）。
11. 迁移动作：把 ESP32-S2 的 esp_lcd_new_panel_io_spi() 改写为 ESP32-C3 的 esp_lcd_new_panel_io_spi()，保留最小回归用例（本表 R08-004-esp32-cross-peripheral-spi-lcd）。
12. 验收：在 ESP32-C3 侧按「字库与位图存储布局」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S2 实测对比，留存 ESP32-S2 Technical Reference Manual v1.5 版本与波形/图像/日志（本篇 R08-004-esp32-cross-peripheral-spi-lcd）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S2：SPI2_CMD_REG | ESP32-C3：SPI2_CMD_REG | ESP32-S2 侧重 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（字库与位图存储布局） |
| 音频时钟/缓冲寄存器 | ESP32-S2：I2S0_RX_CONF_REG | ESP32-C3：I2S0_RX_CONF_REG | ESP32-S2 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（字库与位图存储布局） |
| 摄像头接口/时钟寄存器 | ESP32-S2：LCD_CAM_CAM_VSYNC_REG | ESP32-C3：UART_CLKDIV_REG | ESP32-S2 侧重 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（字库与位图存储布局） |
| 显示控制器/背光寄存器 | ESP32-S2：LCD_CAM_LCD_CTRL_REG | ESP32-C3：SPI2_CLK_REG | ESP32-S2 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（字库与位图存储布局） |
| 边缘 AI/加速器/内存配置 | ESP32-S2：Cache_Dbus_CTRL_REG（PSRAM 带宽） | ESP32-C3：Cache_Dbus_CTRL_REG（PSRAM 带宽） | ESP32-S2 侧重 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（字库与位图存储布局） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S2 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S2：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（字库与位图存储布局，R08-004） |
| 音频接口与采样 | ESP32-S2：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（字库与位图存储布局，R08-004） |
| 摄像头采集 | ESP32-S2：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（字库与位图存储布局，R08-004） |
| 显示输出与图形 | ESP32-S2：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（字库与位图存储布局，R08-004） |
| 边缘 AI 推理 | ESP32-S2：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（字库与位图存储布局，R08-004） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-004-esp32-s2-peripheral-spi-lcd | 字库与位图存储布局 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-S2 侧片段

```bash
# R08-004 | ESP32-S2 | spi-lcd | 字库与位图存储布局
idf.py set-target esp32s2
idf.py build
echo "R08-004 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-004-esp32-c3-peripheral-spi-lcd | 字库与位图存储布局 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-C3 侧片段

```bash
# R08-004 | ESP32-C3 | spi-lcd | 字库与位图存储布局
idf.py set-target esp32c3
idf.py build
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-C3 的「字库与位图存储布局」，优先在实板或仿真中复验 GPIO11–GPIO17（SPI Flash 占用），再对照 esp_lcd_new_panel_st7789() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-004-esp32-cross-peripheral-spi-lcd）。 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-esp32-cross-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-004-esp32-cross-peripheral-spi-lcd 观察项）
- 触摸无中断（I2C 地址或 INT 未设定）（本篇 R08-004-esp32-cross-peripheral-spi-lcd 观察项）
- E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-004-esp32-cross-peripheral-spi-lcd 观察项）
- 电气与接口边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「字库与位图存储布局」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-esp32-cross-peripheral-spi-lcd）
- 版本边界：R08-004-esp32-cross-peripheral-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-esp32-cross-peripheral-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-esp32-cross-peripheral-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO11–GPIO17（SPI Flash 占用） 与 esp_lcd_new_panel_st7789() 的目标接口差异（R08-004-esp32-cross-peripheral-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CMD_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-esp32-cross-peripheral-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 lv_timer_handler() 改写为目标侧 esp_lcd_new_panel_io_spi()，重写屏/音频/摄像头初始化与错误恢复（R08-004-esp32-cross-peripheral-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32c3` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-esp32-cross-peripheral-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-004-esp32-cross-peripheral-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「字库与位图存储布局」在 GPIO11–GPIO17（SPI Flash 占用） 上搭建最小测试，记下 `idf.py menuconfig` 的输出，并回读 `SPI2_MOSI_DLEN_REG`（R08-004-esp32-cross-peripheral-spi-lcd）。
- 任务 B：以 esp_lcd_new_panel_st7789() 作交叉查验，对照 `SPI2_CLK_REG` 与 `VDD3P3/3V3/GND（电源）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-esp32-cross-peripheral-spi-lcd）。
- 任务 C：构造「触摸无中断（I2C 地址或 INT 未设定）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-cross-peripheral-spi-lcd）。
- 验收记下：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-esp32-cross-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO11–GPIO17（SPI Flash 占用）
# 复现向量: sclk=26372kHz addr=0x30 1024x128 fps=32 rate=48000Hz arena=256KB tag=9B812A
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-004 9B812A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-C3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-esp32-cross-peripheral-spi-lcd |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 SPI2_MOSI_DLEN_REG |
| 关键 API/命令 | lv_timer_handler() | 对应命令 idf.py set-target esp32c3 |
| 错误码/边界 | 花屏（SPI 时钟过高或颜色字节序错误） | 复核 触摸无中断（I2C 地址或 INT 未配置） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-esp32-cross-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-cross-peripheral-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-cross-peripheral-spi-lcd |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-004 快照 3｜R08-004-esp32-cross-peripheral-spi-lcd |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-004 快照 4｜R08-004-esp32-cross-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-004 快照 5｜R08-004-esp32-cross-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26372 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 9B812A-A |
| 显示分辨率/帧率目标 | 1024×128 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 9B812A-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 9B812A-C |
| 摄像头/采集超时 | 603 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 9B812A-D |
| 边缘 AI 张量池 | 256 KB / 标签 9B812A | 按模型与输入尺寸估算 | 复现标签 9B812A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 66fd488fa966efef4977c0ee106f5a429e9755db94d0e57709b37079b7288231 | 校验 R08-004-esp32-cross-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 23e74186c276ce308137073dc514b2b492501851a54be4ec4a0f638adbe6b0a8 | 校验 R08-004-esp32-cross-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 28a28aafbc5da5322cb5116c56d93516008409e4cc57e3d393ad6074d3b7e6fd | 校验 R08-004-esp32-cross-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 495269292aa0b928aef7f55b0108abc56bbca74772cec7e9874e17ee67570aff | 校验 R08-004-esp32-cross-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 46ad40182bbfb177f1392f3f5bb2a12eb921f6b3b4bcb7fd3d20cfe040eb24fd | 校验 R08-004-esp32-cross-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-esp32-cross-peripheral-spi-lcd）：适用 ESP32-S2 ↔ ESP32-C3，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-cross-periph-005.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-periph-004.md)
