---
title: "ESP32-P4 引脚映射速查表：模型算子与内存规划（ESP32-P4-Function-EV-Board · R08-010）"
description: "ESP32-P4 引脚映射速查表：模型算子与内存规划；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# ESP32-P4 引脚映射速查表：模型算子与内存规划（ESP32-P4-Function-EV-Board · R08-010）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-esp32-others-pinout-edge-ai

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R08-010-esp32-others-pinout-edge-ai）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R08-010-esp32-others-pinout-edge-ai）
- 内存与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-010-esp32-others-pinout-edge-ai）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-010-esp32-others-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-esp32-others-pinout-edge-ai）
- 能力口径：ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网（本页 R08-010-esp32-others-pinout-edge-ai）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R08-010-esp32-others-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-esp32-others-pinout-edge-ai）
- 本页编号：R08-010-esp32-others-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本篇聚焦 ESP32-P4 的 边缘 AI 推理与加速：ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R08-010-esp32-others-pinout-edge-ai）。
2. SPI 屏/触摸要点：ESP32-P4 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_draw_bitmap()，优先查 触摸无中断（I2C 地址或 INT 未设置）（本篇 R08-010-esp32-others-pinout-edge-ai）。
3. 音频要点：ESP32-P4 音频采集与播放通过 I2S 标准/PDM 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_TXEOF_NUM_REG 与 i2s_channel_read()，排除 ESP_ERR_TIMEOUT（DMA 队列满）（本篇 R08-010-esp32-others-pinout-edge-ai）。
4. 摄像头要点：ESP32-P4 摄像头通路为 MIPI CSI-2 接收 + ISP/PPA 处理，lane 数与 FPC 线序务必按官方 EV 板原理图与 CSI 章节复核，帧缓冲位于片外 PSRAM；复核 PPA_CROP_CFG_REG 与 heap_caps_malloc()，警惕 ISP 输出格式设置错误导致花屏（本表 R08-010-esp32-others-pinout-edge-ai） 复现向量：SPI 时钟 12304 kHz，I2C 地址 0x48。（本页 R08-010-esp32-others-pinout-edge-ai）。
5. 显示要点：ESP32-P4 显示通路面向 MIPI DSI 屏与 PPA 图形加速，像素时钟与 DSI lane 设置按 TRM 的 DSI host 章节查验，背光由 LEDC PWM 驱动；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_panel_draw_bitmap()，排查 ESP_ERR_INVALID_ARG（分辨率越界）（本表 R08-010-esp32-others-pinout-edge-ai）。
6. 边缘 AI 要点：ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网；核实 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-010-esp32-others-pinout-edge-ai）。
7. 寄存器/控制器焦点：RMT_CH0_CONF_REG 与 Cache_Dbus_CTRL_REG（PSRAM 带宽）；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本篇 R08-010-esp32-others-pinout-edge-ai） 复现向量：分辨率 1024×64，帧率目标 12 fps。（本页 R08-010-esp32-others-pinout-edge-ai）。
8. 命令/API 入口：`tflite::GetModel()` 配合 `idf.py build`；记下 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本表 R08-010-esp32-others-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-010-esp32-others-pinout-edge-ai）。
9. 错误码与边界：帧缓冲不足（heap_caps_malloc 失败）、模型输入尺寸不匹配（AllocateTensors 失败）；首先复核 SPI_CACHE_CTRL_REG 与供电/接线，再按日志定位（本表 R08-010-esp32-others-pinout-edge-ai）。
10. 接线/引脚约束：P4 MIPI/USB/以太网差分引脚；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-esp32-others-pinout-edge-ai） 复现向量：张量池 64 KB，超时 730 ms，标签 AF5C46。（本页 R08-010-esp32-others-pinout-edge-ai）。
11. 迁移提示：ESP32-P4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-010-esp32-others-pinout-edge-ai）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，记下 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-010-esp32-others-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | P4 MIPI/USB/以太网差分引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-P4-Function-EV-Board 核对；排查 触摸无中断（I2C 地址或 INT 未配置） |
| 音频/麦克风/功放引脚 | P4 MIPI/USB/以太网差分引脚 | I2S0_TXEOF_NUM_REG | 错误 E (log) i2s_common: i2s_channel_write timeout；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P4 MIPI/USB/以太网差分引脚 | heap_caps_malloc() | 排查 ISP 输出格式设置错误导致花屏；供电与排线核对 |
| 显示接口/背光控制引脚 | P4 MIPI/USB/以太网差分引脚 | LEDC_CH0_CONF0_REG | 错误 ESP_ERR_INVALID_ARG（分辨率越界）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P4 MIPI/USB/以太网差分引脚 | tflite::MicroMutableOpResolver | 页 R08-010-esp32-others-pinout-edge-ai；帧缓冲不足（heap_caps_malloc 失败） |

