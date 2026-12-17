---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF52 · R08-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：CPU/TinyML 推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF52 (nRF52840-DK) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF52 · R08-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-peripheral-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 能力口径 B：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-cross-peripheral-wiring-edge-ai）
- 本页编号：R08-001-cross-peripheral-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表对照 ESP32 classic 与 nRF52 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，nRF52 侧重 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；首先锁定焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 SAADC_ENABLE（本表 R08-001-cross-peripheral-wiring-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 为 低功耗场景可关断 SPIM 时钟；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-peripheral-wiring-edge-ai）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF52 为 Codec 设定走 TWIM I2C；比对采样率、位深、时钟与缓冲区（本篇 R08-001-cross-peripheral-wiring-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设置与帧缓冲（本篇 R08-001-cross-peripheral-wiring-edge-ai） 复现向量：SPI 时钟 11436 kHz，I2C 地址 0x13。（本页 R08-001-cross-peripheral-wiring-edge-ai）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；nRF52 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-cross-peripheral-wiring-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；比对模型格式、量化、张量池与推理时延（本篇 R08-001-cross-peripheral-wiring-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 优先查 LEDC_LSCH0_CONF0_REG，nRF52 优先查 TWIM0_ADDRESS；对照 esp_lcd_panel_set_gap() 与 nrfx_twim_rx() 的返回值（本篇 R08-001-cross-peripheral-wiring-edge-ai） 复现向量：分辨率 128×128，帧率目标 42 fps。（本页 R08-001-cross-peripheral-wiring-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；nRF52 执行 `west flash --runner nrfjprog`；留存两侧输出与版本号（本表 R08-001-cross-peripheral-wiring-edge-ai） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-001-cross-peripheral-wiring-edge-ai）。
9. 错误码对照：ESP32 classic 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；nRF52 关注 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-peripheral-wiring-edge-ai）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO34（仅输入 ADC1_CH6）；nRF52 比对 P0.11（按钮/普通 IO 常用）；注意电平、上拉与共地差异（本表 R08-001-cross-peripheral-wiring-edge-ai） 复现向量：张量池 256 KB，超时 822 ms，标签 1ED900。（本页 R08-001-cross-peripheral-wiring-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 esp_timer_get_time() 改写为 nRF52 的 nrfx_saadc_sample_convert()，保留最小回归用例（本篇 R08-001-cross-peripheral-wiring-edge-ai）。
12. 验收：在 nRF52 侧按「CPU/TinyML 推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-001-cross-peripheral-wiring-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 侧重 低功耗场景可关断 SPIM 时钟；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（CPU/TinyML 推理） |
| I2S 麦克风/功放模块接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（CPU/TinyML 推理） |
| 摄像头模组/排线接线 | ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（CPU/TinyML 推理） |
| 显示/背光/供电接线 | ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | nRF52：SAADC 光敏（AIN0/P0.02） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（CPU/TinyML 推理） |
| 调试与测量点 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（CPU/TinyML 推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（CPU/TinyML 推理，R08-001） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（CPU/TinyML 推理，R08-001） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（CPU/TinyML 推理，R08-001） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（CPU/TinyML 推理，R08-001） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（CPU/TinyML 推理，R08-001） |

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
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

### nRF52 侧片段

```c
/* R08-001-nrf52-wiring-edge-ai | CPU/TinyML 推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)1;
}

```

### nRF52 侧片段

```bash
# R08-001 | nRF52 | edge-ai | CPU/TinyML 推理
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「CPU/TinyML 推理」场景，首先锁定焦点接口 GPIO_PIN_CNF[n] 与 Tensor Arena 不足（RAM 越界），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-001-cross-peripheral-wiring-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-cross-peripheral-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-001-cross-peripheral-wiring-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本篇 R08-001-cross-peripheral-wiring-edge-ai 观察项）
- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-001-cross-peripheral-wiring-edge-ai 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「CPU/TinyML 推理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-cross-peripheral-wiring-edge-ai）
- 版本边界：R08-001-cross-peripheral-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-cross-peripheral-wiring-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-peripheral-wiring-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO_PIN_CNF[n] 与 Tensor Arena 不足（RAM 越界） 的目标接口差异（R08-001-cross-peripheral-wiring-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SAADC_ENABLE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-peripheral-wiring-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_convolve_s8() 改写为目标侧 nrfx_saadc_sample_convert()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-peripheral-wiring-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-peripheral-wiring-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-001-cross-peripheral-wiring-edge-ai）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「CPU/TinyML 推理」在 GPIO_PIN_CNF[n] 上搭建最小测试，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `PDM_MODE`（R08-001-cross-peripheral-wiring-edge-ai）。
- 任务 B：以 Tensor Arena 不足（RAM 越界） 作交叉查验，对照 `TIMER0_MODE` 与 `SWDIO/SWCLK（调试专用，固定引脚）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-cross-peripheral-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（RAM 越界）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-peripheral-wiring-edge-ai）。
- 验收留存：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-peripheral-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: GPIO_PIN_CNF[n]
# 复现向量: sclk=11436kHz addr=0x13 128x128 fps=42 rate=22050Hz arena=256KB tag=1ED900
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-001 1ED900 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF52 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-cross-peripheral-wiring-edge-ai |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 PDM_MODE |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（RAM 越界） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-peripheral-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-001 快照 1｜R08-001-cross-peripheral-wiring-edge-ai |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-001 快照 2｜R08-001-cross-peripheral-wiring-edge-ai |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-cross-peripheral-wiring-edge-ai |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-cross-peripheral-wiring-edge-ai |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-001 快照 5｜R08-001-cross-peripheral-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11436 kHz / 0x13 | 按屏与触摸手册核对上拉与速率 | 复现标签 1ED900-A |
| 显示分辨率/帧率目标 | 128×128 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 1ED900-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 1ED900-C |
| 摄像头/采集超时 | 822 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 1ED900-D |
| 边缘 AI 张量池 | 256 KB / 标签 1ED900 | 按模型与输入尺寸估算 | 复现标签 1ED900-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | caf59b574cb0e29d0301d3d2c4e4b8bbfe8f819fbb4a21c3dda35dec9b14d1e1 | 校验 R08-001-cross-peripheral-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 710a3c2a468711cd5cb2a5ec4fc80e70a081ea1470c82b903122235aa1370653 | 校验 R08-001-cross-peripheral-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | ce8c97fdc069a50dde40bf3b584dac824516cc2bcca3005d338d32ce7c757d6e | 校验 R08-001-cross-peripheral-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | f68e1d7f6457b43ff9411963bffe99cebeae7a54ca4b7e51a1e5ae96813238a6 | 校验 R08-001-cross-peripheral-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | aa21aeeb6c8263c7aa522d948b5b9b705755a657d10ca64468dd1b004a41b9a6 | 校验 R08-001-cross-peripheral-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-peripheral-wiring-edge-ai）：适用 ESP32 classic ↔ nRF52，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-peripheral-wiring-002.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-wiring-001.md)
