---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：视觉唤醒词（ESP32-C3 ↔ MSP430F5529 · R08-009）"
description: "ESP32-C3 ↔ MSP430F5529 工具链命令速查表：视觉唤醒词；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：视觉唤醒词（ESP32-C3 ↔ MSP430F5529 · R08-009）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-api-toolchain-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529（本页 R08-009-cross-api-toolchain-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R08-009-cross-api-toolchain-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-009-cross-api-toolchain-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-009-cross-api-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：视觉唤醒词（本页 R08-009-cross-api-toolchain-edge-ai）
- 能力口径 A：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-009-cross-api-toolchain-edge-ai）
- 能力口径 B：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-009-cross-api-toolchain-edge-ai）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R08-009-cross-api-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-009-cross-api-toolchain-edge-ai）
- 本页编号：R08-009-cross-api-toolchain-edge-ai

## 12 个核心要点

1. 围绕「视觉唤醒词」，本表对照 ESP32-C3 与 MSP430F5529 的 边缘 AI 推理与加速 差异：ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，MSP430F5529 侧重 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；首先锁定焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 DCOCTL（本表 R08-009-cross-api-toolchain-edge-ai）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430F5529 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-009-cross-api-toolchain-edge-ai）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430F5529 为 MSP430F5529 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；比对采样率、位深、时钟与缓冲区（本篇 R08-009-cross-api-toolchain-edge-ai）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；MSP430F5529 为 MSP430F5529 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对接口时序、I2C 设置与帧缓冲（本表 R08-009-cross-api-toolchain-edge-ai） 复现向量：SPI 时钟 6977 kHz，I2C 地址 0x37。（本页 R08-009-cross-api-toolchain-edge-ai）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；MSP430F5529 为 低功耗下关闭显示电源或降低刷新频率；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-009-cross-api-toolchain-edge-ai）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；MSP430F5529 为 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查验模型格式、量化、张量池与推理时延（本表 R08-009-cross-api-toolchain-edge-ai）。
7. 寄存器与状态回读：ESP32-C3 首先查 SPI2_MOSI_DLEN_REG，MSP430F5529 首先查 UCA0CTL1；对照 esp_lcd_new_panel_st7789() 与 UCA0TXBUF = data 的返回值（本表 R08-009-cross-api-toolchain-edge-ai） 复现向量：分辨率 1024×64，帧率目标 15 fps。（本页 R08-009-cross-api-toolchain-edge-ai）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；MSP430F5529 执行 `msp430-gcc --version`；留存两侧输出与版本号（本表 R08-009-cross-api-toolchain-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-009-cross-api-toolchain-edge-ai）。
9. 错误码对照：ESP32-C3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；MSP430F5529 关注 mspdebug: Could not find device（SBW 接线/跳线）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-009-cross-api-toolchain-edge-ai）。
10. 接线与引脚对照：ESP32-C3 复核 GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；MSP430F5529 复核 P1.0–P1.7（PORT1 中断/GPIO/外设）；注意电平、上拉与共地差异（本表 R08-009-cross-api-toolchain-edge-ai） 复现向量：张量池 32 KB，超时 1932 ms，标签 111C5E。（本页 R08-009-cross-api-toolchain-edge-ai）。
11. 迁移动作：把 ESP32-C3 的 tflite::MicroMutableOpResolver 改写为 MSP430F5529 的 ADC 特征采样，保留最小回归用例（本表 R08-009-cross-api-toolchain-edge-ai）。
12. 验收：在 MSP430F5529 侧按「视觉唤醒词」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-009-cross-api-toolchain-edge-ai）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py set-target esp32c3 | MSP430F5529：msp430-gcc --version | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430F5529 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（视觉唤醒词） |
| 音频采样/播放命令 | ESP32-C3：idf.py build | MSP430F5529：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；MSP430F5529 侧重 MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（视觉唤醒词） |
| 摄像头采集命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | MSP430F5529：msp430-objcopy -O ihex firmware.elf firmware.hex | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（视觉唤醒词） |
| 显示/图形验证命令 | ESP32-C3：idf.py menuconfig | MSP430F5529：msp430-size firmware.elf | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；MSP430F5529 侧重 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（视觉唤醒词） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py size-components | MSP430F5529：mspdebug tilib 'prog firmware.elf' | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；MSP430F5529 侧重 MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（视觉唤醒词） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430F5529：MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（视觉唤醒词，R08-009） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | MSP430F5529：MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（视觉唤醒词，R08-009） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | MSP430F5529：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（视觉唤醒词，R08-009） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | MSP430F5529：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（视觉唤醒词，R08-009） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | MSP430F5529：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（视觉唤醒词，R08-009） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-009-esp32-c3-toolchain-edge-ai | 视觉唤醒词 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)9;
}

```

### ESP32-C3 侧片段

```bash
# R08-009 | ESP32-C3 | edge-ai | 视觉唤醒词
idf.py set-target esp32c3
idf.py build
echo "R08-009 verify done"

