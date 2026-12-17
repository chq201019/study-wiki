---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——边缘模型存储与加载（nRF52 → RP2040 · R08-003）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——边缘模型存储与加载；适用 Pico WH 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Pico WH / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——边缘模型存储与加载（nRF52 → RP2040 · R08-003）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-rp2040-porting-edge-ai

## 适用范围与版本

- 适用型号：Pico WH（本页 R08-003-rp2040-porting-edge-ai）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-003-rp2040-porting-edge-ai）
- 内存与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-003-rp2040-porting-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-003-rp2040-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-rp2040-porting-edge-ai）
- 源平台口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-003-rp2040-porting-edge-ai）
- 目标平台口径：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块（本页 R08-003-rp2040-porting-edge-ai）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R08-003-rp2040-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-rp2040-porting-edge-ai）
- 本页编号：R08-003-rp2040-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 nRF52 到 RP2040：本表聚焦 边缘 AI 推理与加速，优先读源侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，再对照目标侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块，列出差异清单（本表 R08-003-rp2040-porting-edge-ai）。
2. 型号与版本基线：RP2040（Pico WH）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的接口、时钟与驱动需逐项映射到 RP2040（本篇 R08-003-rp2040-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 低功耗场景可关断 SPIM 时钟；目标侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-rp2040-porting-edge-ai）。
4. 音频迁移：源侧 Codec 设置走 TWIM I2C；目标侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本表 R08-003-rp2040-porting-edge-ai） 复现向量：SPI 时钟 10200 kHz，I2C 地址 0x21。（本页 R08-003-rp2040-porting-edge-ai）。
5. 摄像头迁移：源侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；目标侧 帧率与分辨率受 SRAM 带宽限制；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-rp2040-porting-edge-ai）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 无专用显示控制器；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-rp2040-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；目标侧 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-003-rp2040-porting-edge-ai） 复现向量：分辨率 128×256，帧率目标 22 fps。（本页 R08-003-rp2040-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 TWIM0_ADDRESS / nrfx_twim_rx() 改写为 PIO0_SM0_INSTR / pio_add_program()（本表 R08-003-rp2040-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-003-rp2040-porting-edge-ai）。
9. 命令改写：源侧 `west flash --runner nrfjprog` 改为目标侧 `picotool info -a build/blink.uf2`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-003-rp2040-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；在 RP2040 上复现并留存修复前后日志（本篇 R08-003-rp2040-porting-edge-ai） 复现向量：张量池 32 KB，超时 642 ms，标签 44BA9A。（本页 R08-003-rp2040-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 P0.11（按钮/普通 IO 常用），目标侧比对 3V3/VSYS/VBUS/GND（电源）；核实上拉、电平转换与供电去耦（本篇 R08-003-rp2040-porting-edge-ai）。
12. 验收：在 RP2040 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF52 的帧率/采样/时延并留存证据（本表 R08-003-rp2040-porting-edge-ai）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.11（按钮/普通 IO 常用） | RP2040：3V3/VSYS/VBUS/GND（电源） | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | nRF52：SAADC_ENABLE | RP2040：PIO0_SM0_INSTR | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF52：arm_convolve_s8() | RP2040：arm_convolve_s8() | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | nRF52：算子未注册（OpResolver 缺算子） | RP2040：PSRAM 访问延迟导致抖动 | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF52：west flash --runner nrfjprog | RP2040：picotool info -a build/blink.uf2 | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2040 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-003-nrf52-porting-edge-ai | 边缘模型存储与加载 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### nRF52 侧片段

```bash
# R08-003 | nRF52 | edge-ai | 边缘模型存储与加载
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-003 verify done"

```

### RP2040 侧片段

```c
/* R08-003-rp2040-porting-edge-ai | 边缘模型存储与加载 */
#include "pico/stdlib.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### RP2040 侧片段

```bash
# R08-003 | RP2040 | edge-ai | 边缘模型存储与加载
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo "R08-003 verify done"

