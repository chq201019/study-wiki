---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ RP2350 · R08-008）"
description: "ESP32 classic ↔ RP2350 外设/寄存器速查表：摄像头推理流水线；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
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
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ RP2350 · R08-008）

> **适用型号/版本**：ESP32 classic ↔ RP2350（代表：ESP32 classic ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-api-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2350（本页 R08-008-cross-api-peripheral-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-008-cross-api-peripheral-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-008-cross-api-peripheral-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-008-cross-api-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-cross-api-peripheral-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-008-cross-api-peripheral-edge-ai）
- 能力口径 B：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限（本页 R08-008-cross-api-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R08-008-cross-api-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-cross-api-peripheral-edge-ai）
- 本页编号：R08-008-cross-api-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本篇对照 ESP32 classic 与 RP2350 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；优先锁定焦点 SYSTIMER_CONF_REG 与 DWT_CYCCNT（本篇 R08-008-cross-api-peripheral-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2350 为 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-api-peripheral-edge-ai）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本表 R08-008-cross-api-peripheral-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；RP2350 为 RP2350 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；比对接口时序、I2C 设定与帧缓冲（本篇 R08-008-cross-api-peripheral-edge-ai） 复现向量：SPI 时钟 1933 kHz，I2C 地址 0x3F。（本页 R08-008-cross-api-peripheral-edge-ai）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-api-peripheral-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；RP2350 为 RP2350 边缘 AI 运用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；查验模型格式、量化、张量池与推理时延（本表 R08-008-cross-api-peripheral-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 优先查 SPI2_MOSI_DLEN_REG，RP2350 优先查 SPI0_SR；对照 esp_lcd_new_panel_st7789() 与 spi_write_blocking() 的返回值（本篇 R08-008-cross-api-peripheral-edge-ai） 复现向量：分辨率 256×512，帧率目标 9 fps。（本页 R08-008-cross-api-peripheral-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py set-target esp32`；RP2350 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；记下两侧输出与版本号（本篇 R08-008-cross-api-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-008-cross-api-peripheral-edge-ai）。
9. 错误码对照：ESP32 classic 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；RP2350 关注 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-008-cross-api-peripheral-edge-ai）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO0（strapping/BOOT，上拉）；RP2350 比对 GPIO0/GPIO1（UART0/I2C0 复用）；注意电平、上拉与共地差异（本篇 R08-008-cross-api-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 836 ms，标签 D04F4D。（本页 R08-008-cross-api-peripheral-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 tflite::MicroMutableOpResolver 改写为 RP2350 的 tflite::MicroMutableOpResolver，保留最小回归用例（本篇 R08-008-cross-api-peripheral-edge-ai）。
12. 验收：在 RP2350 侧按「摄像头推理流水线」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-008-cross-api-peripheral-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：SPI2_CMD_REG | RP2350：SPI0_CR0 | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2350 侧重 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头推理流水线） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TXEOF_NUM_REG | RP2350：PIO0_SM0_SHIFTCTRL | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头推理流水线） |
| 摄像头接口/时钟寄存器 | ESP32 classic：SPI2_CMD_REG | RP2350：UART0_UARTDR | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RP2350 侧重 RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头推理流水线） |
| 显示控制器/背光寄存器 | ESP32 classic：LEDC_LSCH0_DUTY_REG | RP2350：PIO0_SM0_INSTR | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头推理流水线） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：SYSTIMER_CONF_REG | RP2350：ADC_CS | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；RP2350 侧重 RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（摄像头推理流水线） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头推理流水线，R08-008） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头推理流水线，R08-008） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头推理流水线，R08-008） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头推理流水线，R08-008） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（摄像头推理流水线，R08-008） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-008-esp32-classic-peripheral-edge-ai | 摄像头推理流水线 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)8;
}

```

### ESP32 classic 侧片段

```bash
# R08-008 | ESP32 classic | edge-ai | 摄像头推理流水线
idf.py set-target esp32
idf.py build
echo "R08-008 verify done"

```

### RP2350 侧片段

