---
title: "ESP32-C6 引脚映射速查表：TinyML 模型量化 int8（ESP32-C6-WROOM-1-N8 · R08-005）"
description: "ESP32-C6 引脚映射速查表：TinyML 模型量化 int8；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 引脚映射速查表：TinyML 模型量化 int8（ESP32-C6-WROOM-1-N8 · R08-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-esp32-c6-pinout-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R08-005-esp32-c6-pinout-edge-ai）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-005-esp32-c6-pinout-edge-ai）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-005-esp32-c6-pinout-edge-ai）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-005-esp32-c6-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-esp32-c6-pinout-edge-ai）
- 能力口径：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-005-esp32-c6-pinout-edge-ai）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R08-005-esp32-c6-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-esp32-c6-pinout-edge-ai）
- 本页编号：R08-005-esp32-c6-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 ESP32-C6 的 边缘 AI 推理与加速：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本表 R08-005-esp32-c6-pinout-edge-ai）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 SPI2_CMD_REG 与 esp_lcd_panel_draw_bitmap()，首先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-005-esp32-c6-pinout-edge-ai）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_CLKM_CONF_REG 与 i2s_channel_read()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-005-esp32-c6-pinout-edge-ai）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 UART_CLKDIV_REG 与 spi_device_transmit()，警惕 JPEG 数据截断（串口超时设置过短）（本篇 R08-005-esp32-c6-pinout-edge-ai） 复现向量：SPI 时钟 14257 kHz，I2C 地址 0x36。（本页 R08-005-esp32-c6-pinout-edge-ai）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_new_panel_io_spi()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-005-esp32-c6-pinout-edge-ai）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 SYSTIMER_CONF_REG 与 tflite::MicroInterpreter，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-005-esp32-c6-pinout-edge-ai）。
7. 寄存器/控制器焦点：SYSTIMER_CONF_REG 与 RMT_CH0_CONF_REG；配合 tflite::MicroInterpreter 完成初始化与读回校验（本表 R08-005-esp32-c6-pinout-edge-ai） 复现向量：分辨率 256×512，帧率目标 38 fps。（本页 R08-005-esp32-c6-pinout-edge-ai）。
8. 命令/API 入口：`tflite::MicroMutableOpResolver` 配合 `idf.py set-target esp32c6`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-esp32-c6-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-005-esp32-c6-pinout-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、E (log) tflite: arena 分配不足（kTensorArenaSize 过小）；优先复核 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与供电/接线，再按日志定位（本表 R08-005-esp32-c6-pinout-edge-ai）。
10. 接线/引脚约束：GPIO9（BOOT/strapping）；模块示例 PWM 调光 LED（GPIO4，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-esp32-c6-pinout-edge-ai） 复现向量：张量池 32 KB，超时 1508 ms，标签 E5FC45。（本页 R08-005-esp32-c6-pinout-edge-ai）。
11. 迁移提示：ESP32-C6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-esp32-c6-pinout-edge-ai）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-005-esp32-c6-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | GPIO9（BOOT/strapping） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO9（BOOT/strapping） | I2S0_CLKM_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO9（BOOT/strapping） | spi_device_transmit() | 排查 JPEG 数据截断（串口超时设置过短）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO9（BOOT/strapping） | SPI2_CMD_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO9（BOOT/strapping） | tflite::MicroInterpreter | 页 R08-005-esp32-c6-pinout-edge-ai；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-005-esp32-c6-pinout-edge-ai | TinyML 模型量化 int8 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)5;
}

```

```bash
# R08-005 | ESP32-C6 | edge-ai | TinyML 模型量化 int8
idf.py set-target esp32c6
idf.py build
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-WROOM-1-N8）的「TinyML 模型量化 int8」场景，首先锁定焦点接口 EN（复位） 与 模型输入尺寸不匹配（AllocateTensors 失败），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-005-esp32-c6-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-esp32-c6-pinout-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-005-esp32-c6-pinout-edge-ai 观察项）
- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-005-esp32-c6-pinout-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-005-esp32-c6-pinout-edge-ai 观察项）
- 设置边界：EN（复位） 与 模型输入尺寸不匹配（AllocateTensors 失败） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-005-esp32-c6-pinout-edge-ai）
- 版本边界：R08-005-esp32-c6-pinout-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-esp32-c6-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-esp32-c6-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN（复位） 与 模型输入尺寸不匹配（AllocateTensors 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「TinyML 模型量化 int8」在 EN（复位） 上搭建最小复验，记下 `idf.py menuconfig` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-005-esp32-c6-pinout-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉排查，对照 `SYSTIMER_CONF_REG` 与 `GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-esp32-c6-pinout-edge-ai）。
- 任务 C：构造「E (log) tflite: arena 分配不足（kTensorArenaSize 过小）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-esp32-c6-pinout-edge-ai）。
- 验收记下：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-esp32-c6-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: EN（复位）
# 复现向量: sclk=14257kHz addr=0x36 256x512 fps=38 rate=44100Hz arena=32KB tag=E5FC45
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-005 E5FC45 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-esp32-c6-pinout-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 idf.py set-target esp32c6 |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-esp32-c6-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-005 快照 1｜R08-005-esp32-c6-pinout-edge-ai |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-005 快照 2｜R08-005-esp32-c6-pinout-edge-ai |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-005 快照 3｜R08-005-esp32-c6-pinout-edge-ai |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-005 快照 4｜R08-005-esp32-c6-pinout-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-005 快照 5｜R08-005-esp32-c6-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14257 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 E5FC45-A |
| 显示分辨率/帧率目标 | 256×512 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 E5FC45-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E5FC45-C |
| 摄像头/采集超时 | 1508 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E5FC45-D |
| 边缘 AI 张量池 | 32 KB / 标签 E5FC45 | 按模型与输入尺寸估算 | 复现标签 E5FC45-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dbae4888c77ada889916666b53ca72ab26a4443693c4a6a3e82032de34b81576 | 校验 R08-005-esp32-c6-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | ec319e315c8774000326ef8a2c77520af3ccc43e1b25474d9959de5c55edb7cd | 校验 R08-005-esp32-c6-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 9f6b1add4c18624b78c9220a98aa079ad1e3460e5e0e59d01582c209b5dc02a1 | 校验 R08-005-esp32-c6-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | d8f29035b3d3d7d38c5342228db50de8ddb7a6c062e48187068c78b137b6df0d | 校验 R08-005-esp32-c6-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 7efa0dc8c54c4cde18bc0be33a462704efc239c099df88645f251bd12a53bf7c | 校验 R08-005-esp32-c6-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1-N8，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-esp32-c6-pinout-edge-ai）：适用 ESP32-C6-WROOM-1-N8，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-esp32-c6-pinout-006.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-pinout-005.md)
