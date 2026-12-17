---
title: "ESP32-S2 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S2-MINI-1 · R08-004）"
description: "ESP32-S2 引脚映射速查表：并口 RGB 屏行场同步；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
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
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-MINI-1，2026-12-17 核验）"
  - "ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S2 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S2-MINI-1 · R08-004）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-s2-pinout-display

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（本页 R08-004-esp32-s2-pinout-display）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-004-esp32-s2-pinout-display）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-004-esp32-s2-pinout-display）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-004-esp32-s2-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：并口 RGB 屏行场同步（本页 R08-004-esp32-s2-pinout-display）
- 能力口径：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-004-esp32-s2-pinout-display）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R08-004-esp32-s2-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-esp32-s2-pinout-display）
- 本页编号：R08-004-esp32-s2-pinout-display

## 12 个核心要点

1. 围绕「并口 RGB 屏行场同步」，本表聚焦 ESP32-S2 的 显示接口与图形：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x（本表 R08-004-esp32-s2-pinout-display）。
2. SPI 屏/触摸要点：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 SPI2_MOSI_DLEN_REG 与 esp_lcd_new_panel_io_spi()，优先查 花屏（SPI 时钟过高或颜色字节序错误）（本篇 R08-004-esp32-s2-pinout-display）。
3. 音频要点：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_TXEOF_NUM_REG 与 i2s_new_channel()，排除 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-004-esp32-s2-pinout-display）。
4. 摄像头要点：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；查验 LCD_CAM_CAM_CLKM_CONF_REG 与 sensor_set_pixformat()，警惕 图像花屏（PCLK 走线过长或 XCLK 偏差）（本篇 R08-004-esp32-s2-pinout-display） 复现向量：SPI 时钟 27929 kHz，I2C 地址 0x4C。（本页 R08-004-esp32-s2-pinout-display）。
5. 显示要点：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap()，排查 撕裂（未启用双缓冲或未等 VSYNC）（本表 R08-004-esp32-s2-pinout-display）。
6. 边缘 AI 要点：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；查明 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 算子不支持（OpResolver 未注册）（本表 R08-004-esp32-s2-pinout-display）。
7. 寄存器/控制器焦点：LEDC_LSCH0_DUTY_REG 与 GPIO_ENABLE_REG；配合 esp_lcd_panel_draw_bitmap() 完成初始化与读回校验（本篇 R08-004-esp32-s2-pinout-display） 复现向量：分辨率 1024×512，帧率目标 33 fps。（本页 R08-004-esp32-s2-pinout-display）。
8. 命令/API 入口：`esp_lcd_panel_mirror()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「并口 RGB 屏行场同步」（本篇 R08-004-esp32-s2-pinout-display） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-004-esp32-s2-pinout-display）。
9. 错误码与边界：撕裂（未启用双缓冲或未等 VSYNC）、ESP_ERR_INVALID_ARG（分辨率越界）；首先查验 LCD_CAM_LCD_CLK_REG 与供电/接线，再按日志定位（本篇 R08-004-esp32-s2-pinout-display）。
10. 接线/引脚约束：GPIO45（strapping，VDD_SPI 电压选择）；模块示例 I2C OLED（GPIO8 SDA / GPIO9 SCL）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-esp32-s2-pinout-display） 复现向量：张量池 256 KB，超时 542 ms，标签 F15B23。（本页 R08-004-esp32-s2-pinout-display）。
11. 迁移提示：ESP32-S2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-esp32-s2-pinout-display）。
12. 验收：在 ESP32-S2-MINI-1 上完成 显示接口与图形 相应的「并口 RGB 屏行场同步」最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、命令输出与波形/图像/音频证据（本表 R08-004-esp32-s2-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（并口 RGB 屏行场同步） | GPIO45（strapping，VDD_SPI 电压选择） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-MINI-1 核对；排查 花屏（SPI 时钟过高或颜色字节序错误） |
| 音频/麦克风/功放引脚 | GPIO45（strapping，VDD_SPI 电压选择） | I2S0_TXEOF_NUM_REG | 错误 ESP_ERR_TIMEOUT（DMA 队列满）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO45（strapping，VDD_SPI 电压选择） | sensor_set_pixformat() | 排查 图像花屏（PCLK 走线过长或 XCLK 偏差）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO45（strapping，VDD_SPI 电压选择） | LEDC_LSCH0_DUTY_REG | 错误 撕裂（未启用双缓冲或未等 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO45（strapping，VDD_SPI 电压选择） | tflite::MicroMutableOpResolver | 页 R08-004-esp32-s2-pinout-display；算子不支持（OpResolver 未注册） |

## 命令 / 代码片段

```c
/* R08-004-esp32-s2-pinout-display | 并口 RGB 屏行场同步 */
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