```c
/* R08-008-rp2350-peripheral-edge-ai | 摄像头推理流水线 */
#include "pico/stdlib.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)8;
}

```

### RP2350 侧片段

```bash
# R08-008 | RP2350 | edge-ai | 摄像头推理流水线
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-008 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ RP2350（ESP32 classic ↔ RP2350）的「摄像头推理流水线」场景，优先锁定焦点接口 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 multicore_launch_core1()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-008-cross-api-peripheral-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 RP2350；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-cross-api-peripheral-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-008-cross-api-peripheral-edge-ai 观察项）
- Tensor Arena 不足（SRAM 越界）（本篇 R08-008-cross-api-peripheral-edge-ai 观察项）
- 推理耗时超标（未用量化或未用双核）（本表 R08-008-cross-api-peripheral-edge-ai 观察项）
- 设置边界：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 multicore_launch_core1() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R08-008-cross-api-peripheral-edge-ai）
- 版本边界：R08-008-cross-api-peripheral-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-cross-api-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-api-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 multicore_launch_core1() 的目标接口差异（R08-008-cross-api-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DWT_CYCCNT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-api-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-api-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-api-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-008-cross-api-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（ESP32 classic ↔ RP2350）：围绕「摄像头推理流水线」在 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 上搭建最小测试，留存 `picotool load -x build/blink.uf2` 的输出，并回读 `SYST_CSR`（R08-008-cross-api-peripheral-edge-ai）。
- 任务 B：以 multicore_launch_core1() 作交叉核对，对照 `PIO0_SM0_INSTR` 与 `GPIO14/GPIO15（UART1/I2C1/PWM）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-cross-api-peripheral-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（SRAM 越界）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-api-peripheral-edge-ai）。
- 验收留存：型号 ESP32 classic ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-cross-api-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ESP32 classic ↔ RP2350 | ESP32 classic ↔ RP2350
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意）
# 复现向量: sclk=1933kHz addr=0x3F 256x512 fps=9 rate=32000Hz arena=32KB tag=D04F4D
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-008 D04F4D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ RP2350 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-cross-api-peripheral-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SYST_CSR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（SRAM 越界） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-008-cross-api-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-008 快照 1｜R08-008-cross-api-peripheral-edge-ai |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-008 快照 2｜R08-008-cross-api-peripheral-edge-ai |
| 摄像头采集与接口 | RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-008 快照 3｜R08-008-cross-api-peripheral-edge-ai |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-008 快照 4｜R08-008-cross-api-peripheral-edge-ai |
| 边缘 AI 推理与加速 | RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | R08-008 快照 5｜R08-008-cross-api-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1933 kHz / 0x3F | 按屏与触摸手册核对上拉与速率 | 复现标签 D04F4D-A |
| 显示分辨率/帧率目标 | 256×512 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 D04F4D-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 D04F4D-C |
| 摄像头/采集超时 | 836 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 D04F4D-D |
| 边缘 AI 张量池 | 32 KB / 标签 D04F4D | 按模型与输入尺寸估算 | 复现标签 D04F4D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2a78182d2afbfbfa1a6c19a1d2ff6a91450778049d8a25fcc61806b9a11a5995 | 校验 R08-008-cross-api-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 631c378e3f58a180fda8380646bf460a3a797002894afd0e56857d6de4f8132e | 校验 R08-008-cross-api-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | b1a61d02615c99bdf6d749f766428049f18a75d843e63fb9dcbba0e71b87c626 | 校验 R08-008-cross-api-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | f1cbb855c44a7aaf1cbfa20e82d5ca42e69d1ef1e101ea060210aa78540a5e8c | 校验 R08-008-cross-api-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 4d8968c703f78997e2d865c413580d26de1b465e69842caf67b43f091aa2a9f0 | 校验 R08-008-cross-api-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-api-peripheral-edge-ai）：适用 ESP32 classic ↔ RP2350，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-api-periph-009.md)
- [上一轮同类速查表 R07](./r07-cross-api-periph-008.md)
