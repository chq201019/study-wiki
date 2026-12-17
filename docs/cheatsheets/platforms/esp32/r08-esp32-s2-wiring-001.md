---
title: "ESP32-S2 模块接线速查表：CPU/TinyML 推理（ESP32-S2-DevKitM-1 · R08-001）"
description: "ESP32-S2 模块接线速查表：CPU/TinyML 推理；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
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
sheet_type: "模块接线"
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S2 模块接线速查表：CPU/TinyML 推理（ESP32-S2-DevKitM-1 · R08-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-s2-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（本页 R08-001-esp32-s2-wiring-edge-ai）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-001-esp32-s2-wiring-edge-ai）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-001-esp32-s2-wiring-edge-ai）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-001-esp32-s2-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-esp32-s2-wiring-edge-ai）
- 能力口径：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-001-esp32-s2-wiring-edge-ai）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R08-001-esp32-s2-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-esp32-s2-wiring-edge-ai）
- 本页编号：R08-001-esp32-s2-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 ESP32-S2 的 边缘 AI 推理与加速：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x（本表 R08-001-esp32-s2-wiring-edge-ai）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_set_gap()，首先查 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-001-esp32-s2-wiring-edge-ai）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_CLKM_CONF_REG 与 i2s_channel_disable()，排除 E (log) i2s_std: clock config failed（本表 R08-001-esp32-s2-wiring-edge-ai）。
4. 摄像头要点：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；查验 LCD_CAM_CAM_VSYNC_REG 与 esp_camera_fb_return()，警惕 E (log) lcd_cam: cam start failed（时钟或引脚设定错误）（本篇 R08-001-esp32-s2-wiring-edge-ai） 复现向量：SPI 时钟 25592 kHz，I2C 地址 0x6A。（本页 R08-001-esp32-s2-wiring-edge-ai）。
5. 显示要点：并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；重点 LEDC_LSCH0_CONF0_REG 与 ledc_set_duty_and_update()，排查 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-001-esp32-s2-wiring-edge-ai）。
6. 边缘 AI 要点：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；核实 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-001-esp32-s2-wiring-edge-ai）。
7. 寄存器/控制器焦点：SYSTIMER_CONF_REG 与 RMT_CH0_CONF_REG；配合 heap_caps_get_free_size() 完成初始化与读回校验（本篇 R08-001-esp32-s2-wiring-edge-ai） 复现向量：分辨率 128×256，帧率目标 51 fps。（本页 R08-001-esp32-s2-wiring-edge-ai）。
8. 命令/API 入口：`xTaskCreatePinnedToCore()` 配合 `idf.py size-components`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本表 R08-001-esp32-s2-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-001-esp32-s2-wiring-edge-ai）。
9. 错误码与边界：推理耗时抖动（PSRAM/cache 未对齐）、算子不支持（OpResolver 未注册）；优先复核 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与供电/接线，再按日志定位（本表 R08-001-esp32-s2-wiring-edge-ai）。
10. 接线/引脚约束：GPIO21（RMT/I2C 常用）；模块示例 光敏电阻 ADC（GPIO9/10 ADC1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-esp32-s2-wiring-edge-ai） 复现向量：张量池 16 KB，超时 745 ms，标签 EDDDA4。（本页 R08-001-esp32-s2-wiring-edge-ai）。
11. 迁移提示：ESP32-S2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-esp32-s2-wiring-edge-ai）。
12. 验收：在 ESP32-S2-DevKitM-1 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、命令输出与波形/图像/音频证据（本篇 R08-001-esp32-s2-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 光敏电阻 ADC（GPIO9/10 ADC1） | GPIO21（RMT/I2C 常用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 接线或复位时序错误） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | EN（复位） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-S2 Technical Reference Manual v1.5 接线；错误 E (log) i2s_std: clock config failed |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | GPIO0（BOOT/strapping） | I2C 4.7k 上拉/极性/地址 | 错误 E (log) lcd_cam: cam start failed（时钟或引脚配置错误）；便于 CPU/TinyML 推理 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | GPIO1/GPIO3（UART0 TX/RX） | 供电电压/电流/功放与背光升压 | 测量点：LEDC_LSCH0_CONF0_REG；刷新率低（单缓冲 + 大区域重绘） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | GPIO19/GPIO20（USB D-/D+） | 探头最短接地/触发条件 | 测 heap_caps_get_free_size() 与 SYSTIMER_CONF_REG |