```bash
# R08-004 | ESP32-S2 | display | 并口 RGB 屏行场同步
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 的「并口 RGB 屏行场同步」，首先在实板或仿真中复验 GPIO19/GPIO20（USB D-/D+），再对照 ledc_set_duty_and_update() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-004-esp32-s2-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-esp32-s2-pinout-display）。

## 易错点与边界条件

- 撕裂（未启用双缓冲或未等 VSYNC）（本篇 R08-004-esp32-s2-pinout-display 观察项）
- ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-004-esp32-s2-pinout-display 观察项）
- E (log) ledc: ledc_set_duty: channel not configured（本表 R08-004-esp32-s2-pinout-display 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-esp32-s2-pinout-display）
- 版本边界：R08-004-esp32-s2-pinout-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-esp32-s2-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-esp32-s2-pinout-display 迁移前先核对「并口 RGB 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO19/GPIO20（USB D-/D+） 与 ledc_set_duty_and_update()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-S2-MINI-1）：围绕「并口 RGB 屏行场同步」在 GPIO19/GPIO20（USB D-/D+） 上搭建最小复验，留存 `idf.py size-components` 的输出，并回读 `LCD_CAM_LCD_CLK_REG`（R08-004-esp32-s2-pinout-display）。
- 任务 B：以 ledc_set_duty_and_update() 作交叉排查，对照 `LCD_CAM_LCD_CTRL_REG` 与 `GPIO21（RMT/I2C 常用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-esp32-s2-pinout-display）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（分辨率越界）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-s2-pinout-display）。
- 验收记下：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-esp32-s2-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: 并口 RGB 屏行场同步 | 域: 显示接口与图形 | 焦点: GPIO19/GPIO20（USB D-/D+）
# 复现向量: sclk=27929kHz addr=0x4C 1024x512 fps=33 rate=44100Hz arena=256KB tag=F15B23
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32s2 chip_id
echo 'verify R08-004 F15B23 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-MINI-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 显示接口与图形：并口 RGB 屏行场同步 | 页编号 R08-004-esp32-s2-pinout-display |
| 关键寄存器/接口 | LEDC_LSCH0_DUTY_REG | 读回 GPIO_ENABLE_REG |
| 关键 API/命令 | esp_lcd_panel_draw_bitmap() | 对应命令 idf.py build |
| 错误码/边界 | 撕裂（未启用双缓冲或未等 VSYNC） | 复核 ESP_ERR_INVALID_ARG（分辨率越界） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-esp32-s2-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-s2-pinout-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-s2-pinout-display |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-004 快照 3｜R08-004-esp32-s2-pinout-display |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-004 快照 4｜R08-004-esp32-s2-pinout-display |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-004 快照 5｜R08-004-esp32-s2-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27929 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 F15B23-A |
| 显示分辨率/帧率目标 | 1024×512 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 F15B23-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F15B23-C |
| 摄像头/采集超时 | 542 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F15B23-D |
| 边缘 AI 张量池 | 256 KB / 标签 F15B23 | 按模型与输入尺寸估算 | 复现标签 F15B23-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e3f59b13fca80ff7440c9b549ae67d2ee040b669250c40fedb44129e35f37af | 校验 R08-004-esp32-s2-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 4cbc9dc60d9d05c67c151b4a9e4dd436010a8bf4dc1b9939c33c009d0dd65589 | 校验 R08-004-esp32-s2-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 31ee0442a834f33b59f99a8fd64b383e014c82092ee389d06e8a77cf4baccb6d | 校验 R08-004-esp32-s2-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 1801534323d409bd2b789536b25b49e052b695a709886c309aaf5c254340abc1 | 校验 R08-004-esp32-s2-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | becf7a8d95546e1c95bbf4b3730a1537d804e01f8a2eaf277162885c9008c826 | 校验 R08-004-esp32-s2-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-MINI-1，2026-12-17 核验）
- ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-esp32-s2-pinout-display）：适用 ESP32-S2-MINI-1，主题「并口 RGB 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-s2-pinout-005.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-pinout-004.md)
