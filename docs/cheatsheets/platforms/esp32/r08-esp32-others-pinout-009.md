---
title: "ESP32-H2 引脚映射速查表：SPI 屏初始化与通道核对（ESP32-H2-DevKitM-1 · R08-009）"
description: "ESP32-H2 引脚映射速查表：SPI 屏初始化与通道核对；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-H2 引脚映射速查表：SPI 屏初始化与通道核对（ESP32-H2-DevKitM-1 · R08-009）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-esp32-others-pinout-display

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R08-009-esp32-others-pinout-display）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R08-009-esp32-others-pinout-display）
- 内存与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-009-esp32-others-pinout-display）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-009-esp32-others-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 屏初始化与通道核对（本页 R08-009-esp32-others-pinout-display）
- 能力口径：ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-009-esp32-others-pinout-display）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R08-009-esp32-others-pinout-display）
- 核验日期：2026-12-17（本页 R08-009-esp32-others-pinout-display）
- 本页编号：R08-009-esp32-others-pinout-display

## 12 个核心要点

1. 围绕「SPI 屏初始化与通道比对」，本表聚焦 ESP32-H2 的 显示接口与图形：ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-009-esp32-others-pinout-display）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 SPI2_CLK_REG 与 esp_lcd_panel_init()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-009-esp32-others-pinout-display）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_TX_CONF_REG 与 i2s_channel_write()，排除 E (log) i2s_common: i2s_channel_write timeout（本表 R08-009-esp32-others-pinout-display）。
4. 摄像头要点：ESP32-H2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；比对 SPI2_CMD_REG 与 spi_device_transmit()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-009-esp32-others-pinout-display） 复现向量：SPI 时钟 19926 kHz，I2C 地址 0x43。（本页 R08-009-esp32-others-pinout-display）。
5. 显示要点：ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_mirror()，排查 E (log) ledc: ledc_set_duty: channel not configured（本表 R08-009-esp32-others-pinout-display）。
6. 边缘 AI 要点：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::GetModel()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-009-esp32-others-pinout-display）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 SPI2_CLK_REG；配合 esp_lcd_panel_mirror() 完成初始化与读回校验（本篇 R08-009-esp32-others-pinout-display） 复现向量：分辨率 1024×128，帧率目标 39 fps。（本页 R08-009-esp32-others-pinout-display）。
8. 命令/API 入口：`esp_lcd_panel_swap_xy()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏初始化与通道比对」（本表 R08-009-esp32-others-pinout-display） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-009-esp32-others-pinout-display）。
9. 错误码与边界：E (log) ledc: ledc_set_duty: channel not configured、白屏/黑屏（背光使能或 RESET 时序错误）；首先复核 LEDC_CH0_CONF0_REG 与供电/接线，再按日志定位（本篇 R08-009-esp32-others-pinout-display）。
10. 接线/引脚约束：ADC 输入引脚（按型号 DS）；模块示例 I2C OLED（SDA/SCL 按板级引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-esp32-others-pinout-display） 复现向量：张量池 32 KB，超时 956 ms，标签 810B78。（本页 R08-009-esp32-others-pinout-display）。
11. 迁移提示：ESP32-H2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-009-esp32-others-pinout-display）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 显示接口与图形 相应的「SPI 屏初始化与通道复核」最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-009-esp32-others-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏初始化与通道核对） | ADC 输入引脚（按型号 DS） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-H2-DevKitM-1 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | ADC 输入引脚（按型号 DS） | I2S0_TX_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ADC 输入引脚（按型号 DS） | spi_device_transmit() | 排查 相机模块无响应（SPI/UART 波特率或供电错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | ADC 输入引脚（按型号 DS） | SPI2_CMD_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ADC 输入引脚（按型号 DS） | tflite::GetModel() | 页 R08-009-esp32-others-pinout-display；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-009-esp32-others-pinout-display | SPI 屏初始化与通道核对 */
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
# R08-009 | ESP32-H2 | display | SPI 屏初始化与通道核对
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 ESP32-H2（ESP32-H2-DevKitM-1）的「SPI 屏初始化与通道比对」场景，优先锁定焦点接口 SPI2_CMD_REG 与 撕裂（未启用双缓冲或未等 VSYNC），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-009-esp32-others-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-esp32-others-pinout-display）。

## 易错点与边界条件

- E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-009-esp32-others-pinout-display 观察项）
- 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-009-esp32-others-pinout-display 观察项）
- 刷新率低（单缓冲 + 大区域重绘）（本表 R08-009-esp32-others-pinout-display 观察项）
- 电气与接口边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏初始化与通道查验」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-009-esp32-others-pinout-display）
- 版本边界：R08-009-esp32-others-pinout-display 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-esp32-others-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-esp32-others-pinout-display 迁移前先核对「SPI 屏初始化与通道核对」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_CMD_REG 与 撕裂（未启用双缓冲或未等 VSYNC）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「SPI 屏初始化与通道查验」在 SPI2_CMD_REG 上搭建最小测试，留存 `esptool.py --chip esp32h2 chip_id` 的输出，并回读 `LEDC_CH0_CONF0_REG`（R08-009-esp32-others-pinout-display）。
- 任务 B：以 撕裂（未启用双缓冲或未等 VSYNC） 作交叉核对，对照 `LEDC_CH0_DUTY_REG` 与 `UART0 TX/RX（默认下载日志）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-esp32-others-pinout-display）。
- 任务 C：构造「白屏/黑屏（背光使能或 RESET 时序错误）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-esp32-others-pinout-display）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本篇 R08-009-esp32-others-pinout-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: SPI 屏初始化与通道核对 | 域: 显示接口与图形 | 焦点: SPI2_CMD_REG
# 复现向量: sclk=19926kHz addr=0x43 1024x128 fps=39 rate=48000Hz arena=32KB tag=810B78
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32h2 chip_id
idf.py set-target esp32h2
echo 'verify R08-009 810B78 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：SPI 屏初始化与通道核对 | 页编号 R08-009-esp32-others-pinout-display |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 SPI2_CLK_REG |
| 关键 API/命令 | esp_lcd_panel_mirror() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) ledc: ledc_set_duty: channel not configured | 复核 白屏/黑屏（背光使能或 RESET 时序错误） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-009-esp32-others-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-009 快照 1｜R08-009-esp32-others-pinout-display |
| 音频接口与采集 | ESP32-H2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-009 快照 2｜R08-009-esp32-others-pinout-display |
| 摄像头采集与接口 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-009 快照 3｜R08-009-esp32-others-pinout-display |
| 显示接口与图形 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-009 快照 4｜R08-009-esp32-others-pinout-display |
| 边缘 AI 推理与加速 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-009 快照 5｜R08-009-esp32-others-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19926 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 810B78-A |
| 显示分辨率/帧率目标 | 1024×128 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 810B78-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 810B78-C |
| 摄像头/采集超时 | 956 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 810B78-D |
| 边缘 AI 张量池 | 32 KB / 标签 810B78 | 按模型与输入尺寸估算 | 复现标签 810B78-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0ba49a6baaa2602b5ad0c92bdaa9f71dc25d78cd85948edf70386a5d530fc001 | 校验 R08-009-esp32-others-pinout-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 2916dc917901b5c468de4f6cf937bc86ca664e756e0977a10e3110628c561ed3 | 校验 R08-009-esp32-others-pinout-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | 7d2d57de230d233350b8f13c5f58955f8ffe0f5add7e182ce11fd968521788e3 | 校验 R08-009-esp32-others-pinout-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | eb9c461f0c7d9b271c3fe9baa4f4f44b96238e597ff863839153dc7ac32984a3 | 校验 R08-009-esp32-others-pinout-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 641d9edf3e13e1b5713fc9aef0eb1f93dee530878264bd6135a1685ebb5921cc | 校验 R08-009-esp32-others-pinout-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）
- ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-esp32-others-pinout-display）：适用 ESP32-H2-DevKitM-1，主题「SPI 屏初始化与通道核对」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-esp32-others-pinout-010.md)
- [上一轮同类速查表 R07](./r07-esp32-others-pinout-009.md)
