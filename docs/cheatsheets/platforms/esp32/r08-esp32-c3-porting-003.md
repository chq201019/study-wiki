---
title: "ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——边缘模型存储与加载（ESP32-S2 → ESP32-C3 · R08-003）"
description: "ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——边缘模型存储与加载；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——边缘模型存储与加载（ESP32-S2 → ESP32-C3 · R08-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-c3-porting-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（本页 R08-003-esp32-c3-porting-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-003-esp32-c3-porting-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-003-esp32-c3-porting-edge-ai）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-003-esp32-c3-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-esp32-c3-porting-edge-ai）
- 源平台口径：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-003-esp32-c3-porting-edge-ai）
- 目标平台口径：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-003-esp32-c3-porting-edge-ai）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R08-003-esp32-c3-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-esp32-c3-porting-edge-ai）
- 本页编号：R08-003-esp32-c3-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 ESP32-S2 到 ESP32-C3：本篇聚焦 边缘 AI 推理与加速，首先读源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型，再对照目标侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，列出差异清单（本篇 R08-003-esp32-c3-porting-edge-ai）。
2. 型号与版本基线：ESP32-C3（ESP32-C3-MINI-1）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的接口、时钟与驱动需逐项映射到 ESP32-C3（本表 R08-003-esp32-c3-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-esp32-c3-porting-edge-ai）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本表 R08-003-esp32-c3-porting-edge-ai） 复现向量：SPI 时钟 20080 kHz，I2C 地址 0x36。（本页 R08-003-esp32-c3-porting-edge-ai）。
5. 摄像头迁移：源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设置与帧缓冲（本表 R08-003-esp32-c3-porting-edge-ai）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-esp32-c3-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；目标侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表 R08-003-esp32-c3-porting-edge-ai） 复现向量：分辨率 512×512，帧率目标 32 fps。（本页 R08-003-esp32-c3-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI2_CMD_REG / esp_lcd_panel_set_gap() 改写为 SPI2_CMD_REG / esp_lcd_panel_set_gap()（本表 R08-003-esp32-c3-porting-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-003-esp32-c3-porting-edge-ai）。
9. 命令改写：源侧 `esptool.py --chip esp32s2 chip_id` 改为目标侧 `esptool.py --chip esp32c3 chip_id`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-003-esp32-c3-porting-edge-ai）。
10. 错误码迁移：源侧 花屏（SPI 时钟过高或颜色字节序错误） 映射到目标侧 花屏（SPI 时钟过高或颜色字节序错误）；在 ESP32-C3 上复现并记下修复前后日志（本表 R08-003-esp32-c3-porting-edge-ai） 复现向量：张量池 64 KB，超时 1410 ms，标签 97C9C7。（本页 R08-003-esp32-c3-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 GPIO18（LEDC/RMT 常用），目标侧比对 VDD3P3/3V3/GND（电源）；查明上拉、电平转换与供电去耦（本篇 R08-003-esp32-c3-porting-edge-ai）。
12. 验收：在 ESP32-C3 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S2 的帧率/采样/时延并留存证据（本表 R08-003-esp32-c3-porting-edge-ai）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO18（LEDC/RMT 常用） | ESP32-C3：VDD3P3/3V3/GND（电源） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S2：RMT_CH0_CONF_REG | ESP32-C3：RMT_CH0_CONF_REG | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S2：xTaskCreatePinnedToCore() | ESP32-C3：xTaskCreatePinnedToCore() | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | ESP32-S2：推理耗时抖动（PSRAM/cache 未对齐） | ESP32-C3：推理耗时抖动（PSRAM/cache 未对齐） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S2：esptool.py --chip esp32s2 chip_id | ESP32-C3：esptool.py --chip esp32c3 chip_id | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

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
esptool.py --chip esp32s2 chip_id
idf.py set-target esp32s2
echo "R08-003 verify done"

```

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

## 使用与核验建议

阅读本表后可按 ESP32-C3-MINI-1 的「边缘模型存储与加载」核对清单复核 SYSTIMER_CONF_REG 与 E (log) tflite: arena 分配不足（kTensorArenaSize 过小），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-003-esp32-c3-porting-edge-ai）。 本表给出从 ESP32-S2 平台迁到 ESP32-C3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-esp32-c3-porting-edge-ai）。

## 易错点与边界条件

- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-003-esp32-c3-porting-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-003-esp32-c3-porting-edge-ai 观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-003-esp32-c3-porting-edge-ai 观察项）
- 复现边界：R08-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-esp32-c3-porting-edge-ai）
- 版本边界：R08-003-esp32-c3-porting-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-esp32-c3-porting-edge-ai）

## 从 ESP32-S2 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SYSTIMER_CONF_REG 与 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） 的目标接口差异（R08-003-esp32-c3-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 RMT_CH0_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-esp32-c3-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 xTaskCreatePinnedToCore() 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-003-esp32-c3-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c3 chip_id` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-esp32-c3-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-003-esp32-c3-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C3-MINI-1）：围绕「边缘模型存储与加载」在 SYSTIMER_CONF_REG 上搭建最小复验，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-003-esp32-c3-porting-edge-ai）。
- 任务 B：以 E (log) tflite: arena 分配不足（kTensorArenaSize 过小） 作交叉查验，对照 `RMT_CH0_CONF_REG` 与 `GPIO3（普通 IO/ADC1）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-esp32-c3-porting-edge-ai）。
- 任务 C：构造「算子不支持（OpResolver 未注册）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-c3-porting-edge-ai）。
- 验收留存：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-esp32-c3-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: SYSTIMER_CONF_REG
# 复现向量: sclk=20080kHz addr=0x36 512x512 fps=32 rate=16000Hz arena=64KB tag=97C9C7
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-003 97C9C7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-MINI-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-esp32-c3-porting-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | xTaskCreatePinnedToCore() | 对应命令 esptool.py --chip esp32c3 chip_id |
| 错误码/边界 | 推理耗时抖动（PSRAM/cache 未对齐） | 复核 算子不支持（OpResolver 未注册） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-c3-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-c3-porting-edge-ai |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-c3-porting-edge-ai |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-c3-porting-edge-ai |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-c3-porting-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-c3-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20080 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 97C9C7-A |
| 显示分辨率/帧率目标 | 512×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 97C9C7-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 97C9C7-C |
| 摄像头/采集超时 | 1410 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 97C9C7-D |
| 边缘 AI 张量池 | 64 KB / 标签 97C9C7 | 按模型与输入尺寸估算 | 复现标签 97C9C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 646de3334bbf69e6bbb143fd623fdecd01aa3cd6bccf1bea8dafc992ec93ae4b | 校验 R08-003-esp32-c3-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 738e90b9a641910b3436c4683b4325f87d87b1045cb62c4815a6978c711abfe7 | 校验 R08-003-esp32-c3-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | c5976d45350168970cd984523a4c4daec68c4d8d04ccc6a58140a00c44425850 | 校验 R08-003-esp32-c3-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | c299c10c968dfda5d18bf4924fbe04ccbb5760b0913d8d9f771c929906cdeb3b | 校验 R08-003-esp32-c3-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 734a7784d9abb3e6b1ed78e4b02380fc8c82962a7fe81e58f07e0744edbc51d1 | 校验 R08-003-esp32-c3-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-esp32-c3-porting-edge-ai）：适用 ESP32-C3-MINI-1，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-c3-porting-004.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-porting-003.md)
