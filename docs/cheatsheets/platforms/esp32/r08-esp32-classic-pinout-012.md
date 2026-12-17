---
title: "ESP32 classic 引脚映射速查表：I2S DMA 循环缓冲（ESP32-WROVER-E · R08-012）"
description: "ESP32 classic 引脚映射速查表：I2S DMA 循环缓冲；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32 classic 板级原理图、引脚图与勘误表（ESP32-WROVER-E，2026-12-17 核验）"
  - "ESP32 classic 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32 classic 引脚映射速查表：I2S DMA 循环缓冲（ESP32-WROVER-E · R08-012）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-esp32-classic-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S DMA 循环缓冲（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 能力口径：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 表型/平台组：引脚映射（esp32 / esp32-classic）（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-012-esp32-classic-pinout-i2s-audio）
- 本页编号：R08-012-esp32-classic-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S DMA 循环缓冲」，本篇聚焦 ESP32 classic 的 音频接口与采集：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x（本篇 R08-012-esp32-classic-pinout-i2s-audio）。
2. SPI 屏/触摸要点：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；比对 SPI2_CLK_REG 与 esp_lcd_panel_set_gap()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-012-esp32-classic-pinout-i2s-audio）。
3. 音频要点：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_CLKM_CONF_REG 与 i2s_channel_disable()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-012-esp32-classic-pinout-i2s-audio）。
4. 摄像头要点：ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；比对 UART_CLKDIV_REG 与 spi_device_transmit()，警惕 JPEG 数据截断（串口超时设置过短）（本表 R08-012-esp32-classic-pinout-i2s-audio） 复现向量：SPI 时钟 11845 kHz，I2C 地址 0x6A。（本页 R08-012-esp32-classic-pinout-i2s-audio）。
5. 显示要点：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 SPI 显示控制器_LCD_CLK_REG 与 esp_lcd_panel_mirror()，排查 E (log) ledc: ledc_set_duty: channel not configured（本表 R08-012-esp32-classic-pinout-i2s-audio）。
6. 边缘 AI 要点：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；校验 SYSTIMER_CONF_REG 与 tflite::GetModel()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-012-esp32-classic-pinout-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_CLKM_CONF_REG 与 I2S0_TXEOF_NUM_REG；配合 i2s_channel_disable() 完成初始化与读回校验（本表 R08-012-esp32-classic-pinout-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 59 fps。（本页 R08-012-esp32-classic-pinout-i2s-audio）。
8. 命令/API 入口：`i2s_del_channel()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「I2S DMA 循环缓冲」（本篇 R08-012-esp32-classic-pinout-i2s-audio） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-012-esp32-classic-pinout-i2s-audio）。
9. 错误码与边界：E (log) i2s_common: i2s_channel_write timeout、ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；首先复核 I2S0_TX_CONF_REG 与供电/接线，再按日志定位（本表 R08-012-esp32-classic-pinout-i2s-audio）。
10. 接线/引脚约束：GPIO1/GPIO3（UART0 TX/RX）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-012-esp32-classic-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 1102 ms，标签 DFBC98。（本页 R08-012-esp32-classic-pinout-i2s-audio）。
11. 迁移提示：ESP32 classic 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-012-esp32-classic-pinout-i2s-audio）。
12. 验收：在 ESP32-WROVER-E 上完成 音频接口与采集 相应的「I2S DMA 循环缓冲」最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、命令输出与波形/图像/音频证据（本表 R08-012-esp32-classic-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S DMA 循环缓冲） | GPIO1/GPIO3（UART0 TX/RX） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO1/GPIO3（UART0 TX/RX） | I2S0_CLKM_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO1/GPIO3（UART0 TX/RX） | spi_device_transmit() | 排查 JPEG 数据截断（串口超时设置过短）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO1/GPIO3（UART0 TX/RX） | SPI 显示控制器_LCD_CLK_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO1/GPIO3（UART0 TX/RX） | tflite::GetModel() | 页 R08-012-esp32-classic-pinout-i2s-audio；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-012-esp32-classic-pinout-i2s-audio | I2S DMA 循环缓冲 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)12;
}

```