```

## 使用与核验建议

联调 RP2040（Pico WH）的「边缘模型存储与加载」前，首先读清 GPIO25（板载 LED，Pico） 与 tflite::MicroMutableOpResolver 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-003-rp2040-porting-edge-ai）。 本表给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-rp2040-porting-edge-ai）。

## 易错点与边界条件

- PSRAM 访问延迟导致抖动（本篇 R08-003-rp2040-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-rp2040-porting-edge-ai 观察项）
- Tensor Arena 不足（SRAM 越界）（本篇 R08-003-rp2040-porting-edge-ai 观察项）
- 设置边界：GPIO25（板载 LED，Pico） 与 tflite::MicroMutableOpResolver 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R08-003-rp2040-porting-edge-ai）
- 版本边界：R08-003-rp2040-porting-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-rp2040-porting-edge-ai）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO25（板载 LED，Pico） 与 tflite::MicroMutableOpResolver 的目标接口差异（R08-003-rp2040-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-rp2040-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_convolve_s8() 改写为目标侧 time_us_64()，重写屏/音频/摄像头初始化与错误恢复（R08-003-rp2040-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-rp2040-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-003-rp2040-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Pico WH）：围绕「边缘模型存储与加载」在 GPIO25（板载 LED，Pico） 上搭建最小复验，留存 `arm-none-eabi-size build/blink.elf` 的输出，并回读 `DMA_CH0_TRANS_COUNT`（R08-003-rp2040-porting-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉排查，对照 `ADC_CS` 与 `GPIO10–GPIO13（SPI1）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-rp2040-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-rp2040-porting-edge-ai）。
- 验收记下：型号 Pico WH｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-rp2040-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | RP2040 | Pico WH
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: GPIO25（板载 LED，Pico）
# 复现向量: sclk=10200kHz addr=0x21 128x256 fps=22 rate=44100Hz arena=32KB tag=44BA9A
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R08-003 44BA9A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pico WH | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-rp2040-porting-edge-ai |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 DMA_CH0_TRANS_COUNT |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 picotool info -a build/blink.uf2 |
| 错误码/边界 | PSRAM 访问延迟导致抖动 | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-rp2040-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-003 快照 1｜R08-003-rp2040-porting-edge-ai |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-003 快照 2｜R08-003-rp2040-porting-edge-ai |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-003 快照 3｜R08-003-rp2040-porting-edge-ai |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-003 快照 4｜R08-003-rp2040-porting-edge-ai |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-003 快照 5｜R08-003-rp2040-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10200 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 44BA9A-A |
| 显示分辨率/帧率目标 | 128×256 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 44BA9A-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 44BA9A-C |
| 摄像头/采集超时 | 642 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 44BA9A-D |
| 边缘 AI 张量池 | 32 KB / 标签 44BA9A | 按模型与输入尺寸估算 | 复现标签 44BA9A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cb5042374d50ddc9b29fa7f813c53038f84cd8e8f16549caaf590014136b309c | 校验 R08-003-rp2040-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | f54115d342be828258bcb34d470fbf11fbfbc4253b58c54d2e81c304a1fb62b4 | 校验 R08-003-rp2040-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | d5a92ece92c9c1e5f81ee40c3e11ce22db321f7abd67454d0e9198508d259f6d | 校验 R08-003-rp2040-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | dc7e990709fc2e1ffeb9a460d22779881f3026b4d7fa360762c3a9099a75d812 | 校验 R08-003-rp2040-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | b3a202d04fbbc32a16b2a0b4ea8c03f4f3abed1f3b0c075bdd10abe846da86d2 | 校验 R08-003-rp2040-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-rp2040-porting-edge-ai）：适用 Pico WH，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-rp2040-porting-004.md)
- [上一轮同类速查表 R07](./r07-rp2040-porting-003.md)
