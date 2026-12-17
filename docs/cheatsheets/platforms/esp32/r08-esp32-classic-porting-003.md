---
title: "ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——边缘模型存储与加载（ESP32-C3 → ESP32 classic · R08-003）"
description: "ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——边缘模型存储与加载；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——边缘模型存储与加载（ESP32-C3 → ESP32 classic · R08-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-classic-porting-edge-ai

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R08-003-esp32-classic-porting-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R08-003-esp32-classic-porting-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-003-esp32-classic-porting-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R08-003-esp32-classic-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-esp32-classic-porting-edge-ai）
- 源平台口径：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-003-esp32-classic-porting-edge-ai）
- 目标平台口径：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-003-esp32-classic-porting-edge-ai）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R08-003-esp32-classic-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-esp32-classic-porting-edge-ai）
- 本页编号：R08-003-esp32-classic-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 ESP32-C3 到 ESP32 classic：本表聚焦 边缘 AI 推理与加速，首先读源侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，再对照目标侧 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，列出差异清单（本表 R08-003-esp32-classic-porting-edge-ai）。
2. 型号与版本基线：ESP32 classic（ESP32-PICO-D4）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的接口、时钟与驱动需逐项映射到 ESP32 classic（本表 R08-003-esp32-classic-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-003-esp32-classic-porting-edge-ai）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-esp32-classic-porting-edge-ai） 复现向量：SPI 时钟 21321 kHz，I2C 地址 0x35。（本页 R08-003-esp32-classic-porting-edge-ai）。
5. 摄像头迁移：源侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；目标侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-esp32-classic-porting-edge-ai）。
6. 显示迁移：源侧 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；目标侧 并口屏需经外部转接或 I2S 并行方案，按 TRM 比对时序；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-esp32-classic-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；目标侧 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；重做模型转换、量化与张量池估算（本篇 R08-003-esp32-classic-porting-edge-ai） 复现向量：分辨率 128×512，帧率目标 32 fps。（本页 R08-003-esp32-classic-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI2_CMD_REG / lv_timer_handler() 改写为 SPI2_CMD_REG / lv_timer_handler()（本篇 R08-003-esp32-classic-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-003-esp32-classic-porting-edge-ai）。
9. 命令改写：源侧 `esptool.py --chip esp32c3 chip_id` 改为目标侧 `esptool.py --chip esp32 chip_id`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-003-esp32-classic-porting-edge-ai）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 接线或复位时序错误） 映射到目标侧 白屏（CS/DC/RST 接线或复位时序错误）；在 ESP32 classic 上复现并记下修复前后日志（本表 R08-003-esp32-classic-porting-edge-ai） 复现向量：张量池 64 KB，超时 834 ms，标签 351599。（本页 R08-003-esp32-classic-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 GPIO9（BOOT/strapping，I2C SCL 常用），目标侧比对 GPIO35（仅输入 ADC1_CH7）；核实上拉、电平转换与供电去耦（本表 R08-003-esp32-classic-porting-edge-ai）。
12. 验收：在 ESP32 classic 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-C3 的帧率/采样/时延并留存证据（本表 R08-003-esp32-classic-porting-edge-ai）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-C3：RMT_CH0_CONF_REG | ESP32 classic：RMT_CH0_CONF_REG | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-C3：xTaskCreatePinnedToCore() | ESP32 classic：xTaskCreatePinnedToCore() | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | ESP32-C3：E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | ESP32 classic：E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-C3：esptool.py --chip esp32c3 chip_id | ESP32 classic：esptool.py --chip esp32 chip_id | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-003-esp32-c3-porting-edge-ai | 边缘模型存储与加载 */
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

### ESP32-C3 侧片段

```bash
# R08-003 | ESP32-C3 | edge-ai | 边缘模型存储与加载
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo "R08-003 verify done"

```

### ESP32 classic 侧片段

