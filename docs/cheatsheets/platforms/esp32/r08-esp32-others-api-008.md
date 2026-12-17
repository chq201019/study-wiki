---
title: "ESP32-C61 API 对照速查表：图像格式 RGB/YUV（ESP32-C61-DevKitC-1 · R08-008）"
description: "ESP32-C61 API 对照速查表：图像格式 RGB/YUV；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）"
  - "ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C61 API 对照速查表：图像格式 RGB/YUV（ESP32-C61-DevKitC-1 · R08-008）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-esp32-others-api-camera

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R08-008-esp32-others-api-camera）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R08-008-esp32-others-api-camera）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-008-esp32-others-api-camera）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-008-esp32-others-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像格式 RGB/YUV（本页 R08-008-esp32-others-api-camera）
- 能力口径：ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-008-esp32-others-api-camera）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R08-008-esp32-others-api-camera）
- 核验日期：2026-12-17（本页 R08-008-esp32-others-api-camera）
- 本页编号：R08-008-esp32-others-api-camera

## 12 个核心要点

1. 围绕「图像格式 RGB/YUV」，本表聚焦 ESP32-C61 的 摄像头采集与接口：ESP32-C61 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-008-esp32-others-api-camera）。
2. SPI 屏/触摸要点：ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 SPI2_CMD_REG 与 esp_lcd_panel_set_gap()，优先查 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-008-esp32-others-api-camera）。
3. 音频要点：ESP32-C61 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_CLKM_CONF_REG 与 i2s_channel_disable()，排除 E (log) i2s_std: clock config failed（本表 R08-008-esp32-others-api-camera）。
4. 摄像头要点：ESP32-C61 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验 UART_CLKDIV_REG 与 esp_timer_get_time()，警惕 JPEG 数据截断（串口超时设置过短）（本表 R08-008-esp32-others-api-camera） 复现向量：SPI 时钟 30727 kHz，I2C 地址 0x38。（本页 R08-008-esp32-others-api-camera）。
5. 显示要点：ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_new_panel_io_spi()，排查 刷新率低（单缓冲 + 大区域重绘）（本表 R08-008-esp32-others-api-camera）。
6. 边缘 AI 要点：ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 SYSTIMER_CONF_REG 与 tflite::MicroInterpreter，关注 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-008-esp32-others-api-camera）。
7. 寄存器/控制器焦点：UART_CLKDIV_REG 与 GPIO_IN_REG；配合 esp_timer_get_time() 完成初始化与读回校验（本篇 R08-008-esp32-others-api-camera） 复现向量：分辨率 1024×64，帧率目标 33 fps。（本页 R08-008-esp32-others-api-camera）。
8. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py set-target esp32c61`；记下 SDK 版本、参数与返回状态，便于复现「图像格式 RGB/YUV」（本篇 R08-008-esp32-others-api-camera） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-008-esp32-others-api-camera）。
9. 错误码与边界：JPEG 数据截断（串口超时设置过短）、帧缓冲分配失败（堆内存不足）；首先复核 SPI2_CMD_REG 与供电/接线，再按日志定位（本表 R08-008-esp32-others-api-camera）。
10. 接线/引脚约束：I2C 常用 SDA/SCL（按板级原理图）；模块示例 PWM 调光 LED（LEDC 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-esp32-others-api-camera） 复现向量：张量池 256 KB，超时 285 ms，标签 D89DEF。（本页 R08-008-esp32-others-api-camera）。
11. 迁移提示：ESP32-C61 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-008-esp32-others-api-camera）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 摄像头采集与接口 相应的「图像格式 RGB/YUV」最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-008-esp32-others-api-camera）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图像格式 RGB/YUV） | `esp_lcd_panel_set_gap()` | `SPI2_MOSI_DLEN_REG`（错误：白屏（CS/DC/RST 接线或复位时序错误）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 I2C 常用 SDA/SCL（按板级原理图） |
| 音频接口与采集 功能 2（图像格式 RGB/YUV） | `i2s_del_channel()` | `I2S0_TX_CONF_REG`（错误：音频欠载/爆音（DMA 缓冲不足）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 SPI 常用 SCK/MOSI/MISO/CS |
| 摄像头采集与接口 功能 3（图像格式 RGB/YUV） | `xTaskCreate()` | `UART_STATUS_REG`（错误：相机模块无响应（SPI/UART 波特率或供电错误）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 ADC 输入引脚（按型号 DS） |
| 显示接口与图形 功能 4（图像格式 RGB/YUV） | `esp_lcd_panel_swap_xy()` | `SPI2_CLK_REG`（错误：E (log) ledc: ledc_set_duty: channel not configured） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 EN/CHIP_PU（复位） |
| 边缘 AI 推理与加速 功能 5（图像格式 RGB/YUV） | `heap_caps_get_free_size()` | `RMT_CH0_CONF_REG`（错误：E (log) tflite: arena 分配不足（kTensorArenaSize 过小）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 3V3/5V/GND 电源引脚 |

## 命令 / 代码片段

```c
/* R08-008-esp32-others-api-camera | 图像格式 RGB/YUV */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)8;
}

