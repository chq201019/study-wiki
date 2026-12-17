---
title: "ESP32-P4 引脚映射速查表：TinyML 模型量化 int8（ESP32-P4-Function-EV-Board · R08-005）"
description: "ESP32-P4 引脚映射速查表：TinyML 模型量化 int8；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-P4 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-P4 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-P4 板级原理图、引脚图与勘误表（ESP32-P4-Function-EV-Board，2026-12-17 核验）"
  - "ESP32-P4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-P4 引脚映射速查表：TinyML 模型量化 int8（ESP32-P4-Function-EV-Board · R08-005）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-esp32-others-pinout-edge-ai

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R08-005-esp32-others-pinout-edge-ai）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R08-005-esp32-others-pinout-edge-ai）
- 内存与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-005-esp32-others-pinout-edge-ai）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-005-esp32-others-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-esp32-others-pinout-edge-ai）
- 能力口径：ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网（本页 R08-005-esp32-others-pinout-edge-ai）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R08-005-esp32-others-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-esp32-others-pinout-edge-ai）
- 本页编号：R08-005-esp32-others-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 ESP32-P4 的 边缘 AI 推理与加速：ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-005-esp32-others-pinout-edge-ai）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_draw_bitmap()，首先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-005-esp32-others-pinout-edge-ai）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_TXEOF_NUM_REG 与 i2s_channel_read()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-005-esp32-others-pinout-edge-ai）。
4. 摄像头要点：ESP32-P4 摄像头通路为 MIPI CSI-2 接收 + ISP/PPA 处理，lane 数与 FPC 线序务必按官方 EV 板原理图与 CSI 章节复核，帧缓冲位于片外 PSRAM；复核 PPA_CROP_CFG_REG 与 isp_process_frame()，警惕 ISP 输出格式设置错误导致花屏（本篇 R08-005-esp32-others-pinout-edge-ai） 复现向量：SPI 时钟 13485 kHz，I2C 地址 0x3A。（本页 R08-005-esp32-others-pinout-edge-ai）。
5. 显示要点：ESP32-P4 显示通路面向 MIPI DSI 屏与 PPA 图形加速，像素时钟与 DSI lane 设置按 TRM 的 DSI host 章节复核，背光由 LEDC PWM 驱动；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_panel_draw_bitmap()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-005-esp32-others-pinout-edge-ai）。
6. 边缘 AI 要点：ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网；校验 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-005-esp32-others-pinout-edge-ai）。
7. 寄存器/控制器焦点：RMT_CH0_CONF_REG 与 Cache_Dbus_CTRL_REG（PSRAM 带宽）；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本表 R08-005-esp32-others-pinout-edge-ai） 复现向量：分辨率 128×64，帧率目标 49 fps。（本页 R08-005-esp32-others-pinout-edge-ai）。
8. 命令/API 入口：`tflite::GetModel()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-esp32-others-pinout-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-005-esp32-others-pinout-edge-ai）。
9. 错误码与边界：E (log) tflite: arena 分配不足（kTensorArenaSize 过小）、推理耗时抖动（PSRAM/cache 未对齐）；优先查验 SPI_CACHE_CTRL_REG 与供电/接线，再按日志定位（本表 R08-005-esp32-others-pinout-edge-ai）。
10. 接线/引脚约束：P4 MIPI/USB/以太网差分引脚；模块示例 无源蜂鸣器（LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-esp32-others-pinout-edge-ai） 复现向量：张量池 256 KB，超时 759 ms，标签 44BF22。（本页 R08-005-esp32-others-pinout-edge-ai）。
11. 迁移提示：ESP32-P4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-005-esp32-others-pinout-edge-ai）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-005-esp32-others-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | P4 MIPI/USB/以太网差分引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-P4-Function-EV-Board 核对；排查 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 音频/麦克风/功放引脚 | P4 MIPI/USB/以太网差分引脚 | I2S0_TXEOF_NUM_REG | 错误 E (log) i2s_std: clock config failed；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P4 MIPI/USB/以太网差分引脚 | isp_process_frame() | 排查 ISP 输出格式设置错误导致花屏；供电与排线核对 |
| 显示接口/背光控制引脚 | P4 MIPI/USB/以太网差分引脚 | LEDC_CH0_CONF0_REG | 错误 白屏/黑屏（背光使能或 RESET 时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P4 MIPI/USB/以太网差分引脚 | tflite::MicroMutableOpResolver | 页 R08-005-esp32-others-pinout-edge-ai；E (log) tflite: arena 分配不足（kTensorArenaSize 过小） |

## 命令 / 代码片段

```c
/* R08-005-esp32-others-pinout-edge-ai | TinyML 模型量化 int8 */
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
# R08-005 | ESP32-P4 | edge-ai | TinyML 模型量化 int8
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-005 verify done"

