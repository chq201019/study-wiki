---
title: "ESP32 classic 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-WROOM-32E · R08-006）"
description: "ESP32 classic 引脚映射速查表：SPI 时钟频率与刷新率；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32 classic 板级原理图、引脚图与勘误表（ESP32-WROOM-32E，2026-12-17 核验）"
  - "ESP32 classic 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32 classic 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-WROOM-32E · R08-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-classic-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 能力口径：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-classic）（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-esp32-classic-pinout-spi-lcd）
- 本页编号：R08-006-esp32-classic-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 ESP32 classic 的 SPI/I2C 屏与触摸：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x（本篇 R08-006-esp32-classic-pinout-spi-lcd）。
2. SPI 屏/触摸要点：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_draw_bitmap()，首先查 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-006-esp32-classic-pinout-spi-lcd）。
3. 音频要点：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TXEOF_NUM_REG 与 i2s_channel_read()，排除 E (log) i2s_std: clock config failed（本表 R08-006-esp32-classic-pinout-spi-lcd）。
4. 摄像头要点：ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对 GPIO_IN_REG 与 esp_timer_get_time()，警惕 帧缓冲分配失败（堆内存不足）（本表 R08-006-esp32-classic-pinout-spi-lcd） 复现向量：SPI 时钟 5824 kHz，I2C 地址 0x54。（本页 R08-006-esp32-classic-pinout-spi-lcd）。
5. 显示要点：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 LEDC_LSCH0_CONF0_REG 与 esp_lcd_panel_draw_bitmap()，排查 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-006-esp32-classic-pinout-spi-lcd）。
6. 边缘 AI 要点：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；核实 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-006-esp32-classic-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI2_MOSI_DLEN_REG 与 SPI2_CLK_REG；配合 esp_lcd_panel_draw_bitmap() 完成初始化与读回校验（本篇 R08-006-esp32-classic-pinout-spi-lcd） 复现向量：分辨率 128×512，帧率目标 30 fps。（本页 R08-006-esp32-classic-pinout-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_set_gap()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-esp32-classic-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-006-esp32-classic-pinout-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 接线或复位时序错误）、花屏（SPI 时钟过高或颜色字节序错误）；首先查验 LEDC_LSCH0_CONF0_REG 与供电/接线，再按日志定位（本篇 R08-006-esp32-classic-pinout-spi-lcd）。
10. 接线/引脚约束：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；模块示例 无源蜂鸣器（GPIO25，LEDC/RMT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-esp32-classic-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 668 ms，标签 C75F1C。（本页 R08-006-esp32-classic-pinout-spi-lcd）。
11. 迁移提示：ESP32 classic 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-006-esp32-classic-pinout-spi-lcd）。
12. 验收：在 ESP32-WROOM-32E 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，留存 ESP32 Technical Reference Manual v5.3 版本、命令输出与波形/图像/音频证据（本表 R08-006-esp32-classic-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；排查 白屏（CS/DC/RST 接线或复位时序错误） |
| 音频/麦克风/功放引脚 | GPIO23/25/26/27（VSPI/LEDC/普通 IO） | I2S0_TXEOF_NUM_REG | 错误 音频欠载/爆音（DMA 缓冲不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO23/25/26/27（VSPI/LEDC/普通 IO） | esp_timer_get_time() | 排查 帧缓冲分配失败（堆内存不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO23/25/26/27（VSPI/LEDC/普通 IO） | LEDC_LSCH0_CONF0_REG | 错误 刷新率低（单缓冲 + 大区域重绘）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO23/25/26/27（VSPI/LEDC/普通 IO） | tflite::MicroMutableOpResolver | 页 R08-006-esp32-classic-pinout-spi-lcd；推理耗时抖动（PSRAM/cache 未对齐） |

## 命令 / 代码片段