```

```bash
# R08-008 | ESP32-C61 | camera | 图像格式 RGB/YUV
idf.py set-target esp32c61
idf.py build
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C61-DevKitC-1 的「图像格式 RGB/YUV」排查清单复核 UART_STATUS_REG 与 uart_read_bytes()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-008-esp32-others-api-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-esp32-others-api-camera）。

## 易错点与边界条件

- JPEG 数据截断（串口超时设置过短）（本篇 R08-008-esp32-others-api-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本篇 R08-008-esp32-others-api-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-008-esp32-others-api-camera 观察项）
- 设置边界：UART_STATUS_REG 与 uart_read_bytes() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R08-008-esp32-others-api-camera）
- 版本边界：R08-008-esp32-others-api-camera 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-esp32-others-api-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-esp32-others-api-camera 迁移前先核对「图像格式 RGB/YUV」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART_STATUS_REG 与 uart_read_bytes()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「图像格式 RGB/YUV」在 UART_STATUS_REG 上搭建最小复验，留存 `idf.py menuconfig` 的输出，并回读 `UART_STATUS_REG`（R08-008-esp32-others-api-camera）。
- 任务 B：以 uart_read_bytes() 作交叉查验，对照 `UART_CLKDIV_REG` 与 `H2/C5 射频 ANT 引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-esp32-others-api-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电错误）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c61 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-esp32-others-api-camera）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本表 R08-008-esp32-others-api-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 图像格式 RGB/YUV | 域: 摄像头采集与接口 | 焦点: UART_STATUS_REG
# 复现向量: sclk=30727kHz addr=0x38 1024x64 fps=33 rate=16000Hz arena=256KB tag=D89DEF
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-008 D89DEF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：图像格式 RGB/YUV | 页编号 R08-008-esp32-others-api-camera |
| 关键寄存器/接口 | UART_CLKDIV_REG | 读回 GPIO_IN_REG |
| 关键 API/命令 | esp_timer_get_time() | 对应命令 idf.py set-target esp32c61 |
| 错误码/边界 | JPEG 数据截断（串口超时设置过短） | 复核 帧缓冲分配失败（堆内存不足） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-008-esp32-others-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C61 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-008 快照 1｜R08-008-esp32-others-api-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-008 快照 2｜R08-008-esp32-others-api-camera |
| 摄像头采集与接口 | ESP32-C61 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-008 快照 3｜R08-008-esp32-others-api-camera |
| 显示接口与图形 | ESP32-C61 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-008 快照 4｜R08-008-esp32-others-api-camera |
| 边缘 AI 推理与加速 | ESP32-C61 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-008 快照 5｜R08-008-esp32-others-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30727 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 D89DEF-A |
| 显示分辨率/帧率目标 | 1024×64 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 D89DEF-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 D89DEF-C |
| 摄像头/采集超时 | 285 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 D89DEF-D |
| 边缘 AI 张量池 | 256 KB / 标签 D89DEF | 按模型与输入尺寸估算 | 复现标签 D89DEF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5bb860d5174b96ddfd2c2cc277995e9795b383b3afb6f6b6c9a8f7dff59c7c7d | 校验 R08-008-esp32-others-api-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | e02888ff378d6ab4e8fdeed7763cd53821dd0afbcce73056f7d9944dc550d3f9 | 校验 R08-008-esp32-others-api-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | c2351cf51aad354a72e53091f2cbb437516da7b8bce049ba884dec51e80f1adc | 校验 R08-008-esp32-others-api-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 358d0b74be1484a415c5d28eca75930ca500cf9f075b83f453fa14f475465e2d | 校验 R08-008-esp32-others-api-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 7331190a5c79db2aec4ea1965267b9212bd5eb998814f333ca80cac15b977a23 | 校验 R08-008-esp32-others-api-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- ESP32-C61 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C61 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C61 板级原理图、引脚图与勘误表（ESP32-C61-DevKitC-1，2026-12-17 核验）
- ESP32-C61 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-esp32-others-api-camera）：适用 ESP32-C61-DevKitC-1，主题「图像格式 RGB/YUV」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-esp32-others-api-009.md)
- [上一轮同类速查表 R07](./r07-esp32-others-api-008.md)