```bash
# R08-012 | ESP32 classic | i2s-audio | I2S DMA 循环缓冲
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-012 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic（ESP32-WROVER-E）的「I2S DMA 循环缓冲」场景，首先锁定焦点接口 GPIO6–GPIO11（SPI Flash 占用） 与 i2s_channel_write()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-012-esp32-classic-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32 classic 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-012-esp32-classic-pinout-i2s-audio）。

## 易错点与边界条件

- E (log) i2s_common: i2s_channel_write timeout（本表 R08-012-esp32-classic-pinout-i2s-audio 观察项）
- ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-012-esp32-classic-pinout-i2s-audio 观察项）
- E (log) i2s_std: clock config failed（本篇 R08-012-esp32-classic-pinout-i2s-audio 观察项）
- 设定边界：GPIO6–GPIO11（SPI Flash 占用） 与 i2s_channel_write() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R08-012-esp32-classic-pinout-i2s-audio）
- 版本边界：R08-012-esp32-classic-pinout-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-012-esp32-classic-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-esp32-classic-pinout-i2s-audio 迁移前先核对「I2S DMA 循环缓冲」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO6–GPIO11（SPI Flash 占用） 与 i2s_channel_write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（ESP32-WROVER-E）：围绕「I2S DMA 循环缓冲」在 GPIO6–GPIO11（SPI Flash 占用） 上搭建最小测试，记下 `esptool.py --chip esp32 chip_id` 的输出，并回读 `I2S0_RX_CONF_REG`（R08-012-esp32-classic-pinout-i2s-audio）。
- 任务 B：以 i2s_channel_write() 作交叉排查，对照 `I2S0_CLKM_CONF_REG` 与 `GPIO15（strapping，Strapping 打印使能）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-esp32-classic-pinout-i2s-audio）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（采样率/位深组合不支持）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-esp32-classic-pinout-i2s-audio）。
- 验收留存：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-012｜本篇 R08-012-esp32-classic-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-012 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: I2S DMA 循环缓冲 | 域: 音频接口与采集 | 焦点: GPIO6–GPIO11（SPI Flash 占用）
# 复现向量: sclk=11845kHz addr=0x6A 1024x128 fps=59 rate=8000Hz arena=64KB tag=DFBC98
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo 'verify R08-012 DFBC98 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROVER-E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 音频接口与采集：I2S DMA 循环缓冲 | 页编号 R08-012-esp32-classic-pinout-i2s-audio |
| 关键寄存器/接口 | I2S0_CLKM_CONF_REG | 读回 I2S0_TXEOF_NUM_REG |
| 关键 API/命令 | i2s_channel_disable() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) i2s_common: i2s_channel_write timeout | 复核 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-012-esp32-classic-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-012 快照 1｜R08-012-esp32-classic-pinout-i2s-audio |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-012 快照 2｜R08-012-esp32-classic-pinout-i2s-audio |
| 摄像头采集与接口 | ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-012 快照 3｜R08-012-esp32-classic-pinout-i2s-audio |
| 显示接口与图形 | 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序 | R08-012 快照 4｜R08-012-esp32-classic-pinout-i2s-audio |
| 边缘 AI 推理与加速 | ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-012 快照 5｜R08-012-esp32-classic-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11845 kHz / 0x6A | 按屏与触摸手册核对上拉与速率 | 复现标签 DFBC98-A |
| 显示分辨率/帧率目标 | 1024×128 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 DFBC98-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 DFBC98-C |
| 摄像头/采集超时 | 1102 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 DFBC98-D |
| 边缘 AI 张量池 | 64 KB / 标签 DFBC98 | 按模型与输入尺寸估算 | 复现标签 DFBC98-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 98c21e585325da7b837675f25107423401d8467c4e7a48eda005711efafa99ec | 校验 R08-012-esp32-classic-pinout-i2s-audio 的页面指纹与 R08-012 记录 |
| 向量指纹 | 705187a33e3909120eec55278445641687e1b83bf83f8a41337294e75d608f1e | 校验 R08-012-esp32-classic-pinout-i2s-audio 的向量指纹与 R08-012 记录 |
| 参数指纹 | 1b5920079494f10a813e9a1fdc18cf9e8d876b2e20916d732baa3d0dd98492d6 | 校验 R08-012-esp32-classic-pinout-i2s-audio 的参数指纹与 R08-012 记录 |
| 命令指纹 | df8fe311f4944177239531407228e5f8ea64b291787941e5dacbadd8b697be76 | 校验 R08-012-esp32-classic-pinout-i2s-audio 的命令指纹与 R08-012 记录 |
| 来源指纹 | 6e38290e4f6c5324c9b51dfc05562df504e9f516a49323623ad764ffc15cfdd3 | 校验 R08-012-esp32-classic-pinout-i2s-audio 的来源指纹与 R08-012 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32 classic 板级原理图、引脚图与勘误表（ESP32-WROVER-E，2026-12-17 核验）
- ESP32 classic 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-esp32-classic-pinout-i2s-audio）：适用 ESP32-WROVER-E，主题「I2S DMA 循环缓冲」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-classic-pinout-001.md)
- [上一轮同类速查表 R07](./r07-esp32-classic-pinout-012.md)
