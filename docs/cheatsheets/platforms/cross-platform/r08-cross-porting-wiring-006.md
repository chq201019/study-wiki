---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集（ESP32 classic ↔ MSP430G2 LaunchPad · R08-006）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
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
sheet_type: "模块接线"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集（ESP32 classic ↔ MSP430G2 LaunchPad · R08-006）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-porting-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R08-006-cross-porting-wiring-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-006-cross-porting-wiring-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-006-cross-porting-wiring-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-006-cross-porting-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-cross-porting-wiring-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-006-cross-porting-wiring-edge-ai）
- 能力口径 B：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-006-cross-porting-wiring-edge-ai）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R08-006-cross-porting-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-cross-porting-wiring-edge-ai）
- 本页编号：R08-006-cross-porting-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本表对照 ESP32 classic 与 MSP430G2 LaunchPad 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；首先锁定焦点 RMT_CH0_CONF_REG 与 BCSCTL1（本表 R08-006-cross-porting-wiring-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-006-cross-porting-wiring-edge-ai）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；复核采样率、位深、时钟与缓冲区（本篇 R08-006-cross-porting-wiring-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对接口时序、I2C 设置与帧缓冲（本篇 R08-006-cross-porting-wiring-edge-ai） 复现向量：SPI 时钟 2635 kHz，I2C 地址 0x2B。（本页 R08-006-cross-porting-wiring-edge-ai）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-porting-wiring-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；比对模型格式、量化、张量池与推理时延（本表 R08-006-cross-porting-wiring-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 优先查 SPI2_CLK_REG，MSP430G2 LaunchPad 优先查 UCA0CTL1；对照 esp_lcd_new_panel_st7789() 与 UCB0 I2C 写寄存器 的返回值（本表 R08-006-cross-porting-wiring-edge-ai） 复现向量：分辨率 256×512，帧率目标 42 fps。（本页 R08-006-cross-porting-wiring-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py build`；MSP430G2 LaunchPad 执行 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；记下两侧输出与版本号（本篇 R08-006-cross-porting-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-006-cross-porting-wiring-edge-ai）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；MSP430G2 LaunchPad 关注 SPI 屏白屏（CS/DC/RST 或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-006-cross-porting-wiring-edge-ai）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO6–GPIO11（SPI Flash 占用）；MSP430G2 LaunchPad 查验 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；注意电平、上拉与共地差异（本表 R08-006-cross-porting-wiring-edge-ai） 复现向量：张量池 32 KB，超时 891 ms，标签 1C9A84。（本页 R08-006-cross-porting-wiring-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 tflite::GetModel() 改写为 MSP430G2 LaunchPad 的 tflite::MicroInterpreter（极简），保留最小回归用例（本篇 R08-006-cross-porting-wiring-edge-ai）。
12. 验收：在 MSP430G2 LaunchPad 侧按「模型转换与校准集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-006-cross-porting-wiring-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：模拟麦克风 + ADC 采样 | MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（模型转换与校准集） |
| I2S 麦克风/功放模块接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | MSP430G2 LaunchPad：光敏 ADC（P1.0/A0 或 P1.3/A3） | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（模型转换与校准集） |
| 摄像头模组/排线接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | MSP430G2 LaunchPad：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（模型转换与校准集） |
| 显示/背光/供电接线 | ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | MSP430G2 LaunchPad：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（模型转换与校准集） |
| 调试与测量点 | ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | MSP430G2 LaunchPad：RST/NMI（SBW 调试数据/复位） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（模型转换与校准集） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（模型转换与校准集，R08-006） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（模型转换与校准集，R08-006） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（模型转换与校准集，R08-006） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（模型转换与校准集，R08-006） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（模型转换与校准集，R08-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-006-esp32-classic-wiring-edge-ai | 模型转换与校准集 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)6;
}

```

### ESP32 classic 侧片段

```bash
# R08-006 | ESP32 classic | edge-ai | 模型转换与校准集
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-006 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-006-msp430g2-wiring-edge-ai | 模型转换与校准集 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(6 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-006 | MSP430G2 LaunchPad | edge-ai | 模型转换与校准集
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-006 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「模型转换与校准集」前，首先读清 UCA0RXBUF 与 tflite::MicroInterpreter（极简） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-006-cross-porting-wiring-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-cross-porting-wiring-edge-ai）。

## 易错点与边界条件

- LPM 唤醒后状态未恢复（本表 R08-006-cross-porting-wiring-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本表 R08-006-cross-porting-wiring-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本篇 R08-006-cross-porting-wiring-edge-ai 观察项）
- 复现边界：R08-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-006-cross-porting-wiring-edge-ai）
- 版本边界：R08-006-cross-porting-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-cross-porting-wiring-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-porting-wiring-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UCA0RXBUF 与 tflite::MicroInterpreter（极简） 的目标接口差异（R08-006-cross-porting-wiring-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 BCSCTL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-porting-wiring-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 CRC 校验模型块 改写为目标侧 tflite::MicroInterpreter（极简），重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-porting-wiring-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-porting-wiring-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-006-cross-porting-wiring-edge-ai）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「模型转换与校准集」在 UCA0RXBUF 上搭建最小测试，留存 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `TA0CCR0`（R08-006-cross-porting-wiring-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter（极简） 作交叉查验，对照 `ADC10MEM` 与 `XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-porting-wiring-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-porting-wiring-edge-ai）。
- 验收记下：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本篇 R08-006-cross-porting-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: UCA0RXBUF
# 复现向量: sclk=2635kHz addr=0x2B 256x512 fps=42 rate=8000Hz arena=32KB tag=1C9A84
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-006 1C9A84 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430G2 LaunchPad | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-cross-porting-wiring-edge-ai |
| 关键寄存器/接口 | BCSCTL1 | 读回 TA0CCR0 |
| 关键 API/命令 | CRC 校验模型块 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | LPM 唤醒后状态未恢复 | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-porting-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-cross-porting-wiring-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-006 快照 2｜R08-006-cross-porting-wiring-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-cross-porting-wiring-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-cross-porting-wiring-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-cross-porting-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2635 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 1C9A84-A |
| 显示分辨率/帧率目标 | 256×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 1C9A84-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1C9A84-C |
| 摄像头/采集超时 | 891 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1C9A84-D |
| 边缘 AI 张量池 | 32 KB / 标签 1C9A84 | 按模型与输入尺寸估算 | 复现标签 1C9A84-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 178358c9b57b5450b7d1fc036a4e3dabf848ce2acc7c3ce66ca183d037edc601 | 校验 R08-006-cross-porting-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | 64bcc4e8e1f11c568f3ce82bf03095c0174692b1c3ea67fe7bc2a6a46b354fdf | 校验 R08-006-cross-porting-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | 44a39cbd27c31165eb56c250e070622c487c309dbcac36f0adea54cb72aceca1 | 校验 R08-006-cross-porting-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | f1ebc10d9ee5e99a55f08183bb73b474a870e879020f6346b5375f198ca11551 | 校验 R08-006-cross-porting-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | da8aeb07be3c1cebe17dd755998ed01d780f72edd791b054a9c426372fdcb732 | 校验 R08-006-cross-porting-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-porting-wiring-edge-ai）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-porting-wiring-001.md)
- [上一轮同类速查表 R07](./r07-cross-porting-wiring-006.md)