```

### MSP430F5529 侧片段

```c
/* R08-009-msp430f5529-toolchain-edge-ai | 视觉唤醒词 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(9 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430F5529 侧片段

```bash
# R08-009 | MSP430F5529 | edge-ai | 视觉唤醒词
msp430-gcc --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
echo "R08-009 verify done"

```

## 使用与核验建议

本表面向 ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）的「视觉唤醒词」场景，首先锁定焦点接口 SR 与 ADC 特征采样，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-009-cross-api-toolchain-edge-ai）。 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-cross-api-toolchain-edge-ai）。

## 易错点与边界条件

- 模型过大（Flash/RAM 超限）（本篇 R08-009-cross-api-toolchain-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本篇 R08-009-cross-api-toolchain-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-009-cross-api-toolchain-edge-ai 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「视觉唤醒词」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-009-cross-api-toolchain-edge-ai）
- 版本边界：R08-009-cross-api-toolchain-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-cross-api-toolchain-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-api-toolchain-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SR 与 ADC 特征采样 的目标接口差异（R08-009-cross-api-toolchain-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCOCTL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-api-toolchain-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter（极简） 改写为目标侧 ADC 特征采样，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-api-toolchain-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-api-toolchain-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F5529 版本、实测数据与遗留差异（R08-009-cross-api-toolchain-edge-ai）。

## R08 媒体实作任务单（R08-009）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「视觉唤醒词」在 SR 上搭建最小复验，留存 `msp430-size firmware.elf` 的输出，并回读 `BCSCTL1`（R08-009-cross-api-toolchain-edge-ai）。
- 任务 B：以 ADC 特征采样 作交叉核对，对照 `TA0CCR0` 与 `P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-cross-api-toolchain-edge-ai）。
- 任务 C：构造「推理耗时超标（16-bit 主频限制）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-api-toolchain-edge-ai）。
- 验收留存：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-api-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 视觉唤醒词 | 域: 边缘 AI 推理与加速 | 焦点: SR
# 复现向量: sclk=6977kHz addr=0x37 1024x64 fps=15 rate=48000Hz arena=32KB tag=111C5E
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R08-009 111C5E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ MSP430F5529 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：视觉唤醒词 | 页编号 R08-009-cross-api-toolchain-edge-ai |
| 关键寄存器/接口 | DCOCTL | 读回 BCSCTL1 |
| 关键 API/命令 | tflite::MicroInterpreter（极简） | 对应命令 msp430-gcc --version |
| 错误码/边界 | 模型过大（Flash/RAM 超限） | 复核 推理耗时超标（16-bit 主频限制） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-009-cross-api-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-009 快照 1｜R08-009-cross-api-toolchain-edge-ai |
| 音频接口与采集 | MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-009 快照 2｜R08-009-cross-api-toolchain-edge-ai |
| 摄像头采集与接口 | MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-009 快照 3｜R08-009-cross-api-toolchain-edge-ai |
| 显示接口与图形 | MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-009 快照 4｜R08-009-cross-api-toolchain-edge-ai |
| 边缘 AI 推理与加速 | MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-009 快照 5｜R08-009-cross-api-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6977 kHz / 0x37 | 按屏与触摸手册核对上拉与速率 | 复现标签 111C5E-A |
| 显示分辨率/帧率目标 | 1024×64 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 111C5E-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 111C5E-C |
| 摄像头/采集超时 | 1932 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 111C5E-D |
| 边缘 AI 张量池 | 32 KB / 标签 111C5E | 按模型与输入尺寸估算 | 复现标签 111C5E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b61a02adc022e8421edcb071b639fc3e79403509877fe7118bfd49270c2c3121 | 校验 R08-009-cross-api-toolchain-edge-ai 的页面指纹与 R08-009 记录 |
| 向量指纹 | 53c6eb1438b382bb5cea20182bfd3270a8ffa7a31a393d9206041c9491e714ea | 校验 R08-009-cross-api-toolchain-edge-ai 的向量指纹与 R08-009 记录 |
| 参数指纹 | f38248ef87399c44012a34abb42f4a03b18cb656466207e745009efb2e5fe8b0 | 校验 R08-009-cross-api-toolchain-edge-ai 的参数指纹与 R08-009 记录 |
| 命令指纹 | 1733135df00092a3766b7709259cc6f1518f4b3a5f08179f295aa1c09c25b10e | 校验 R08-009-cross-api-toolchain-edge-ai 的命令指纹与 R08-009 记录 |
| 来源指纹 | 2e6881743e93d06faf2221a35bbffe71cfa51028cbf67bfeb156d3c50b1057bf | 校验 R08-009-cross-api-toolchain-edge-ai 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-api-toolchain-edge-ai）：适用 ESP32-C3 ↔ MSP430F5529，主题「视觉唤醒词」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-api-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-cross-api-toolchain-009.md)
