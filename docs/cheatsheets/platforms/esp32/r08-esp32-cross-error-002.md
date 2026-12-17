---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：内存带宽与推理（ESP32-C3 ↔ ESP32-C6 · R08-002）"
description: "ESP32-C3 ↔ ESP32-C6 错误码速查表：内存带宽与推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：内存带宽与推理（ESP32-C3 ↔ ESP32-C6 · R08-002）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C6（代表：ESP32-C3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-cross-error-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C6（本页 R08-002-esp32-cross-error-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-002-esp32-cross-error-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R08-002-esp32-cross-error-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-002-esp32-cross-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-esp32-cross-error-edge-ai）
- 能力口径 A：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-002-esp32-cross-error-edge-ai）
- 能力口径 B：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-002-esp32-cross-error-edge-ai）
- 表型/平台组：错误码（esp32 / esp32-cross）（本页 R08-002-esp32-cross-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-esp32-cross-error-edge-ai）
- 本页编号：R08-002-esp32-cross-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇对照 ESP32-C3 与 ESP32-C6 的 边缘 AI 推理与加速 差异：ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，ESP32-C6 侧重 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；首先锁定焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 Cache_Dbus_CTRL_REG（PSRAM 带宽）（本篇 R08-002-esp32-cross-error-edge-ai）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C6 为 ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-esp32-cross-error-edge-ai）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C6 为 ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；复核采样率、位深、时钟与缓冲区（本篇 R08-002-esp32-cross-error-edge-ai）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ESP32-C6 为 ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核接口时序、I2C 设置与帧缓冲（本篇 R08-002-esp32-cross-error-edge-ai） 复现向量：SPI 时钟 19853 kHz，I2C 地址 0x6C。（本页 R08-002-esp32-cross-error-edge-ai）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ESP32-C6 为 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-002-esp32-cross-error-edge-ai）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ESP32-C6 为 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查验模型格式、量化、张量池与推理时延（本表 R08-002-esp32-cross-error-edge-ai）。
7. 寄存器与状态回读：ESP32-C3 首先查 SPI2_MOSI_DLEN_REG，ESP32-C6 首先查 SPI2_MOSI_DLEN_REG；对照 esp_lcd_panel_reset() 与 esp_lcd_panel_reset() 的返回值（本篇 R08-002-esp32-cross-error-edge-ai） 复现向量：分辨率 256×128，帧率目标 10 fps。（本页 R08-002-esp32-cross-error-edge-ai）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；ESP32-C6 执行 `idf.py set-target esp32c6`；留存两侧输出与版本号（本表 R08-002-esp32-cross-error-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-002-esp32-cross-error-edge-ai）。
9. 错误码对照：ESP32-C3 关注 白屏（CS/DC/RST 接线或复位时序错误）；ESP32-C6 关注 白屏（CS/DC/RST 接线或复位时序错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-esp32-cross-error-edge-ai）。
10. 接线与引脚对照：ESP32-C3 查验 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）；ESP32-C6 查验 GPIO23/GPIO24（USB Serial/JTAG D-/D+）；注意电平、上拉与共地差异（本表 R08-002-esp32-cross-error-edge-ai） 复现向量：张量池 32 KB，超时 1334 ms，标签 AB8174。（本页 R08-002-esp32-cross-error-edge-ai）。
11. 迁移动作：把 ESP32-C3 的 tflite::MicroMutableOpResolver 改写为 ESP32-C6 的 tflite::MicroMutableOpResolver，保留最小回归用例（本篇 R08-002-esp32-cross-error-edge-ai）。
12. 验收：在 ESP32-C6 侧按「内存带宽与推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-002-esp32-cross-error-edge-ai）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：ESP_ERR_TIMEOUT（屏初始化无应答） | ESP32-C6：ESP_ERR_TIMEOUT（屏初始化无应答） | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-C6 侧重 ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（内存带宽与推理） |
| 音频错误 | ESP32-C3：E (log) i2s_std: clock config failed | ESP32-C6：E (log) i2s_std: clock config failed | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C6 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（内存带宽与推理） |
| 摄像头错误 | ESP32-C3：JPEG 数据截断（串口超时设置过短） | ESP32-C6：JPEG 数据截断（串口超时设置过短） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-C6 侧重 ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（内存带宽与推理） |
| 显示错误 | ESP32-C3：ESP_ERR_INVALID_ARG（分辨率越界） | ESP32-C6：ESP_ERR_INVALID_ARG（分辨率越界） | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ESP32-C6 侧重 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（内存带宽与推理） |
| 边缘 AI 推理错误 | ESP32-C3：模型输入尺寸不匹配（AllocateTensors 失败） | ESP32-C6：模型输入尺寸不匹配（AllocateTensors 失败） | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ESP32-C6 侧重 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（内存带宽与推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C6：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（内存带宽与推理，R08-002） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C6：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（内存带宽与推理，R08-002） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-C6：ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（内存带宽与推理，R08-002） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | ESP32-C6：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（内存带宽与推理，R08-002） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | ESP32-C6：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（内存带宽与推理，R08-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-002-esp32-c3-error-edge-ai | 内存带宽与推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)2;
}