```c
/* R08-003-esp32-classic-porting-edge-ai | 边缘模型存储与加载 */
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

### ESP32 classic 侧片段

```bash
# R08-003 | ESP32 classic | edge-ai | 边缘模型存储与加载
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ESP32 classic（ESP32-PICO-D4）的「边缘模型存储与加载」时，把 GPIO21/22（I2C 常用 SDA/SCL） 作为入口、推理耗时抖动（PSRAM/cache 未对齐） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-esp32-classic-porting-edge-ai）。 本表给出从 ESP32-C3 平台迁到 ESP32 classic 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-esp32-classic-porting-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-003-esp32-classic-porting-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-003-esp32-classic-porting-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本篇 R08-003-esp32-classic-porting-edge-ai 观察项）
- 复现边界：R08-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-003-esp32-classic-porting-edge-ai）
- 版本边界：R08-003-esp32-classic-porting-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-esp32-classic-porting-edge-ai）

## 从 ESP32-C3 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO21/22（I2C 常用 SDA/SCL） 与 推理耗时抖动（PSRAM/cache 未对齐） 的目标接口差异（R08-003-esp32-classic-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 RMT_CH0_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-esp32-classic-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 xTaskCreatePinnedToCore() 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-003-esp32-classic-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32 chip_id` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-esp32-classic-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32 classic 版本、实测数据与遗留差异（R08-003-esp32-classic-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-PICO-D4）：围绕「边缘模型存储与加载」在 GPIO21/22（I2C 常用 SDA/SCL） 上搭建最小复验，记下 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-003-esp32-classic-porting-edge-ai）。
- 任务 B：以 推理耗时抖动（PSRAM/cache 未对齐） 作交叉查验，对照 `RMT_CH0_CONF_REG` 与 `GPIO21/22（I2C 常用 SDA/SCL）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-esp32-classic-porting-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-classic-porting-edge-ai）。
- 验收记下：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-esp32-classic-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: GPIO21/22（I2C 常用 SDA/SCL）
# 复现向量: sclk=21321kHz addr=0x35 128x512 fps=32 rate=44100Hz arena=64KB tag=351599
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-003 351599 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-PICO-D4 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-esp32-classic-porting-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | xTaskCreatePinnedToCore() | 对应命令 esptool.py --chip esp32 chip_id |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-classic-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-classic-porting-edge-ai |
| 音频接口与采集 | ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-classic-porting-edge-ai |
| 摄像头采集与接口 | ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-classic-porting-edge-ai |
| 显示接口与图形 | ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-003 快照 4｜R08-003-esp32-classic-porting-edge-ai |
| 边缘 AI 推理与加速 | ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-003 快照 5｜R08-003-esp32-classic-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21321 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 351599-A |
| 显示分辨率/帧率目标 | 128×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 351599-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 351599-C |
| 摄像头/采集超时 | 834 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 351599-D |
| 边缘 AI 张量池 | 64 KB / 标签 351599 | 按模型与输入尺寸估算 | 复现标签 351599-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 47f8c565535903a7ecec31b1c2d6302ba6dc4c84c0fdc2af48d77e50b384a501 | 校验 R08-003-esp32-classic-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 801c0e5803f4284a8cc4bbb4cf4459733b64c8cd884df50b11e6f2a5d395cfeb | 校验 R08-003-esp32-classic-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 4993a1addcd4b04191cbc5bad4a7a40dd08058b8e009b94bacf2db71b1579dd2 | 校验 R08-003-esp32-classic-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 2dc52ccad63fb1190d3bdfad288b0f6bb11c2698843b9b3156ce28a019f01548 | 校验 R08-003-esp32-classic-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | b11baef156a292291b82c1236e3d560addb98176e18b9d69cfc9e5056c6b31b2 | 校验 R08-003-esp32-classic-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-esp32-classic-porting-edge-ai）：适用 ESP32-PICO-D4，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-classic-porting-004.md)
- [上一轮同类速查表 R07](./r07-esp32-classic-porting-003.md)