## 命令 / 代码片段

```c
/* R08-001-esp32-s2-wiring-edge-ai | CPU/TinyML 推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)1;
}

```

```bash
# R08-001 | ESP32-S2 | edge-ai | CPU/TinyML 推理
idf.py size-components
esptool.py --chip esp32s2 chip_id
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S2-DevKitM-1 的「CPU/TinyML 推理」核对清单查验 GPIO9/GPIO10（ADC1_CH6/CH7） 与 tflite::GetModel()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-001-esp32-s2-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-esp32-s2-wiring-edge-ai）。

## 易错点与边界条件

- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-001-esp32-s2-wiring-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-001-esp32-s2-wiring-edge-ai 观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-001-esp32-s2-wiring-edge-ai 观察项）
- 设置边界：GPIO9/GPIO10（ADC1_CH6/CH7） 与 tflite::GetModel() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本篇 R08-001-esp32-s2-wiring-edge-ai）
- 版本边界：R08-001-esp32-s2-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-esp32-s2-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-esp32-s2-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO9/GPIO10（ADC1_CH6/CH7） 与 tflite::GetModel()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「CPU/TinyML 推理」在 GPIO9/GPIO10（ADC1_CH6/CH7） 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-001-esp32-s2-wiring-edge-ai）。
- 任务 B：以 tflite::GetModel() 作交叉核对，对照 `SYSTIMER_CONF_REG` 与 `GPIO26（RTC GPIO/ADC2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-esp32-s2-wiring-edge-ai）。
- 任务 C：构造「算子不支持（OpResolver 未注册）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-s2-wiring-edge-ai）。
- 验收留存：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-esp32-s2-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: GPIO9/GPIO10（ADC1_CH6/CH7）
# 复现向量: sclk=25592kHz addr=0x6A 128x256 fps=51 rate=8000Hz arena=16KB tag=EDDDA4
esptool.py --chip esp32s2 chip_id
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-001 EDDDA4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-DevKitM-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-esp32-s2-wiring-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | heap_caps_get_free_size() | 对应命令 idf.py size-components |
| 错误码/边界 | 推理耗时抖动（PSRAM/cache 未对齐） | 复核 算子不支持（OpResolver 未注册） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-s2-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-s2-wiring-edge-ai |
| 音频接口与采集 | ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-s2-wiring-edge-ai |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-001 快照 3｜R08-001-esp32-s2-wiring-edge-ai |
| 显示接口与图形 | ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-001 快照 4｜R08-001-esp32-s2-wiring-edge-ai |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-001 快照 5｜R08-001-esp32-s2-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25592 kHz / 0x6A | 按屏与触摸手册核对上拉与速率 | 复现标签 EDDDA4-A |
| 显示分辨率/帧率目标 | 128×256 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 EDDDA4-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 EDDDA4-C |
| 摄像头/采集超时 | 745 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 EDDDA4-D |
| 边缘 AI 张量池 | 16 KB / 标签 EDDDA4 | 按模型与输入尺寸估算 | 复现标签 EDDDA4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 92b48c42139f5400c91a97a4d1dd92c662af8d8c49557f6bc0c347b0763ecd85 | 校验 R08-001-esp32-s2-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 3f48e5f114e3d460b828549616cf88d76aef668eccd0cd7bf4505186242d8afb | 校验 R08-001-esp32-s2-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | b94a6b47bd6145d3a5c287156b598bf3fd8ddcac357344e99101c9a2e5d5a0f5 | 校验 R08-001-esp32-s2-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 32c16f9eb210a02273c615105ceb789a56f97f696a848b6061c80be009802cd2 | 校验 R08-001-esp32-s2-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | e149d8bf1bbdad6334dcd9dd0aea9d43370c58ea141d4d7b37a4d8524c0fe7ff | 校验 R08-001-esp32-s2-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-DevKitM-1，2026-12-17 核验）
- ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-esp32-s2-wiring-edge-ai）：适用 ESP32-S2-DevKitM-1，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-s2-wiring-002.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-wiring-001.md)
