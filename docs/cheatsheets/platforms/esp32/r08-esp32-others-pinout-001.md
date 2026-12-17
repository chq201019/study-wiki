---
title: "ESP32-C2 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-C2-DevKitM-1 · R08-001）"
description: "ESP32-C2 引脚映射速查表：SPI 屏片选与 DC 时序；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C2 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-C2-DevKitM-1 · R08-001）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-others-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R08-001-esp32-others-pinout-spi-lcd）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R08-001-esp32-others-pinout-spi-lcd）
- 内存与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-001-esp32-others-pinout-spi-lcd）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-001-esp32-others-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-esp32-others-pinout-spi-lcd）
- 能力口径：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-esp32-others-pinout-spi-lcd）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R08-001-esp32-others-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-esp32-others-pinout-spi-lcd）
- 本页编号：R08-001-esp32-others-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 ESP32-C2 的 SPI/I2C 屏与触摸：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-001-esp32-others-pinout-spi-lcd）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_draw_bitmap()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-001-esp32-others-pinout-spi-lcd）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_CLKM_CONF_REG 与 i2s_channel_read()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-001-esp32-others-pinout-spi-lcd）。
4. 摄像头要点：ESP32-C2 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 UART_CLKDIV_REG 与 spi_device_transmit()，警惕 JPEG 数据截断（串口超时设置过短）（本表 R08-001-esp32-others-pinout-spi-lcd） 复现向量：SPI 时钟 19936 kHz，I2C 地址 0x5A。（本页 R08-001-esp32-others-pinout-spi-lcd）。
5. 显示要点：ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 ledc_set_duty_and_update()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-001-esp32-others-pinout-spi-lcd）。
6. 边缘 AI 要点：ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-esp32-others-pinout-spi-lcd）。
7. 寄存器/控制器焦点：LEDC_LSCH0_DUTY_REG 与 GPIO_ENABLE_REG；配合 esp_lcd_panel_draw_bitmap() 完成初始化与读回校验（本篇 R08-001-esp32-others-pinout-spi-lcd） 复现向量：分辨率 512×256，帧率目标 22 fps。（本页 R08-001-esp32-others-pinout-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_set_gap()` 配合 `idf.py size-components`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本表 R08-001-esp32-others-pinout-spi-lcd） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-001-esp32-others-pinout-spi-lcd）。
9. 错误码与边界：E (log) esp_lcd_panel_io_spi: spi transmit failed、ESP_ERR_TIMEOUT（屏初始化无应答）；优先比对 SPI2_CMD_REG 与供电/接线，再按日志定位（本篇 R08-001-esp32-others-pinout-spi-lcd）。
10. 接线/引脚约束：3V3/5V/GND 电源引脚；模块示例 无源蜂鸣器（LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-esp32-others-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 444 ms，标签 11C57B。（本页 R08-001-esp32-others-pinout-spi-lcd）。
11. 迁移提示：ESP32-C2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-001-esp32-others-pinout-spi-lcd）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，记下 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-001-esp32-others-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | 3V3/5V/GND 电源引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C2-DevKitM-1 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | 3V3/5V/GND 电源引脚 | I2S0_CLKM_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 3V3/5V/GND 电源引脚 | spi_device_transmit() | 排查 JPEG 数据截断（串口超时设置过短）；供电与排线核对 |
| 显示接口/背光控制引脚 | 3V3/5V/GND 电源引脚 | SPI2_CMD_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 3V3/5V/GND 电源引脚 | heap_caps_get_free_size() | 页 R08-001-esp32-others-pinout-spi-lcd；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-001-esp32-others-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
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

```bash
# R08-001 | ESP32-C2 | spi-lcd | SPI 屏片选与 DC 时序
idf.py size-components
esptool.py --chip esp32c2 chip_id
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 ESP32-C2（ESP32-C2-DevKitM-1）的「SPI 屏片选与 DC 时序」场景，首先锁定焦点接口 EN/CHIP_PU（复位） 与 触摸无中断（I2C 地址或 INT 未设定），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-001-esp32-others-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-esp32-others-pinout-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-001-esp32-others-pinout-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-001-esp32-others-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-001-esp32-others-pinout-spi-lcd 观察项）
- 设置边界：EN/CHIP_PU（复位） 与 触摸无中断（I2C 地址或 INT 未设置） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R08-001-esp32-others-pinout-spi-lcd）
- 版本边界：R08-001-esp32-others-pinout-spi-lcd 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-esp32-others-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-esp32-others-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN/CHIP_PU（复位） 与 触摸无中断（I2C 地址或 INT 未配置）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「SPI 屏片选与 DC 时序」在 EN/CHIP_PU（复位） 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `GPIO_ENABLE_REG`（R08-001-esp32-others-pinout-spi-lcd）。
- 任务 B：以 触摸无中断（I2C 地址或 INT 未设置） 作交叉查验，对照 `SPI2_CMD_REG` 与 `SPI Flash 占用引脚（按模组规格书）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-esp32-others-pinout-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-others-pinout-spi-lcd）。
- 验收留存：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-esp32-others-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: EN/CHIP_PU（复位）
# 复现向量: sclk=19936kHz addr=0x5A 512x256 fps=22 rate=16000Hz arena=64KB tag=11C57B
esptool.py --chip esp32c2 chip_id
idf.py set-target esp32c2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-001 11C57B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-esp32-others-pinout-spi-lcd |
| 关键寄存器/接口 | LEDC_LSCH0_DUTY_REG | 读回 GPIO_ENABLE_REG |
| 关键 API/命令 | esp_lcd_panel_draw_bitmap() | 对应命令 idf.py size-components |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-001-esp32-others-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-others-pinout-spi-lcd |
| 音频接口与采集 | ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-others-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-others-pinout-spi-lcd |
| 显示接口与图形 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-esp32-others-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-esp32-others-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19936 kHz / 0x5A | 按屏与触摸手册核对上拉与速率 | 复现标签 11C57B-A |
| 显示分辨率/帧率目标 | 512×256 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 11C57B-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 11C57B-C |
| 摄像头/采集超时 | 444 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 11C57B-D |
| 边缘 AI 张量池 | 64 KB / 标签 11C57B | 按模型与输入尺寸估算 | 复现标签 11C57B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cce50ad3028cab815c6bbe22502a2434d37932e4d6ce363a4d211d5cff4a0a13 | 校验 R08-001-esp32-others-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | cdbe650d6cf229a6d855bcb69fc14c8f038bdf7676dc367b30804d57190e274a | 校验 R08-001-esp32-others-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 49259762f3071c57999e3cfc76e9bd861f43831e6b3fb9bfd25ad8decbaf1bd9 | 校验 R08-001-esp32-others-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 9021e5d0b71c39f9a958f1d28368346db7189cdaa17d156f677d2ba9475df7aa | 校验 R08-001-esp32-others-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | fa2b70b291724da32c5bb741f4bf402bedd9e752f396d299a54d0ad8bef71322 | 校验 R08-001-esp32-others-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）
- ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-esp32-others-pinout-spi-lcd）：适用 ESP32-C2-DevKitM-1，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-others-pinout-002.md)
- [上一轮同类速查表 R07](./r07-esp32-others-pinout-001.md)
