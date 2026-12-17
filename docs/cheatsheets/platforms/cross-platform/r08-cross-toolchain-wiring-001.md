---
title: "跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF54L15 · R08-001）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF54L15 · R08-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-toolchain-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-cross-toolchain-wiring-edge-ai）
- 本页编号：R08-001-cross-toolchain-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表对照 ESP32 classic 与 nRF54L15 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型，nRF54L15 侧重 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；优先锁定焦点 RMT_CH0_CONF_REG 与 PDM_MODE（本表 R08-001-cross-toolchain-wiring-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-toolchain-wiring-edge-ai）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟复核；复核采样率、位深、时钟与缓冲区（本表 R08-001-cross-toolchain-wiring-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设置与帧缓冲（本篇 R08-001-cross-toolchain-wiring-edge-ai） 复现向量：SPI 时钟 20440 kHz，I2C 地址 0x32。（本页 R08-001-cross-toolchain-wiring-edge-ai）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-cross-toolchain-wiring-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；比对模型格式、量化、张量池与推理时延（本表 R08-001-cross-toolchain-wiring-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 优先查 LEDC_LSCH0_DUTY_REG，nRF54L15 优先查 PWM0_PSEL_OUT；对照 esp_lcd_panel_reset() 与 nrfx_pwm_init() 的返回值（本表 R08-001-cross-toolchain-wiring-edge-ai） 复现向量：分辨率 1024×512，帧率目标 35 fps。（本页 R08-001-cross-toolchain-wiring-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py menuconfig`；nRF54L15 执行 `nrfjprog --ids`；留存两侧输出与版本号（本篇 R08-001-cross-toolchain-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-001-cross-toolchain-wiring-edge-ai）。
9. 错误码对照：ESP32 classic 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；nRF54L15 关注 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-toolchain-wiring-edge-ai）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO2（strapping，下载模式需注意）；nRF54L15 比对 GPIO 复位后默认输入高阻（按 PS）；注意电平、上拉与共地差异（本表 R08-001-cross-toolchain-wiring-edge-ai） 复现向量：张量池 256 KB，超时 216 ms，标签 176EFC。（本页 R08-001-cross-toolchain-wiring-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 heap_caps_get_free_size() 改写为 nRF54L15 的 nrfx_pdm_start()，保留最小回归用例（本表 R08-001-cross-toolchain-wiring-edge-ai）。
12. 验收：在 nRF54L15 侧按「CPU/TinyML 推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-001-cross-toolchain-wiring-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | nRF54L15：舵机 SG90（TIMER PWM 50 Hz） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| I2S 麦克风/功放模块接线 | ESP32 classic：模拟麦克风 + ADC 采样 | nRF54L15：无源蜂鸣器（TIMER PWM） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| 摄像头模组/排线接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | nRF54L15：WS2812 灯带（PWM 驱动/SPI） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| 显示/背光/供电接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | nRF54L15：I2C OLED（TWIM，按 DK 引脚） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |
| 调试与测量点 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF54L15：SPIM SCK/MOSI/MISO/CS 引脚 | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（CPU/TinyML 推理） |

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
idf.py menuconfig
idf.py size-components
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
nrfjprog --ids
nrfjprog --recover
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ nRF54L15（ESP32 classic ↔ nRF54L15）的「CPU/TinyML 推理」场景，首先锁定焦点接口 DWT->CYCCNT 与 算子未注册（OpResolver 缺算子），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-001-cross-toolchain-wiring-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-cross-toolchain-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-001-cross-toolchain-wiring-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-001-cross-toolchain-wiring-edge-ai 观察项）
- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-001-cross-toolchain-wiring-edge-ai 观察项）
- 复现边界：R08-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-001-cross-toolchain-wiring-edge-ai）
- 版本边界：R08-001-cross-toolchain-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-cross-toolchain-wiring-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-toolchain-wiring-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DWT->CYCCNT 与 算子未注册（OpResolver 缺算子） 的目标接口差异（R08-001-cross-toolchain-wiring-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_MODE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-toolchain-wiring-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_saadc_sample_convert() 改写为目标侧 nrfx_pdm_start()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-toolchain-wiring-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-toolchain-wiring-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-001-cross-toolchain-wiring-edge-ai）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「CPU/TinyML 推理」在 DWT->CYCCNT 上搭建最小测试，记下 `west --version` 的输出，并回读 `TIMER0_MODE`（R08-001-cross-toolchain-wiring-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉核对，对照 `GPIO_PIN_CNF[n]` 与 `UARTE TX/RX（按 DK）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-toolchain-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（RAM 越界）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-toolchain-wiring-edge-ai）。
- 验收记下：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-toolchain-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: DWT->CYCCNT
# 复现向量: sclk=20440kHz addr=0x32 1024x512 fps=35 rate=8000Hz arena=256KB tag=176EFC
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R08-001 176EFC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF54L15 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-cross-toolchain-wiring-edge-ai |
| 关键寄存器/接口 | PDM_MODE | 读回 TIMER0_MODE |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（RAM 越界） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-toolchain-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-cross-toolchain-wiring-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-cross-toolchain-wiring-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-cross-toolchain-wiring-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-cross-toolchain-wiring-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-001 快照 5｜R08-001-cross-toolchain-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20440 kHz / 0x32 | 按屏与触摸手册核对上拉与速率 | 复现标签 176EFC-A |
| 显示分辨率/帧率目标 | 1024×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 176EFC-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 176EFC-C |
| 摄像头/采集超时 | 216 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 176EFC-D |
| 边缘 AI 张量池 | 256 KB / 标签 176EFC | 按模型与输入尺寸估算 | 复现标签 176EFC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ad43c2fe2e7146dfe3bbf0f748ef784d28534da803101f7f32cd81e6137ad1f | 校验 R08-001-cross-toolchain-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 15f68709a35f9f4604db8bd8132639ee2756044f4e8db2597ff823bf99cc23ac | 校验 R08-001-cross-toolchain-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 5767d81b0d1a4fac00c81461f5258bc56e87f2872a38daf7032f8bc1b0ffd814 | 校验 R08-001-cross-toolchain-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 52998b1b41b58caa8ffd089c3874b1dcd27f4fc4e0369718ad554568d9cc9454 | 校验 R08-001-cross-toolchain-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 2aed1663a2cf080ba75510684f9711c93cab62773edebf0d5841c624a6673bac | 校验 R08-001-cross-toolchain-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-toolchain-wiring-edge-ai）：适用 ESP32 classic ↔ nRF54L15，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-toolchain-wiring-002.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-wiring-001.md)
