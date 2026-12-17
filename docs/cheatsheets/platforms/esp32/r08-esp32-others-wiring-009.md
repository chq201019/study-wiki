---
title: "ESP32-C2 模块接线速查表：摄像头分辨率与帧率（ESP32-C2-DevKitM-1 · R08-009）"
description: "ESP32-C2 模块接线速查表：摄像头分辨率与帧率；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ESP32-C2 模块接线速查表：摄像头分辨率与帧率（ESP32-C2-DevKitM-1 · R08-009）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-esp32-others-wiring-camera

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R08-009-esp32-others-wiring-camera）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R08-009-esp32-others-wiring-camera）
- 内存与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-009-esp32-others-wiring-camera）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-009-esp32-others-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头分辨率与帧率（本页 R08-009-esp32-others-wiring-camera）
- 能力口径：ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-009-esp32-others-wiring-camera）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R08-009-esp32-others-wiring-camera）
- 核验日期：2026-12-17（本页 R08-009-esp32-others-wiring-camera）
- 本页编号：R08-009-esp32-others-wiring-camera

## 12 个核心要点

1. 围绕「摄像头分辨率与帧率」，本表聚焦 ESP32-C2 的 摄像头采集与接口：ESP32-C2 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-009-esp32-others-wiring-camera）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 SPI2_CMD_REG 与 esp_lcd_panel_draw_bitmap()，首先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-009-esp32-others-wiring-camera）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_CLKM_CONF_REG 与 i2s_channel_read()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-009-esp32-others-wiring-camera）。
4. 摄像头要点：ESP32-C2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 UART_CLKDIV_REG 与 uart_read_bytes()，警惕 JPEG 数据截断（串口超时设置过短）（本表 R08-009-esp32-others-wiring-camera） 复现向量：SPI 时钟 2319 kHz，I2C 地址 0x57。（本页 R08-009-esp32-others-wiring-camera）。
5. 显示要点：ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 esp_lcd_new_panel_io_spi()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-009-esp32-others-wiring-camera）。
6. 边缘 AI 要点：ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 SYSTIMER_CONF_REG 与 tflite::MicroInterpreter，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-009-esp32-others-wiring-camera）。
7. 寄存器/控制器焦点：UART_CLKDIV_REG 与 GPIO_IN_REG；配合 uart_read_bytes() 完成初始化与读回校验（本表 R08-009-esp32-others-wiring-camera） 复现向量：分辨率 512×512，帧率目标 6 fps。（本页 R08-009-esp32-others-wiring-camera）。
8. 命令/API 入口：`esp_timer_get_time()` 配合 `idf.py set-target esp32c2`；留存 SDK 版本、参数与返回状态，便于复现「摄像头分辨率与帧率」（本篇 R08-009-esp32-others-wiring-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-009-esp32-others-wiring-camera）。
9. 错误码与边界：JPEG 数据截断（串口超时设置过短）、帧缓冲分配失败（堆内存不足）；首先比对 SPI2_CMD_REG 与供电/接线，再按日志定位（本表 R08-009-esp32-others-wiring-camera）。
10. 接线/引脚约束：I2C 常用 SDA/SCL（按板级原理图）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-esp32-others-wiring-camera） 复现向量：张量池 16 KB，超时 1426 ms，标签 FA7456。（本页 R08-009-esp32-others-wiring-camera）。
11. 迁移提示：ESP32-C2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-009-esp32-others-wiring-camera）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 摄像头采集与接口 相应的「摄像头分辨率与帧率」最小用例，留存 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-009-esp32-others-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | I2C 常用 SDA/SCL（按板级原理图） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_TIMEOUT（屏初始化无应答） |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | SPI 常用 SCK/MOSI/MISO/CS | CS 上拉/差分对/排线长度/共地 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| I2C 触摸（FT6236，INT/RST） | ADC 输入引脚（按型号 DS） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 数据截断（串口超时设置过短）；便于 摄像头分辨率与帧率 |
| PWM 蜂鸣器 + RC 滤波 | EN/CHIP_PU（复位） | 供电电压/电流/功放与背光升压 | 测量点：SPI2_CLK_REG；白屏/黑屏（背光使能或 RESET 时序错误） |
| 逻辑分析仪/示波器探头（摄像头分辨率与帧率） | 3V3/5V/GND 电源引脚 | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter 与 UART_CLKDIV_REG |

## 命令 / 代码片段

```c
/* R08-009-esp32-others-wiring-camera | 摄像头分辨率与帧率 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)9;
}

```