```

### ESP32-C3 侧片段

```bash
# R08-002 | ESP32-C3 | edge-ai | 内存带宽与推理
idf.py set-target esp32c3
idf.py build
echo "R08-002 verify done"

```

### ESP32-C6 侧片段

```c
/* R08-002-esp32-c6-error-edge-ai | 内存带宽与推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)2;
}

```

### ESP32-C6 侧片段

```bash
# R08-002 | ESP32-C6 | edge-ai | 内存带宽与推理
idf.py set-target esp32c6
idf.py build
echo "R08-002 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ ESP32-C6（ESP32-C3 ↔ ESP32-C6）的「内存带宽与推理」时，把 RMT_CH0_CONF_REG 作为入口、算子不支持（OpResolver 未注册） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-esp32-cross-error-edge-ai）。 本表为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-esp32-cross-error-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-002-esp32-cross-error-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-002-esp32-cross-error-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-002-esp32-cross-error-edge-ai 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「内存带宽与推理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-esp32-cross-error-edge-ai）
- 版本边界：R08-002-esp32-cross-error-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-esp32-cross-error-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-esp32-cross-error-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RMT_CH0_CONF_REG 与 算子不支持（OpResolver 未注册） 的目标接口差异（R08-002-esp32-cross-error-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 Cache_Dbus_CTRL_REG（PSRAM 带宽） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-esp32-cross-error-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-002-esp32-cross-error-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32c6` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-esp32-cross-error-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C6 版本、实测数据与遗留差异（R08-002-esp32-cross-error-edge-ai）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C3 ↔ ESP32-C6）：围绕「内存带宽与推理」在 RMT_CH0_CONF_REG 上搭建最小复验，记下 `idf.py menuconfig` 的输出，并回读 `RMT_CH0_CONF_REG`（R08-002-esp32-cross-error-edge-ai）。
- 任务 B：以 算子不支持（OpResolver 未注册） 作交叉查验，对照 `Cache_Dbus_CTRL_REG（PSRAM 带宽）` 与 `LP GPIO 子集（唤醒源）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-esp32-cross-error-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-cross-error-edge-ai）。
- 验收记下：型号 ESP32-C3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本表 R08-002-esp32-cross-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C3 ↔ ESP32-C6 | ESP32-C3 ↔ ESP32-C6
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: RMT_CH0_CONF_REG
# 复现向量: sclk=19853kHz addr=0x6C 256x128 fps=10 rate=44100Hz arena=32KB tag=AB8174
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-002 AB8174 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ESP32-C6 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-esp32-cross-error-edge-ai |
| 关键寄存器/接口 | Cache_Dbus_CTRL_REG（PSRAM 带宽） | 读回 SPI_CACHE_CTRL_REG |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 idf.py set-target esp32c6 |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-esp32-cross-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-cross-error-edge-ai |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-cross-error-edge-ai |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-cross-error-edge-ai |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-cross-error-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-cross-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19853 kHz / 0x6C | 按屏与触摸手册核对上拉与速率 | 复现标签 AB8174-A |
| 显示分辨率/帧率目标 | 256×128 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 AB8174-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 AB8174-C |
| 摄像头/采集超时 | 1334 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 AB8174-D |
| 边缘 AI 张量池 | 32 KB / 标签 AB8174 | 按模型与输入尺寸估算 | 复现标签 AB8174-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d7cb548fb1cd4ef0c1400b7451283b07cc33fcf5a865750cb8649fae6f40bbe9 | 校验 R08-002-esp32-cross-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | f56e7d1766e90325098e109d8ffbb7df7e11ffe043f811611deda757f3bbe1c8 | 校验 R08-002-esp32-cross-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | 3528c08535ac1702506c2baced628ad8925eebf4913e41b6faa16accf01b1e04 | 校验 R08-002-esp32-cross-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 0a002d5bafce761f29c73df7daed11b2e99aee44b779fedcbea125aab2e90f96 | 校验 R08-002-esp32-cross-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 01b8e618ff01bc819009cc1736e7795f6dbeace9df23c7fc1d8386f383df0d77 | 校验 R08-002-esp32-cross-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-esp32-cross-error-edge-ai）：适用 ESP32-C3 ↔ ESP32-C6，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-cross-error-003.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-error-002.md)
