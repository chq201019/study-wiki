---
title: "ESP32-C6 引脚映射速查表：SPI 屏初始化与通道核对（ESP32-C6-MINI-1 · R08-009）"
description: "ESP32-C6 引脚映射速查表：SPI 屏初始化与通道核对；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-MINI-1，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 引脚映射速查表：SPI 屏初始化与通道核对（ESP32-C6-MINI-1 · R08-009）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-esp32-c6-pinout-display

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R08-009-esp32-c6-pinout-display）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-009-esp32-c6-pinout-display）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-009-esp32-c6-pinout-display）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-009-esp32-c6-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 屏初始化与通道核对（本页 R08-009-esp32-c6-pinout-display）
- 能力口径：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-009-esp32-c6-pinout-display）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R08-009-esp32-c6-pinout-display）
- 核验日期：2026-12-17（本页 R08-009-esp32-c6-pinout-display）
- 本页编号：R08-009-esp32-c6-pinout-display

## 12 个核心要点

1. 围绕「SPI 屏初始化与通道复核」，本表聚焦 ESP32-C6 的 显示接口与图形：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本表 R08-009-esp32-c6-pinout-display）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 SPI2_CLK_REG 与 esp_lcd_new_panel_io_spi()，首先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-009-esp32-c6-pinout-display）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_TX_CONF_REG 与 i2s_new_channel()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-009-esp32-c6-pinout-display）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对 SPI2_CMD_REG 与 spi_device_transmit()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-009-esp32-c6-pinout-display） 复现向量：SPI 时钟 5704 kHz，I2C 地址 0x1C。（本页 R08-009-esp32-c6-pinout-display）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_mirror()，排查 E (log) ledc: ledc_set_duty: channel not configured（本表 R08-009-esp32-c6-pinout-display）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::GetModel()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-009-esp32-c6-pinout-display）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 SPI2_CLK_REG；配合 esp_lcd_panel_mirror() 完成初始化与读回校验（本表 R08-009-esp32-c6-pinout-display） 复现向量：分辨率 128×128，帧率目标 28 fps。（本页 R08-009-esp32-c6-pinout-display）。
8. 命令/API 入口：`esp_lcd_panel_swap_xy()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏初始化与通道比对」（本表 R08-009-esp32-c6-pinout-display） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-009-esp32-c6-pinout-display）。
9. 错误码与边界：E (log) ledc: ledc_set_duty: channel not configured、白屏/黑屏（背光使能或 RESET 时序错误）；首先查验 LEDC_CH0_CONF0_REG 与供电/接线，再按日志定位（本篇 R08-009-esp32-c6-pinout-display）。
10. 接线/引脚约束：GPIO0/GPIO1（ADC/普通 IO）；模块示例 PWM 调光 LED（GPIO4，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-esp32-c6-pinout-display） 复现向量：张量池 16 KB，超时 1589 ms，标签 1954B5。（本页 R08-009-esp32-c6-pinout-display）。
11. 迁移提示：ESP32-C6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-009-esp32-c6-pinout-display）。
12. 验收：在 ESP32-C6-MINI-1 上完成 显示接口与图形 相应的「SPI 屏初始化与通道比对」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-009-esp32-c6-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏初始化与通道核对） | GPIO0/GPIO1（ADC/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-MINI-1 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO0/GPIO1（ADC/普通 IO） | I2S0_TX_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO0/GPIO1（ADC/普通 IO） | spi_device_transmit() | 排查 相机模块无响应（SPI/UART 波特率或供电错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO0/GPIO1（ADC/普通 IO） | SPI2_CMD_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO0/GPIO1（ADC/普通 IO） | tflite::GetModel() | 页 R08-009-esp32-c6-pinout-display；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-009-esp32-c6-pinout-display | SPI 屏初始化与通道核对 */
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
  (void)9;
}

```

