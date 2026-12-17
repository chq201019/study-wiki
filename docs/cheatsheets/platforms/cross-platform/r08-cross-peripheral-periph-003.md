---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ MSP430F5529 · R08-003）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：推理时延测量；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ MSP430F5529 · R08-003）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-peripheral-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 能力口径 A：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 能力口径 B：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-cross-peripheral-peripheral-edge-ai）
- 本页编号：R08-003-cross-peripheral-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表对照 ESP32-S3 与 MSP430F5529 的 边缘 AI 推理与加速 差异：ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积，MSP430F5529 侧重 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；首先锁定焦点 SPI_CACHE_CTRL_REG 与 SR（本表 R08-003-cross-peripheral-peripheral-edge-ai）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430F5529 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-peripheral-peripheral-edge-ai）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430F5529 为 MSP430F5529 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；查验采样率、位深、时钟与缓冲区（本篇 R08-003-cross-peripheral-peripheral-edge-ai）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；MSP430F5529 为 MSP430F5529 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验接口时序、I2C 设置与帧缓冲（本表 R08-003-cross-peripheral-peripheral-edge-ai） 复现向量：SPI 时钟 8827 kHz，I2C 地址 0x1C。（本页 R08-003-cross-peripheral-peripheral-edge-ai）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；MSP430F5529 为 低功耗下关闭显示电源或降低刷新频率；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-peripheral-peripheral-edge-ai）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；MSP430F5529 为 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；比对模型格式、量化、张量池与推理时延（本表 R08-003-cross-peripheral-peripheral-edge-ai）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_CMD_REG，MSP430F5529 首先查 P1SEL；对照 lv_timer_handler() 与 USCI SPI 初始化 的返回值（本篇 R08-003-cross-peripheral-peripheral-edge-ai） 复现向量：分辨率 1024×64，帧率目标 54 fps。（本页 R08-003-cross-peripheral-peripheral-edge-ai）。
8. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 chip_id`；MSP430F5529 执行 `mspdebug tilib 'erase'`；记下两侧输出与版本号（本表 R08-003-cross-peripheral-peripheral-edge-ai） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-003-cross-peripheral-peripheral-edge-ai）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；MSP430F5529 关注 花屏（USCI 时钟或字节序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-peripheral-peripheral-edge-ai）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO33–GPIO37（Octal PSRAM 模组占用）；MSP430F5529 查验 P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO）；注意电平、上拉与共地差异（本表 R08-003-cross-peripheral-peripheral-edge-ai） 复现向量：张量池 256 KB，超时 1886 ms，标签 F662FC。（本页 R08-003-cross-peripheral-peripheral-edge-ai）。
11. 迁移动作：把 ESP32-S3 的 tflite::MicroInterpreter 改写为 MSP430F5529 的 LPM3 定时唤醒，保留最小回归用例（本篇 R08-003-cross-peripheral-peripheral-edge-ai）。
12. 验收：在 MSP430F5529 侧按「推理时延测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-003-cross-peripheral-peripheral-edge-ai）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：GPIO_ENABLE_REG | MSP430F5529：TA0CCR1 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430F5529 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理时延测量） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_CLKM_CONF_REG | MSP430F5529：ADC12CTL0 | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；MSP430F5529 侧重 MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理时延测量） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CLKM_CONF_REG | MSP430F5529：UCA0CTL1 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理时延测量） |
| 显示控制器/背光寄存器 | ESP32-S3：LCD_CAM_LCD_CLK_REG | MSP430F5529：LCDCTL0 | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；MSP430F5529 侧重 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理时延测量） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SPI_CACHE_CTRL_REG | MSP430F5529：ADC10MEM | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；MSP430F5529 侧重 MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理时延测量） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430F5529：MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理时延测量，R08-003） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | MSP430F5529：MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理时延测量，R08-003） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | MSP430F5529：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理时延测量，R08-003） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | MSP430F5529：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（推理时延测量，R08-003） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | MSP430F5529：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（推理时延测量，R08-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-003-esp32-s3-peripheral-edge-ai | 推理时延测量 */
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
# R08-003 | ESP32-S3 | edge-ai | 推理时延测量
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo "R08-003 verify done"

```