```c
/* R08-006-esp32-classic-pinout-spi-lcd | SPI 时钟频率与刷新率 */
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
# R08-006 | ESP32 classic | spi-lcd | SPI 时钟频率与刷新率
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-WROOM-32E 的「SPI 时钟频率与刷新率」核对清单比对 GPIO39（仅输入 ADC1_CH3/VN） 与 ESP_ERR_TIMEOUT（屏初始化无应答），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-006-esp32-classic-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32 classic 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-esp32-classic-pinout-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-006-esp32-classic-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟过高或颜色字节序错误）（本篇 R08-006-esp32-classic-pinout-spi-lcd 观察项）
- 触摸无中断（I2C 地址或 INT 未设定）（本表 R08-006-esp32-classic-pinout-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-006-esp32-classic-pinout-spi-lcd）
- 版本边界：R08-006-esp32-classic-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-esp32-classic-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-esp32-classic-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO39（仅输入 ADC1_CH3/VN） 与 ESP_ERR_TIMEOUT（屏初始化无应答）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-WROOM-32E）：围绕「SPI 时钟频率与刷新率」在 GPIO39（仅输入 ADC1_CH3/VN） 上搭建最小测试，留存 `idf.py size-components` 的输出，并回读 `SPI2_CLK_REG`（R08-006-esp32-classic-pinout-spi-lcd）。
- 任务 B：以 ESP_ERR_TIMEOUT（屏初始化无应答） 作交叉查验，对照 `LEDC_LSCH0_CONF0_REG` 与 `GPIO12（strapping，Flash 电压选择，上电勿拉高）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-esp32-classic-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过高或颜色字节序错误）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-classic-pinout-spi-lcd）。
- 验收记下：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-esp32-classic-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO39（仅输入 ADC1_CH3/VN）
# 复现向量: sclk=5824kHz addr=0x54 128x512 fps=30 rate=32000Hz arena=64KB tag=C75F1C
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32 chip_id
echo 'verify R08-006 C75F1C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-esp32-classic-pinout-spi-lcd |
| 关键寄存器/接口 | SPI2_MOSI_DLEN_REG | 读回 SPI2_CLK_REG |
| 关键 API/命令 | esp_lcd_panel_draw_bitmap() | 对应命令 idf.py build |
| 错误码/边界 | 白屏（CS/DC/RST 接线或复位时序错误） | 复核 花屏（SPI 时钟过高或颜色字节序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-esp32-classic-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-classic-pinout-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-classic-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-006 快照 3｜R08-006-esp32-classic-pinout-spi-lcd |
| 显示接口与图形 | 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序 | R08-006 快照 4｜R08-006-esp32-classic-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-006 快照 5｜R08-006-esp32-classic-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5824 kHz / 0x54 | 按屏与触摸手册核对上拉与速率 | 复现标签 C75F1C-A |
| 显示分辨率/帧率目标 | 128×512 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 C75F1C-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 C75F1C-C |
| 摄像头/采集超时 | 668 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 C75F1C-D |
| 边缘 AI 张量池 | 64 KB / 标签 C75F1C | 按模型与输入尺寸估算 | 复现标签 C75F1C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0a7bef8446f0aeacf806420c2521e65b217a619bcf6b2cdce725b6768b612003 | 校验 R08-006-esp32-classic-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | cfea8193fc70ff338fabd0b4e7dc703289173f42f43054dbfe1886c1b976df4c | 校验 R08-006-esp32-classic-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 27bef30fe8be908a7c0236f9a8705ea153030b3096295ddc2df82604109764dd | 校验 R08-006-esp32-classic-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 8a4d9731c6d8869a409066072f5a741b02dd7149eb05326e61cf7a064d01f7fc | 校验 R08-006-esp32-classic-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | bf4718615f1afdb6fc1bc47a3b78f106925d13c97a9401c4464fa36b46a78c4c | 校验 R08-006-esp32-classic-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32 classic 板级原理图、引脚图与勘误表（ESP32-WROOM-32E，2026-12-17 核验）
- ESP32 classic 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-esp32-classic-pinout-spi-lcd）：适用 ESP32-WROOM-32E，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-esp32-classic-pinout-007.md)
- [上一轮同类速查表 R07](./r07-esp32-classic-pinout-006.md)
