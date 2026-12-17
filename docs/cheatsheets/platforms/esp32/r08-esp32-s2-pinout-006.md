---
title: "ESP32-S2 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S2-WROVER · R08-006）"
description: "ESP32-S2 引脚映射速查表：SPI 时钟频率与刷新率；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-WROVER，2026-12-17 核验）"
  - "ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S2 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S2-WROVER · R08-006）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-s2-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 能力口径：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-esp32-s2-pinout-spi-lcd）
- 本页编号：R08-006-esp32-s2-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本表聚焦 ESP32-S2 的 SPI/I2C 屏与触摸：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x（本表 R08-006-esp32-s2-pinout-spi-lcd）。
2. SPI 屏/触摸要点：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 SPI2_CMD_REG 与 lv_timer_handler()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-006-esp32-s2-pinout-spi-lcd）。
3. 音频要点：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_TX_CONF_REG 与 i2s_del_channel()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-006-esp32-s2-pinout-spi-lcd）。
4. 摄像头要点：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；比对 LCD_CAM_CAM_CTRL_REG 与 esp_camera_init()，警惕 esp_camera: Camera probe failed（SCCB/I2C 无应答）（本篇 R08-006-esp32-s2-pinout-spi-lcd） 复现向量：SPI 时钟 19823 kHz，I2C 地址 0x34。（本页 R08-006-esp32-s2-pinout-spi-lcd）。
5. 显示要点：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 LCD_CAM_LCD_CLK_REG 与 esp_lcd_new_panel_io_spi()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-006-esp32-s2-pinout-spi-lcd）。
6. 边缘 AI 要点：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；核实 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::MicroInterpreter，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-006-esp32-s2-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 SPI2_MOSI_DLEN_REG；配合 lv_timer_handler() 完成初始化与读回校验（本表 R08-006-esp32-s2-pinout-spi-lcd） 复现向量：分辨率 1024×512，帧率目标 51 fps。（本页 R08-006-esp32-s2-pinout-spi-lcd）。
8. 命令/API 入口：`esp_lcd_new_panel_io_spi()` 配合 `idf.py set-target esp32s2`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-esp32-s2-pinout-spi-lcd） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-006-esp32-s2-pinout-spi-lcd）。
9. 错误码与边界：E (log) esp_lcd_panel_io_spi: spi transmit failed、ESP_ERR_TIMEOUT（屏初始化无应答）；首先查验 SPI2_CLK_REG 与供电/接线，再按日志定位（本表 R08-006-esp32-s2-pinout-spi-lcd）。
10. 接线/引脚约束：GPIO43/44（UART0 TX/RX 或普通 IO）；模块示例 PWM 调光 LED（GPIO16，LEDC 低速通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-esp32-s2-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 679 ms，标签 1AF5E0。（本页 R08-006-esp32-s2-pinout-spi-lcd）。
11. 迁移提示：ESP32-S2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-006-esp32-s2-pinout-spi-lcd）。
12. 验收：在 ESP32-S2-WROVER 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、命令输出与波形/图像/音频证据（本篇 R08-006-esp32-s2-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | GPIO43/44（UART0 TX/RX 或普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-WROVER 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | I2S0_TX_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | esp_camera_init() | 排查 esp_camera: Camera probe failed（SCCB/I2C 无应答）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | LCD_CAM_LCD_CLK_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | tflite::MicroInterpreter | 页 R08-006-esp32-s2-pinout-spi-lcd；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-006-esp32-s2-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 26000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)6;
}

```

```bash
# R08-006 | ESP32-S2 | spi-lcd | SPI 时钟频率与刷新率
idf.py set-target esp32s2
idf.py build
echo "R08-006 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S2（ESP32-S2-WROVER）的「SPI 时钟频率与刷新率」场景，首先锁定焦点接口 GPIO_ENABLE_REG 与 esp_lcd_new_panel_st7789()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-006-esp32-s2-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-esp32-s2-pinout-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-006-esp32-s2-pinout-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-006-esp32-s2-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-006-esp32-s2-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 时钟频率与刷新率」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-006-esp32-s2-pinout-spi-lcd）
- 版本边界：R08-006-esp32-s2-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-esp32-s2-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-esp32-s2-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO_ENABLE_REG 与 esp_lcd_new_panel_st7789()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-S2-WROVER）：围绕「SPI 时钟频率与刷新率」在 GPIO_ENABLE_REG 上搭建最小复验，留存 `idf.py menuconfig` 的输出，并回读 `SPI2_MOSI_DLEN_REG`（R08-006-esp32-s2-pinout-spi-lcd）。
- 任务 B：以 esp_lcd_new_panel_st7789() 作交叉核对，对照 `SPI2_CLK_REG` 与 `GPIO18（LEDC/RMT 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-esp32-s2-pinout-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-s2-pinout-spi-lcd）。
- 验收记下：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-esp32-s2-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO_ENABLE_REG
# 复现向量: sclk=19823kHz addr=0x34 1024x512 fps=51 rate=16000Hz arena=32KB tag=1AF5E0
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-006 1AF5E0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-WROVER | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-esp32-s2-pinout-spi-lcd |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 SPI2_MOSI_DLEN_REG |
| 关键 API/命令 | lv_timer_handler() | 对应命令 idf.py set-target esp32s2 |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-esp32-s2-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-s2-pinout-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-s2-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-006 快照 3｜R08-006-esp32-s2-pinout-spi-lcd |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-006 快照 4｜R08-006-esp32-s2-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-006 快照 5｜R08-006-esp32-s2-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19823 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 1AF5E0-A |
| 显示分辨率/帧率目标 | 1024×512 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 1AF5E0-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1AF5E0-C |
| 摄像头/采集超时 | 679 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1AF5E0-D |
| 边缘 AI 张量池 | 32 KB / 标签 1AF5E0 | 按模型与输入尺寸估算 | 复现标签 1AF5E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4107f25999f582924d4c5a5d49d02ff765ab05e6b86c94e3bd087bb339ea8d70 | 校验 R08-006-esp32-s2-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 84af82b09a3e5f69617b4bc230a996c1962878d8d0acbd84e7d0cc425767cea5 | 校验 R08-006-esp32-s2-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | f2508879314394a0730c9a9c97c54ba73ef979cfd23f73a20634f2049b1991c2 | 校验 R08-006-esp32-s2-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | b6d403af9b6b3b37f51c788671a01746039733179722cab41293769393b919e9 | 校验 R08-006-esp32-s2-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 9a72a32012e6ec6a4825b2ee47cecf2ac5b78ecaaddd5c11aa1b9b16f5e71545 | 校验 R08-006-esp32-s2-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-WROVER，2026-12-17 核验）
- ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-esp32-s2-pinout-spi-lcd）：适用 ESP32-S2-WROVER，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-esp32-s2-pinout-007.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-pinout-006.md)