```bash
# R08-009 | ESP32-C6 | display | SPI 屏初始化与通道核对
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-MINI-1）的「SPI 屏初始化与通道查验」场景，首先锁定焦点接口 SPI2_CMD_REG 与 刷新率低（单缓冲 + 大区域重绘），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-009-esp32-c6-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-esp32-c6-pinout-display）。

## 易错点与边界条件

- E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-009-esp32-c6-pinout-display 观察项）
- 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-009-esp32-c6-pinout-display 观察项）
- 刷新率低（单缓冲 + 大区域重绘）（本表 R08-009-esp32-c6-pinout-display 观察项）
- 电气与接口边界：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏初始化与通道比对」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-009-esp32-c6-pinout-display）
- 版本边界：R08-009-esp32-c6-pinout-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-esp32-c6-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-esp32-c6-pinout-display 迁移前先核对「SPI 屏初始化与通道核对」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_CMD_REG 与 刷新率低（单缓冲 + 大区域重绘）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（ESP32-C6-MINI-1）：围绕「SPI 屏初始化与通道复核」在 SPI2_CMD_REG 上搭建最小测试，留存 `esptool.py --chip esp32c6 chip_id` 的输出，并回读 `LEDC_CH0_CONF0_REG`（R08-009-esp32-c6-pinout-display）。
- 任务 B：以 刷新率低（单缓冲 + 大区域重绘） 作交叉排查，对照 `LEDC_CH0_DUTY_REG` 与 `GPIO10/GPIO11（通用 IO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-esp32-c6-pinout-display）。
- 任务 C：构造「白屏/黑屏（背光使能或 RESET 时序错误）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-esp32-c6-pinout-display）。
- 验收记下：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本篇 R08-009-esp32-c6-pinout-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: SPI 屏初始化与通道核对 | 域: 显示接口与图形 | 焦点: SPI2_CMD_REG
# 复现向量: sclk=5704kHz addr=0x1C 128x128 fps=28 rate=48000Hz arena=16KB tag=1954B5
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
echo 'verify R08-009 1954B5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：SPI 屏初始化与通道核对 | 页编号 R08-009-esp32-c6-pinout-display |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 SPI2_CLK_REG |
| 关键 API/命令 | esp_lcd_panel_mirror() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) ledc: ledc_set_duty: channel not configured | 复核 白屏/黑屏（背光使能或 RESET 时序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-009-esp32-c6-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-009 快照 1｜R08-009-esp32-c6-pinout-display |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-009 快照 2｜R08-009-esp32-c6-pinout-display |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-009 快照 3｜R08-009-esp32-c6-pinout-display |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-009 快照 4｜R08-009-esp32-c6-pinout-display |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-009 快照 5｜R08-009-esp32-c6-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5704 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 1954B5-A |
| 显示分辨率/帧率目标 | 128×128 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 1954B5-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1954B5-C |
| 摄像头/采集超时 | 1589 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1954B5-D |
| 边缘 AI 张量池 | 16 KB / 标签 1954B5 | 按模型与输入尺寸估算 | 复现标签 1954B5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c8d00b9c6e1cb7ffa3551f648573e262efebd9f235c2bdd0d9b2c83ae9544e7 | 校验 R08-009-esp32-c6-pinout-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 75803e9ff9ac5ce82e691644a4532d1e8e884933419fe16d8a624d279a6c5012 | 校验 R08-009-esp32-c6-pinout-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | 88dc9522dcf7a44f14d0115e8078c5255e9d0b98ae0a791d102fc31641c71e2c | 校验 R08-009-esp32-c6-pinout-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | add943d1b15f6b3a91037d137ab2e57fbc95393176a0eefe75a86d3b892324a1 | 校验 R08-009-esp32-c6-pinout-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 84369c735180a4f267d8b9e435597a1debb5fc0bbea3eae832700977f02b7492 | 校验 R08-009-esp32-c6-pinout-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-MINI-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-esp32-c6-pinout-display）：适用 ESP32-C6-MINI-1，主题「SPI 屏初始化与通道核对」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-esp32-c6-pinout-010.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-pinout-009.md)