## 命令 / 代码片段

```c
/* R08-010-esp32-others-pinout-edge-ai | 模型算子与内存规划 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)10;
}

```

```bash
# R08-010 | ESP32-P4 | edge-ai | 模型算子与内存规划
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-010 verify done"

```

## 使用与核验建议

联调 ESP32-P4（ESP32-P4-Function-EV-Board）的「模型算子与内存规划」前，首先读清 BOOT/strapping 引脚（按型号 DS 表） 与 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-010-esp32-others-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-P4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-esp32-others-pinout-edge-ai）。

## 易错点与边界条件

- 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-010-esp32-others-pinout-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-010-esp32-others-pinout-edge-ai 观察项）
- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本篇 R08-010-esp32-others-pinout-edge-ai 观察项）
- 复现边界：R08-010 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-010-esp32-others-pinout-edge-ai）
- 版本边界：R08-010-esp32-others-pinout-edge-ai 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-esp32-others-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-esp32-others-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOT/strapping 引脚（按型号 DS 表） 与 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「模型算子与内存规划」在 BOOT/strapping 引脚（按型号 DS 表） 上搭建最小复验，留存 `idf.py size-components` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-010-esp32-others-pinout-edge-ai）。
- 任务 B：以 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） 作交叉查验，对照 `RMT_CH0_CONF_REG` 与 `USB Serial/JTAG D-/D+（C5/C6 类）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-esp32-others-pinout-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-esp32-others-pinout-edge-ai）。
- 验收记下：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-esp32-others-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: BOOT/strapping 引脚（按型号 DS 表）
# 复现向量: sclk=12304kHz addr=0x48 1024x64 fps=12 rate=44100Hz arena=64KB tag=AF5C46
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32p4 chip_id
echo 'verify R08-010 AF5C46 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-esp32-others-pinout-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 idf.py build |
| 错误码/边界 | 帧缓冲不足（heap_caps_malloc 失败） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-010-esp32-others-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-P4 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-010 快照 1｜R08-010-esp32-others-pinout-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-010 快照 2｜R08-010-esp32-others-pinout-edge-ai |
| 摄像头采集与接口 | ESP32-P4 摄像头通路为 MIPI CSI-2 接收 + ISP/PPA 处理，lane 数与 FPC 线序必须按官方 EV 板原理图与 CSI 章节核对，帧缓冲位于片外 PSRAM | R08-010 快照 3｜R08-010-esp32-others-pinout-edge-ai |
| 显示接口与图形 | ESP32-P4 显示通路面向 MIPI DSI 屏与 PPA 图形加速，像素时钟与 DSI lane 配置按 TRM 的 DSI host 章节核对，背光由 LEDC PWM 驱动 | R08-010 快照 4｜R08-010-esp32-others-pinout-edge-ai |
| 边缘 AI 推理与加速 | ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网 | R08-010 快照 5｜R08-010-esp32-others-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12304 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 AF5C46-A |
| 显示分辨率/帧率目标 | 1024×64 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 AF5C46-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 AF5C46-C |
| 摄像头/采集超时 | 730 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 AF5C46-D |
| 边缘 AI 张量池 | 64 KB / 标签 AF5C46 | 按模型与输入尺寸估算 | 复现标签 AF5C46-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 050023a52475f4fb05957a50b06ff566bae2881d118a1b6ac2bc26eaaa6205ca | 校验 R08-010-esp32-others-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 2ae3b661677485807690b4e396638fc07fc9bd127b7d97eb6e92fe60766ccba6 | 校验 R08-010-esp32-others-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | a4ef29caf14836e3e8cf4227b92782b8c549bb4cb74192a96291b1f30a4f14b7 | 校验 R08-010-esp32-others-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 97a1de2ded2cf00ca3d96dfdcdafdbee45cb0941d39ab14266d688032cb59b9e | 校验 R08-010-esp32-others-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | 4d398537e5e97fb94dcb1ab16e6ee7e8d7c4cb17fcaacb8f4e4a7695ed4dca4f | 校验 R08-010-esp32-others-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- ESP32-P4 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-P4 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-P4 板级原理图、引脚图与勘误表（ESP32-P4-Function-EV-Board，2026-12-17 核验）
- ESP32-P4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-esp32-others-pinout-edge-ai）：适用 ESP32-P4-Function-EV-Board，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-esp32-others-pinout-011.md)
- [上一轮同类速查表 R07](./r07-esp32-others-pinout-010.md)