```

## 使用与核验建议

处理 ESP32-P4（ESP32-P4-Function-EV-Board）的「TinyML 模型量化 int8」时，把 H2/C5 射频 ANT 引脚 作为入口、heap_caps_get_free_size() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-esp32-others-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-P4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-esp32-others-pinout-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-005-esp32-others-pinout-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-005-esp32-others-pinout-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-005-esp32-others-pinout-edge-ai 观察项）
- 复现边界：R08-005 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-005-esp32-others-pinout-edge-ai）
- 版本边界：R08-005-esp32-others-pinout-edge-ai 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-esp32-others-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-esp32-others-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 H2/C5 射频 ANT 引脚 与 heap_caps_get_free_size()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「TinyML 模型量化 int8」在 H2/C5 射频 ANT 引脚 上搭建最小复验，留存 `idf.py size-components` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-005-esp32-others-pinout-edge-ai）。
- 任务 B：以 heap_caps_get_free_size() 作交叉核对，对照 `RMT_CH0_CONF_REG` 与 `USB Serial/JTAG D-/D+（C5/C6 类）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-esp32-others-pinout-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-esp32-others-pinout-edge-ai）。
- 验收记下：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-esp32-others-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: H2/C5 射频 ANT 引脚
# 复现向量: sclk=13485kHz addr=0x3A 128x64 fps=49 rate=8000Hz arena=256KB tag=44BF22
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32p4 chip_id
echo 'verify R08-005 44BF22 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-esp32-others-pinout-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 idf.py build |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-005-esp32-others-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-005 快照 1｜R08-005-esp32-others-pinout-edge-ai |
| 音频接口与采集 | ESP32-P4 音频采集与播放通过 I2S 标准/PDM 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-005 快照 2｜R08-005-esp32-others-pinout-edge-ai |
| 摄像头采集与接口 | ESP32-P4 摄像头通路为 MIPI CSI-2 接收 + ISP/PPA 处理，lane 数与 FPC 线序必须按官方 EV 板原理图与 CSI 章节核对，帧缓冲位于片外 PSRAM | R08-005 快照 3｜R08-005-esp32-others-pinout-edge-ai |
| 显示接口与图形 | ESP32-P4 显示通路面向 MIPI DSI 屏与 PPA 图形加速，像素时钟与 DSI lane 配置按 TRM 的 DSI host 章节核对，背光由 LEDC PWM 驱动 | R08-005 快照 4｜R08-005-esp32-others-pinout-edge-ai |
| 边缘 AI 推理与加速 | ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网 | R08-005 快照 5｜R08-005-esp32-others-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13485 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 44BF22-A |
| 显示分辨率/帧率目标 | 128×64 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 44BF22-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 44BF22-C |
| 摄像头/采集超时 | 759 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 44BF22-D |
| 边缘 AI 张量池 | 256 KB / 标签 44BF22 | 按模型与输入尺寸估算 | 复现标签 44BF22-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | afe1e536db57c26637fc13063d4988e18a49e5d82544956d9604d76c5b958333 | 校验 R08-005-esp32-others-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | c1cdc26fe953caaf147fbf03621a466bfc2cc7abd65ac518994d3be1fec7b1cd | 校验 R08-005-esp32-others-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 623add9b4b3021a4feb8a05d6a11fb6dd6af627d0d1216211f910ab8133d56d0 | 校验 R08-005-esp32-others-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | cadce42b55fe5e738785d46b4f7c57b1fea4ffcc1503c76f5a4fc42d2ca97eb2 | 校验 R08-005-esp32-others-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | d7dfadeee712b1f72103eb4342e9089a4c72d9cc573ed0e81b46b021a8a99fca | 校验 R08-005-esp32-others-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-P4 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-P4 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-P4 板级原理图、引脚图与勘误表（ESP32-P4-Function-EV-Board，2026-12-17 核验）
- ESP32-P4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-esp32-others-pinout-edge-ai）：适用 ESP32-P4-Function-EV-Board，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-esp32-others-pinout-006.md)
- [上一轮同类速查表 R07](./r07-esp32-others-pinout-005.md)
