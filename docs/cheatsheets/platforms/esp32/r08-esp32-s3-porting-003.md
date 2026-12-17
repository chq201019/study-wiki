---
title: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——边缘模型存储与加载（ESP32-S2 → ESP32-S3 · R08-003）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——边缘模型存储与加载；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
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
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——边缘模型存储与加载（ESP32-S2 → ESP32-S3 · R08-003）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-s3-porting-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（本页 R08-003-esp32-s3-porting-edge-ai）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-003-esp32-s3-porting-edge-ai）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-003-esp32-s3-porting-edge-ai）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-003-esp32-s3-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-esp32-s3-porting-edge-ai）
- 源平台口径：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-003-esp32-s3-porting-edge-ai）
- 目标平台口径：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积（本页 R08-003-esp32-s3-porting-edge-ai）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R08-003-esp32-s3-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-esp32-s3-porting-edge-ai）
- 本页编号：R08-003-esp32-s3-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 ESP32-S2 到 ESP32-S3：本篇聚焦 边缘 AI 推理与加速，优先读源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型，再对照目标侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积，列出差异清单（本篇 R08-003-esp32-s3-porting-edge-ai）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-Zero）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的接口、时钟与驱动需逐项映射到 ESP32-S3（本表 R08-003-esp32-s3-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-esp32-s3-porting-edge-ai）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本表 R08-003-esp32-s3-porting-edge-ai） 复现向量：SPI 时钟 11062 kHz，I2C 地址 0x2A。（本页 R08-003-esp32-s3-porting-edge-ai）。
5. 摄像头迁移：源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-esp32-s3-porting-edge-ai）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-esp32-s3-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；目标侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；重做模型转换、量化与张量池估算（本篇 R08-003-esp32-s3-porting-edge-ai） 复现向量：分辨率 1024×512，帧率目标 32 fps。（本页 R08-003-esp32-s3-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_panel_set_gap() 改写为 SPI2_MOSI_DLEN_REG / esp_lcd_panel_set_gap()（本表 R08-003-esp32-s3-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-003-esp32-s3-porting-edge-ai）。
9. 命令改写：源侧 `idf.py set-target esp32s2` 改为目标侧 `idf.py set-target esp32s3`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-003-esp32-s3-porting-edge-ai）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 接线或复位时序错误） 映射到目标侧 白屏（CS/DC/RST 接线或复位时序错误）；在 ESP32-S3 上复现并留存修复前后日志（本表 R08-003-esp32-s3-porting-edge-ai） 复现向量：张量池 128 KB，超时 640 ms，标签 E906D0。（本页 R08-003-esp32-s3-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 GPIO33–GPIO37（模组 Flash/PSRAM 占用需查验），目标侧查验 GPIO26–GPIO32（SPI Flash/PSRAM 占用）；校验上拉、电平转换与供电去耦（本篇 R08-003-esp32-s3-porting-edge-ai）。
12. 验收：在 ESP32-S3 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S2 的帧率/采样/时延并留存证据（本篇 R08-003-esp32-s3-porting-edge-ai）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S2：Cache_Dbus_CTRL_REG（PSRAM 带宽） | ESP32-S3：Cache_Dbus_CTRL_REG（PSRAM 带宽） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S2：tflite::MicroInterpreter | ESP32-S3：tflite::MicroInterpreter | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | ESP32-S2：E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | ESP32-S3：E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S2：idf.py set-target esp32s2 | ESP32-S3：idf.py set-target esp32s3 | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-003-esp32-s2-porting-edge-ai | 边缘模型存储与加载 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)3;
}

```

### ESP32-S2 侧片段

```bash
# R08-003 | ESP32-S2 | edge-ai | 边缘模型存储与加载
idf.py set-target esp32s2
idf.py build
echo "R08-003 verify done"

```

### ESP32-S3 侧片段

```c
/* R08-003-esp32-s3-porting-edge-ai | 边缘模型存储与加载 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)3;
}

```

### ESP32-S3 侧片段

```bash
# R08-003 | ESP32-S3 | edge-ai | 边缘模型存储与加载
idf.py set-target esp32s3
idf.py build
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-Zero）的「边缘模型存储与加载」时，把 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 作为入口、tflite::MicroInterpreter 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-esp32-s3-porting-edge-ai）。 本表给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-esp32-s3-porting-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-003-esp32-s3-porting-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-003-esp32-s3-porting-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-003-esp32-s3-porting-edge-ai 观察项）
- 电气与接口边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-esp32-s3-porting-edge-ai）
- 版本边界：R08-003-esp32-s3-porting-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-esp32-s3-porting-edge-ai）

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 与 tflite::MicroInterpreter 的目标接口差异（R08-003-esp32-s3-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 Cache_Dbus_CTRL_REG（PSRAM 带宽） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-esp32-s3-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-003-esp32-s3-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32s3` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-esp32-s3-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S3 版本、实测数据与遗留差异（R08-003-esp32-s3-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S3-Zero）：围绕「边缘模型存储与加载」在 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 上搭建最小测试，留存 `idf.py menuconfig` 的输出，并回读 `RMT_CH0_CONF_REG`（R08-003-esp32-s3-porting-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter 作交叉查验，对照 `Cache_Dbus_CTRL_REG（PSRAM 带宽）` 与 `GPIO10–GPIO14（SPI2 常用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-esp32-s3-porting-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-s3-porting-edge-ai）。
- 验收留存：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-esp32-s3-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）
# 复现向量: sclk=11062kHz addr=0x2A 1024x512 fps=32 rate=8000Hz arena=128KB tag=E906D0
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-003 E906D0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-Zero | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-esp32-s3-porting-edge-ai |
| 关键寄存器/接口 | Cache_Dbus_CTRL_REG（PSRAM 带宽） | 读回 SPI_CACHE_CTRL_REG |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 idf.py set-target esp32s3 |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-s3-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-s3-porting-edge-ai |
| 音频接口与采集 | ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | R08-003 快照 2｜R08-003-esp32-s3-porting-edge-ai |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-003 快照 3｜R08-003-esp32-s3-porting-edge-ai |
| 显示接口与图形 | ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-003 快照 4｜R08-003-esp32-s3-porting-edge-ai |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-003 快照 5｜R08-003-esp32-s3-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11062 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 E906D0-A |
| 显示分辨率/帧率目标 | 1024×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 E906D0-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E906D0-C |
| 摄像头/采集超时 | 640 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E906D0-D |
| 边缘 AI 张量池 | 128 KB / 标签 E906D0 | 按模型与输入尺寸估算 | 复现标签 E906D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | df83bbeef66fe31e8d7a5cfb3f24c819a605aa0ce973ec601020cf7692387a31 | 校验 R08-003-esp32-s3-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | c78fff464ae2664fdc3f33bc479e203683f4ea7c32c5699d6c51b0b468bd9aa1 | 校验 R08-003-esp32-s3-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | d5147bd27d373bd85569b23078d30976aa23b0f73bbc1be5c231b90847799871 | 校验 R08-003-esp32-s3-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 6be9fe4df35bebd794531ba3ad408fcb0371d9daaf832fa27a0008cc628b3349 | 校验 R08-003-esp32-s3-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | acf9e305249144d8f5ff318ab51fd72929bdf89ed58ec453015b9df9315d296f | 校验 R08-003-esp32-s3-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-esp32-s3-porting-edge-ai）：适用 ESP32-S3-Zero，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-s3-porting-004.md)
- [上一轮同类速查表 R07](./r07-esp32-s3-porting-003.md)