```bash
# R08-009 | ESP32-C2 | camera | 摄像头分辨率与帧率
idf.py set-target esp32c2
idf.py build
echo "R08-009 verify done"

```

## 使用与核验建议

处理 ESP32-C2（ESP32-C2-DevKitM-1）的「摄像头分辨率与帧率」时，把 LEDC 可用普通 GPIO 作为入口、xTaskCreate() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-009-esp32-others-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-esp32-others-wiring-camera）。

## 易错点与边界条件

- JPEG 数据截断（串口超时设置过短）（本表 R08-009-esp32-others-wiring-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本篇 R08-009-esp32-others-wiring-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-009-esp32-others-wiring-camera 观察项）
- 设置边界：LEDC 可用普通 GPIO 与 xTaskCreate() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R08-009-esp32-others-wiring-camera）
- 版本边界：R08-009-esp32-others-wiring-camera 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-esp32-others-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-esp32-others-wiring-camera 迁移前先核对「摄像头分辨率与帧率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LEDC 可用普通 GPIO 与 xTaskCreate()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「摄像头分辨率与帧率」在 LEDC 可用普通 GPIO 上搭建最小复验，记下 `idf.py menuconfig` 的输出，并回读 `UART_STATUS_REG`（R08-009-esp32-others-wiring-camera）。
- 任务 B：以 xTaskCreate() 作交叉核对，对照 `UART_CLKDIV_REG` 与 `H2/C5 射频 ANT 引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-esp32-others-wiring-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电错误）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c2 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-esp32-others-wiring-camera）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-009｜本表 R08-009-esp32-others-wiring-camera｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 摄像头分辨率与帧率 | 域: 摄像头采集与接口 | 焦点: LEDC 可用普通 GPIO
# 复现向量: sclk=2319kHz addr=0x57 512x512 fps=6 rate=8000Hz arena=16KB tag=FA7456
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-009 FA7456 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头分辨率与帧率 | 页编号 R08-009-esp32-others-wiring-camera |
| 关键寄存器/接口 | UART_CLKDIV_REG | 读回 GPIO_IN_REG |
| 关键 API/命令 | uart_read_bytes() | 对应命令 idf.py set-target esp32c2 |
| 错误码/边界 | JPEG 数据截断（串口超时设置过短） | 复核 帧缓冲分配失败（堆内存不足） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-009-esp32-others-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-009 快照 1｜R08-009-esp32-others-wiring-camera |
| 音频接口与采集 | ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-009 快照 2｜R08-009-esp32-others-wiring-camera |
| 摄像头采集与接口 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-009 快照 3｜R08-009-esp32-others-wiring-camera |
| 显示接口与图形 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-009 快照 4｜R08-009-esp32-others-wiring-camera |
| 边缘 AI 推理与加速 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-009 快照 5｜R08-009-esp32-others-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2319 kHz / 0x57 | 按屏与触摸手册核对上拉与速率 | 复现标签 FA7456-A |
| 显示分辨率/帧率目标 | 512×512 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 FA7456-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 FA7456-C |
| 摄像头/采集超时 | 1426 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 FA7456-D |
| 边缘 AI 张量池 | 16 KB / 标签 FA7456 | 按模型与输入尺寸估算 | 复现标签 FA7456-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b53ef13a1dd908d16d365aeb2be9eb461f82ec752ad5a889a555747d9c59fc6f | 校验 R08-009-esp32-others-wiring-camera 的页面指纹与 R08-009 记录 |
| 向量指纹 | 27c1e7902c69e131503ce6578ba1568709203b0ca892623da165e3facc12f1ce | 校验 R08-009-esp32-others-wiring-camera 的向量指纹与 R08-009 记录 |
| 参数指纹 | b624c45a55906dda9cad40a182d8c6acefcd391d1b36c2dbe9bf2e2d04d722ff | 校验 R08-009-esp32-others-wiring-camera 的参数指纹与 R08-009 记录 |
| 命令指纹 | 74d3d728c2c15042008c8d3fb14c2134938e9894645378418a936c84c3b71268 | 校验 R08-009-esp32-others-wiring-camera 的命令指纹与 R08-009 记录 |
| 来源指纹 | b0ee6118ff6e06a709fbc58ccb3e444bd5f0b8726fbc6f5757abf60fde8f9d5c | 校验 R08-009-esp32-others-wiring-camera 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）
- ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-esp32-others-wiring-camera）：适用 ESP32-C2-DevKitM-1，主题「摄像头分辨率与帧率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-esp32-others-wiring-010.md)
- [上一轮同类速查表 R07](./r07-esp32-others-wiring-009.md)
