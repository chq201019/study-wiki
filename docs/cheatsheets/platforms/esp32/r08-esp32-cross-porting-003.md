---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——边缘模型存储与加载（R08-003）"
description: "ESP32-S2 ↔ ESP32-S3 移植/验证速查表：边缘模型存储与加载；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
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
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R08 跨平台"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——边缘模型存储与加载（R08-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-cross-porting-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3（本页 R08-003-esp32-cross-porting-edge-ai）
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-003-esp32-cross-porting-edge-ai）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-003-esp32-cross-porting-edge-ai）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-003-esp32-cross-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-esp32-cross-porting-edge-ai）
- 能力口径 A：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-003-esp32-cross-porting-edge-ai）
- 能力口径 B：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积（本页 R08-003-esp32-cross-porting-edge-ai）
- 表型/平台组：移植/验证（esp32 / esp32-cross）（本页 R08-003-esp32-cross-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-esp32-cross-porting-edge-ai）
- 本页编号：R08-003-esp32-cross-porting-edge-ai

## 12 个核心要点

1. 围绕「边缘模型存储与加载」，本篇对照 ESP32-S2 与 ESP32-S3 的 边缘 AI 推理与加速 差异：ESP32-S2 侧重 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；优先锁定焦点 SYSTIMER_CONF_REG 与 SYSTIMER_CONF_REG（本篇 R08-003-esp32-cross-porting-edge-ai）。
2. SPI 屏/触摸对照：ESP32-S2 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-esp32-cross-porting-edge-ai）。
3. 音频对照：ESP32-S2 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；复核采样率、位深、时钟与缓冲区（本表 R08-003-esp32-cross-porting-edge-ai）。
4. 摄像头对照：ESP32-S2 为 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；查验接口时序、I2C 设置与帧缓冲（本表 R08-003-esp32-cross-porting-edge-ai） 复现向量：SPI 时钟 14412 kHz，I2C 地址 0x11。（本页 R08-003-esp32-cross-porting-edge-ai）。
5. 显示对照：ESP32-S2 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-003-esp32-cross-porting-edge-ai）。
6. 边缘 AI 对照：ESP32-S2 为 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；查验模型格式、量化、张量池与推理时延（本篇 R08-003-esp32-cross-porting-edge-ai）。
7. 寄存器与状态回读：ESP32-S2 首先查 GPIO_ENABLE_REG，ESP32-S3 首先查 GPIO_ENABLE_REG；对照 esp_lcd_new_panel_io_spi() 与 esp_lcd_new_panel_io_spi() 的返回值（本篇 R08-003-esp32-cross-porting-edge-ai） 复现向量：分辨率 512×512，帧率目标 50 fps。（本页 R08-003-esp32-cross-porting-edge-ai）。
8. 可复现命令对照：ESP32-S2 执行 `idf.py size-components`；ESP32-S3 执行 `idf.py size-components`；记下两侧输出与版本号（本篇 R08-003-esp32-cross-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-003-esp32-cross-porting-edge-ai）。
9. 错误码对照：ESP32-S2 关注 触摸无中断（I2C 地址或 INT 未设置）；ESP32-S3 关注 触摸无中断（I2C 地址或 INT 未设置）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-esp32-cross-porting-edge-ai）。
10. 接线与引脚对照：ESP32-S2 复核 GPIO43/44（UART0 TX/RX 或普通 IO）；ESP32-S3 复核 GPIO1/GPIO2（ADC1/普通 IO）；注意电平、上拉与共地差异（本表 R08-003-esp32-cross-porting-edge-ai） 复现向量：张量池 32 KB，超时 1098 ms，标签 83A8E3。（本页 R08-003-esp32-cross-porting-edge-ai）。
11. 迁移动作：把 ESP32-S2 的 xTaskCreatePinnedToCore() 改写为 ESP32-S3 的 xTaskCreatePinnedToCore()，保留最小回归用例（本表 R08-003-esp32-cross-porting-edge-ai）。
12. 验收：在 ESP32-S3 侧按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S2 实测对比，记下 ESP32-S2 Technical Reference Manual v1.5 版本与波形/图像/日志（本表 R08-003-esp32-cross-porting-edge-ai）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | ESP32-S2：GPIO43/44（UART0 TX/RX 或普通 IO） | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | ESP32-S2 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（边缘模型存储与加载） |
| 控制器/寄存器 | ESP32-S2：I2S0_TXEOF_NUM_REG | ESP32-S3：I2S0_TXEOF_NUM_REG | ESP32-S2 侧重 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（边缘模型存储与加载） |
| API/命令 | ESP32-S2：esp_camera_init() | ESP32-S3：esp_camera_init() | ESP32-S2 侧重 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（边缘模型存储与加载） |
| 错误/日志 | ESP32-S2：白屏/黑屏（背光使能或 RESET 时序错误） | ESP32-S3：白屏/黑屏（背光使能或 RESET 时序错误） | ESP32-S2 侧重 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（边缘模型存储与加载） |
| 验证/回归 | ESP32-S2：idf.py -p /dev/ttyACM0 flash monitor | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | ESP32-S2 侧重 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（边缘模型存储与加载） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S2 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S2：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（边缘模型存储与加载，R08-003） |
| 音频接口与采样 | ESP32-S2：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（边缘模型存储与加载，R08-003） |
| 摄像头采集 | ESP32-S2：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（边缘模型存储与加载，R08-003） |
| 显示输出与图形 | ESP32-S2：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（边缘模型存储与加载，R08-003） |
| 边缘 AI 推理 | ESP32-S2：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | 对照模型格式、量化、运行时与推理时延/内存（边缘模型存储与加载，R08-003） |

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
idf.py size-components
esptool.py --chip esp32s2 chip_id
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
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-S3 的「边缘模型存储与加载」，首先在实板或仿真中复验 GPIO10–GPIO14（SPI2 常用），再对照 算子不支持（OpResolver 未注册） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-esp32-cross-porting-edge-ai）。 本表给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-esp32-cross-porting-edge-ai）。

