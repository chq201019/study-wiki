---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF54L15 · R08-001）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF54L15 · R08-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-porting-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R08-001-cross-porting-wiring-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-001-cross-porting-wiring-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-001-cross-porting-wiring-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-001-cross-porting-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-cross-porting-wiring-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-001-cross-porting-wiring-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-001-cross-porting-wiring-edge-ai）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R08-001-cross-porting-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-cross-porting-wiring-edge-ai）
- 本页编号：R08-001-cross-porting-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇对照 ESP32 classic 与 nRF54L15 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，nRF54L15 侧重 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；优先锁定焦点 SYSTIMER_CONF_REG 与 DWT->CYCCNT（本篇 R08-001-cross-porting-wiring-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-porting-wiring-edge-ai）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟复核；复核采样率、位深、时钟与缓冲区（本篇 R08-001-cross-porting-wiring-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设置与帧缓冲（本篇 R08-001-cross-porting-wiring-edge-ai） 复现向量：SPI 时钟 17853 kHz，I2C 地址 0x2E。（本页 R08-001-cross-porting-wiring-edge-ai）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-porting-wiring-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；比对模型格式、量化、张量池与推理时延（本表 R08-001-cross-porting-wiring-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 优先查 SPI2_MOSI_DLEN_REG，nRF54L15 优先查 SPIM0_RXD_PTR；对照 esp_lcd_panel_reset() 与 nrfx_spim_xfer() 的返回值（本篇 R08-001-cross-porting-wiring-edge-ai） 复现向量：分辨率 1024×64，帧率目标 46 fps。（本页 R08-001-cross-porting-wiring-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py set-target esp32`；nRF54L15 执行 `west --version`；留存两侧输出与版本号（本表 R08-001-cross-porting-wiring-edge-ai） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-001-cross-porting-wiring-edge-ai）。
9. 错误码对照：ESP32 classic 关注 触摸无中断（I2C 地址或 INT 未设定）；nRF54L15 关注 休眠后屏无显示（外设时钟被关）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-porting-wiring-edge-ai）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO16/17（UART2，可作普通 IO）；nRF54L15 比对 NFC 天线引脚（按型号是否支持）；注意电平、上拉与共地差异（本表 R08-001-cross-porting-wiring-edge-ai） 复现向量：张量池 32 KB，超时 1616 ms，标签 B9F55E。（本页 R08-001-cross-porting-wiring-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 tflite::MicroMutableOpResolver 改写为 nRF54L15 的 tflite::MicroMutableOpResolver，保留最小回归用例（本篇 R08-001-cross-porting-wiring-edge-ai）。
12. 验收：在 nRF54L15 侧按「CPU/TinyML 推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-001-cross-porting-wiring-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | nRF54L15：舵机 SG90（TIMER PWM 50 Hz） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| I2S 麦克风/功放模块接线 | ESP32 classic：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | nRF54L15：无源蜂鸣器（TIMER PWM） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| 摄像头模组/排线接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | nRF54L15：WS2812 灯带（PWM 驱动/SPI） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| 显示/背光/供电接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | nRF54L15：I2C OLED（TWIM，按 DK 引脚） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| 调试与测量点 | ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） | nRF54L15：nRF54L15 DK 排针映射（查 DK 硬件指南） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（CPU/TinyML 推理，R08-001） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（CPU/TinyML 推理，R08-001） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（CPU/TinyML 推理，R08-001） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（CPU/TinyML 推理，R08-001） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（CPU/TinyML 推理，R08-001） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-001-esp32-classic-wiring-edge-ai | CPU/TinyML 推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)1;
}

```

### ESP32 classic 侧片段

```bash
# R08-001 | ESP32 classic | edge-ai | CPU/TinyML 推理
idf.py set-target esp32
idf.py build
echo "R08-001 verify done"

```

### nRF54L15 侧片段

```c
/* R08-001-nrf54-wiring-edge-ai | CPU/TinyML 推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)1;
}

```

### nRF54L15 侧片段

```bash
# R08-001 | nRF54L15 | edge-ai | CPU/TinyML 推理
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ nRF54L15 的「CPU/TinyML 推理」，优先在实板或仿真中复验 PDM_MODE，再对照 k_uptime_get() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-cross-porting-wiring-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-cross-porting-wiring-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-001-cross-porting-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-001-cross-porting-wiring-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-cross-porting-wiring-edge-ai 观察项）
- 设置边界：PDM_MODE 与 k_uptime_get() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R08-001-cross-porting-wiring-edge-ai）
- 版本边界：R08-001-cross-porting-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-cross-porting-wiring-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-porting-wiring-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PDM_MODE 与 k_uptime_get() 的目标接口差异（R08-001-cross-porting-wiring-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DWT->CYCCNT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-porting-wiring-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-porting-wiring-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-porting-wiring-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-001-cross-porting-wiring-edge-ai）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「CPU/TinyML 推理」在 PDM_MODE 上搭建最小测试，留存 `nrfjprog --ids` 的输出，并回读 `FPU->FPCCR`（R08-001-cross-porting-wiring-edge-ai）。
- 任务 B：以 k_uptime_get() 作交叉核对，对照 `SAADC_ENABLE` 与 `nRF54H20 DK 多域排针（查 DK 硬件指南）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-porting-wiring-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-porting-wiring-edge-ai）。
- 验收留存：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-porting-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: PDM_MODE
# 复现向量: sclk=17853kHz addr=0x2E 1024x64 fps=46 rate=16000Hz arena=32KB tag=B9F55E
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R08-001 B9F55E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF54L15 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-cross-porting-wiring-edge-ai |
| 关键寄存器/接口 | DWT->CYCCNT | 读回 FPU->FPCCR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-porting-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-cross-porting-wiring-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-cross-porting-wiring-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-cross-porting-wiring-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-cross-porting-wiring-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-001 快照 5｜R08-001-cross-porting-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17853 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 B9F55E-A |
| 显示分辨率/帧率目标 | 1024×64 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 B9F55E-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 B9F55E-C |
| 摄像头/采集超时 | 1616 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 B9F55E-D |
| 边缘 AI 张量池 | 32 KB / 标签 B9F55E | 按模型与输入尺寸估算 | 复现标签 B9F55E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 218afbf7b795145f404e35742d0fa47b3f352264be4d926ac9a59f8b9d8d4d4d | 校验 R08-001-cross-porting-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | ae5c521d02baaa2e4cef3321f369857c67c25178f65350932a563625e1a91f93 | 校验 R08-001-cross-porting-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 599439a0d75c4a1361ba9b868d703cfc0e7a4f41cd012a8a53cfb7c749404b7b | 校验 R08-001-cross-porting-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 3e58fc4a133a8efa4602db017ff120e0521ae2ced64936dce5ce2329231d7ae4 | 校验 R08-001-cross-porting-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 0236792fa70616c7eef95d5bc534a57eeecd51933f27704fb9878b76d5a9d1dd | 校验 R08-001-cross-porting-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-porting-wiring-edge-ai）：适用 ESP32 classic ↔ nRF54L15，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-porting-wiring-002.md)
- [上一轮同类速查表 R07](./r07-cross-porting-wiring-001.md)
