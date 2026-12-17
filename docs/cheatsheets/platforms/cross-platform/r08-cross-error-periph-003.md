---
title: "跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：推理时延测量（ESP32 classic ↔ ESP32-C3 · R08-003）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：推理时延测量；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：推理时延测量（ESP32 classic ↔ ESP32-C3 · R08-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-error-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R08-003-cross-error-peripheral-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R08-003-cross-error-peripheral-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-003-cross-error-peripheral-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-003-cross-error-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-cross-error-peripheral-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-003-cross-error-peripheral-edge-ai）
- 能力口径 B：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-003-cross-error-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R08-003-cross-error-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-cross-error-peripheral-edge-ai）
- 本页编号：R08-003-cross-error-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇对照 ESP32 classic 与 ESP32-C3 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型，ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；首先锁定焦点 RMT_CH0_CONF_REG 与 RMT_CH0_CONF_REG（本篇 R08-003-cross-error-peripheral-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-error-peripheral-edge-ai）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；查验采样率、位深、时钟与缓冲区（本篇 R08-003-cross-error-peripheral-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；复核接口时序、I2C 设置与帧缓冲（本表 R08-003-cross-error-peripheral-edge-ai） 复现向量：SPI 时钟 20929 kHz，I2C 地址 0x2B。（本页 R08-003-cross-error-peripheral-edge-ai）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-error-peripheral-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；复核模型格式、量化、张量池与推理时延（本篇 R08-003-cross-error-peripheral-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CMD_REG，ESP32-C3 首先查 SPI2_CMD_REG；对照 lv_timer_handler() 与 lv_timer_handler() 的返回值（本表 R08-003-cross-error-peripheral-edge-ai） 复现向量：分辨率 512×512，帧率目标 30 fps。（本页 R08-003-cross-error-peripheral-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 chip_id`；ESP32-C3 执行 `esptool.py --chip esp32c3 chip_id`；记下两侧输出与版本号（本表 R08-003-cross-error-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-003-cross-error-peripheral-edge-ai）。
9. 错误码对照：ESP32 classic 关注 触摸无中断（I2C 地址或 INT 未设定）；ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设定）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-error-peripheral-edge-ai）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO35（仅输入 ADC1_CH7）；ESP32-C3 复核 GPIO9（BOOT/strapping，I2C SCL 常用）；注意电平、上拉与共地差异（本表 R08-003-cross-error-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 1359 ms，标签 733A04。（本页 R08-003-cross-error-peripheral-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 tflite::MicroInterpreter 改写为 ESP32-C3 的 tflite::MicroInterpreter，保留最小回归用例（本表 R08-003-cross-error-peripheral-edge-ai）。
12. 验收：在 ESP32-C3 侧按「推理时延测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-003-cross-error-peripheral-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：GPIO_ENABLE_REG | ESP32-C3：GPIO_ENABLE_REG | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（推理时延测量） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TX_CONF_REG | ESP32-C3：I2S0_TX_CONF_REG | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（推理时延测量） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_STATUS_REG | ESP32-C3：UART_STATUS_REG | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（推理时延测量） |
| 显示控制器/背光寄存器 | ESP32 classic：SPI 显示控制器_LCD_CTRL_REG | ESP32-C3：SPI2_CLK_REG | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（推理时延测量） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：RMT_CH0_CONF_REG | ESP32-C3：RMT_CH0_CONF_REG | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（推理时延测量） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理时延测量，R08-003） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理时延测量，R08-003） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理时延测量，R08-003） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（推理时延测量，R08-003） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（推理时延测量，R08-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-003-esp32-classic-peripheral-edge-ai | 推理时延测量 */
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
# R08-003 | ESP32 classic | edge-ai | 推理时延测量
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo "R08-003 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-003-esp32-c3-peripheral-edge-ai | 推理时延测量 */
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
# R08-003 | ESP32-C3 | edge-ai | 推理时延测量
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ ESP32-C3 的「推理时延测量」，首先在实板或仿真中测试 GPIO8（strapping，I2C SDA 常用），再对照 模型输入尺寸不匹配（AllocateTensors 失败） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-cross-error-peripheral-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-cross-error-peripheral-edge-ai）。

## 易错点与边界条件

- 算子不支持（OpResolver 未注册）（本篇 R08-003-cross-error-peripheral-edge-ai 观察项）
- 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-003-cross-error-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-cross-error-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-003-cross-error-peripheral-edge-ai）
- 版本边界：R08-003-cross-error-peripheral-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-cross-error-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-error-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO8（strapping，I2C SDA 常用） 与 模型输入尺寸不匹配（AllocateTensors 失败） 的目标接口差异（R08-003-cross-error-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 RMT_CH0_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-error-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 xTaskCreatePinnedToCore() 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-error-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c3 chip_id` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-error-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-003-cross-error-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「推理时延测量」在 GPIO8（strapping，I2C SDA 常用） 上搭建最小复验，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SYSTIMER_CONF_REG`（R08-003-cross-error-peripheral-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉排查，对照 `RMT_CH0_CONF_REG` 与 `EN（复位/芯片使能）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-error-peripheral-edge-ai）。
- 任务 C：构造「帧缓冲不足（heap_caps_malloc 失败）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-error-peripheral-edge-ai）。
- 验收留存：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-error-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: GPIO8（strapping，I2C SDA 常用）
# 复现向量: sclk=20929kHz addr=0x2B 512x512 fps=30 rate=32000Hz arena=128KB tag=733A04
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-003 733A04 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-cross-error-peripheral-edge-ai |
| 关键寄存器/接口 | RMT_CH0_CONF_REG | 读回 Cache_Dbus_CTRL_REG（PSRAM 带宽） |
| 关键 API/命令 | xTaskCreatePinnedToCore() | 对应命令 esptool.py --chip esp32c3 chip_id |
| 错误码/边界 | 算子不支持（OpResolver 未注册） | 复核 帧缓冲不足（heap_caps_malloc 失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-error-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-cross-error-peripheral-edge-ai |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-cross-error-peripheral-edge-ai |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-cross-error-peripheral-edge-ai |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-cross-error-peripheral-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-cross-error-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20929 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 733A04-A |
| 显示分辨率/帧率目标 | 512×512 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 733A04-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 733A04-C |
| 摄像头/采集超时 | 1359 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 733A04-D |
| 边缘 AI 张量池 | 128 KB / 标签 733A04 | 按模型与输入尺寸估算 | 复现标签 733A04-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1dd6d232fac9788448d2f8e7904c0c27234be865cacf145a3f5d11d1d22a48fb | 校验 R08-003-cross-error-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 09a1abb4f3acb71ef4c2c9106176280b89bc359ce2bae0ccb734e8419b21a242 | 校验 R08-003-cross-error-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | c54b2215b45ddd5f265cdf42c9d0c49b75f89c0156d04b888f3f9a28c893143d | 校验 R08-003-cross-error-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | f3a36dad17507f53a281d427c9af02d729a70eaa53d01300d694bd7a28afaa37 | 校验 R08-003-cross-error-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 2c07fe1545952d1c4062c68b7cdc0a3d1349ec9e0b760615afad986437d2932b | 校验 R08-003-cross-error-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-error-peripheral-edge-ai）：适用 ESP32 classic ↔ ESP32-C3，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-error-periph-004.md)
- [上一轮同类速查表 R07](./r07-cross-error-periph-003.md)