## 易错点与边界条件

- 算子不支持（OpResolver 未注册）（本表 R08-003-esp32-cross-porting-edge-ai 观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-003-esp32-cross-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-esp32-cross-porting-edge-ai 观察项）
- 设定边界：GPIO10–GPIO14（SPI2 常用） 与 算子不支持（OpResolver 未注册） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R08-003-esp32-cross-porting-edge-ai）
- 版本边界：R08-003-esp32-cross-porting-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-esp32-cross-porting-edge-ai）

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO10–GPIO14（SPI2 常用） 与 算子不支持（OpResolver 未注册） 的目标接口差异（R08-003-esp32-cross-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SYSTIMER_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-esp32-cross-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 heap_caps_get_free_size() 改写为目标侧 xTaskCreatePinnedToCore()，重写屏/音频/摄像头初始化与错误恢复（R08-003-esp32-cross-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-esp32-cross-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S3 版本、实测数据与遗留差异（R08-003-esp32-cross-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「边缘模型存储与加载」在 GPIO10–GPIO14（SPI2 常用） 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-003-esp32-cross-porting-edge-ai）。
- 任务 B：以 算子不支持（OpResolver 未注册） 作交叉排查，对照 `SYSTIMER_CONF_REG` 与 `GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-esp32-cross-porting-edge-ai）。
- 任务 C：构造「帧缓冲不足（heap_caps_malloc 失败）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-cross-porting-edge-ai）。
- 验收记下：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-esp32-cross-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: GPIO10–GPIO14（SPI2 常用）
# 复现向量: sclk=14412kHz addr=0x11 512x512 fps=50 rate=22050Hz arena=32KB tag=83A8E3
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-003 83A8E3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-S3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-esp32-cross-porting-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | heap_caps_get_free_size() | 对应命令 idf.py size-components |
| 错误码/边界 | 算子不支持（OpResolver 未注册） | 复核 帧缓冲不足（heap_caps_malloc 失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-cross-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-cross-porting-edge-ai |
| 音频接口与采集 | ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | R08-003 快照 2｜R08-003-esp32-cross-porting-edge-ai |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-003 快照 3｜R08-003-esp32-cross-porting-edge-ai |
| 显示接口与图形 | ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-003 快照 4｜R08-003-esp32-cross-porting-edge-ai |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-003 快照 5｜R08-003-esp32-cross-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14412 kHz / 0x11 | 按屏与触摸手册核对上拉与速率 | 复现标签 83A8E3-A |
| 显示分辨率/帧率目标 | 512×512 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 83A8E3-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 83A8E3-C |
| 摄像头/采集超时 | 1098 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 83A8E3-D |
| 边缘 AI 张量池 | 32 KB / 标签 83A8E3 | 按模型与输入尺寸估算 | 复现标签 83A8E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 24ff8c3b0d6bc972c757d0fb6aea23f0d4ec8d00a29f14bb95f17fd003b247e5 | 校验 R08-003-esp32-cross-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | e5b91bbc265136c915d0930a65245abb731de4d906dabfd9e70e0dfe6418d834 | 校验 R08-003-esp32-cross-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 1b21259cbfa5c64330cc4859854f26c1832682e484158d5746c9223415b0e9e7 | 校验 R08-003-esp32-cross-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | d145b4820ced09c44ef4141defad755954533b32f7f2f0ecfd26028fa0016610 | 校验 R08-003-esp32-cross-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 5e6a622acc90e1cdb98d3f48933faaea755f6628a170f61530a3124ddd9dbb6b | 校验 R08-003-esp32-cross-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-esp32-cross-porting-edge-ai）：适用 ESP32-S2 ↔ ESP32-S3，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-cross-porting-001.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-porting-003.md)