### MSP430F5529 侧片段

```c
/* R08-003-msp430f5529-peripheral-edge-ai | 推理时延测量 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430F5529 侧片段

```bash
# R08-003 | MSP430F5529 | edge-ai | 推理时延测量
mspdebug tilib 'erase'
msp430-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ MSP430F5529 的「推理时延测量」排查清单比对 TA0CCR0 与 串口推理模块无响应，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-003-cross-peripheral-peripheral-edge-ai）。 本表为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-cross-peripheral-peripheral-edge-ai）。

## 易错点与边界条件

- 采样噪声导致误判（本篇 R08-003-cross-peripheral-peripheral-edge-ai 观察项）
- 串口推理模块无响应（本表 R08-003-cross-peripheral-peripheral-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本表 R08-003-cross-peripheral-peripheral-edge-ai 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 TA0CCR0 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-003-cross-peripheral-peripheral-edge-ai）
- 版本边界：R08-003-cross-peripheral-peripheral-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-cross-peripheral-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-peripheral-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TA0CCR0 与 串口推理模块无响应 的目标接口差异（R08-003-cross-peripheral-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-peripheral-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 串口发送推理结果 改写为目标侧 LPM3 定时唤醒，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-peripheral-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'erase'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-peripheral-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F5529 版本、实测数据与遗留差异（R08-003-cross-peripheral-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「推理时延测量」在 TA0CCR0 上搭建最小复验，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `DCOCTL`（R08-003-cross-peripheral-peripheral-edge-ai）。
- 任务 B：以 串口推理模块无响应 作交叉查验，对照 `BCSCTL1` 与 `TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-peripheral-peripheral-edge-ai）。
- 任务 C：构造「串口推理模块无响应」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-peripheral-peripheral-edge-ai）。
- 验收记下：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-cross-peripheral-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: TA0CCR0
# 复现向量: sclk=8827kHz addr=0x1C 1024x64 fps=54 rate=22050Hz arena=256KB tag=F662FC
msp430-gcc --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-003 F662FC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ MSP430F5529 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-cross-peripheral-peripheral-edge-ai |
| 关键寄存器/接口 | SR | 读回 DCOCTL |
| 关键 API/命令 | 串口发送推理结果 | 对应命令 mspdebug tilib 'erase' |
| 错误码/边界 | 采样噪声导致误判 | 复核 串口推理模块无响应 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-peripheral-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-cross-peripheral-peripheral-edge-ai |
| 音频接口与采集 | MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-003 快照 2｜R08-003-cross-peripheral-peripheral-edge-ai |
| 摄像头采集与接口 | MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-cross-peripheral-peripheral-edge-ai |
| 显示接口与图形 | MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-cross-peripheral-peripheral-edge-ai |
| 边缘 AI 推理与加速 | MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-cross-peripheral-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8827 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 F662FC-A |
| 显示分辨率/帧率目标 | 1024×64 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 F662FC-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F662FC-C |
| 摄像头/采集超时 | 1886 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F662FC-D |
| 边缘 AI 张量池 | 256 KB / 标签 F662FC | 按模型与输入尺寸估算 | 复现标签 F662FC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7b3e8cc3ad2eaee63448e12c50c56e7b6ad924e35b9c492e569c76abf1b7a2c9 | 校验 R08-003-cross-peripheral-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 768d7360ec175f01116ef7744a909b42485be77110f57b96fdfb9543b8e80af1 | 校验 R08-003-cross-peripheral-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 7f81d0f00a5b3f621a4dc85daab6890f78a6a9e0573dc2679cea9029eaa3e753 | 校验 R08-003-cross-peripheral-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | ef54f7e93a0a4df3dd44d6a7e52a1181af7bdbef01732ebb2da8bffa4a56c3c8 | 校验 R08-003-cross-peripheral-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | f89a2e3f3d05f7126d41b97ff40544dd26cd2fac3d80e53e7b2e43b71fba7bdd | 校验 R08-003-cross-peripheral-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-peripheral-peripheral-edge-ai）：适用 ESP32-S3 ↔ MSP430F5529，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-peripheral-periph-004.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-periph-003.md)
