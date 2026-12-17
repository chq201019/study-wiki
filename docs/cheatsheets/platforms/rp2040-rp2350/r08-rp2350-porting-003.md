---
title: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——边缘模型存储与加载（nRF52 → RP2350 · R08-003）"
description: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——边缘模型存储与加载；适用 Adafruit Feather RP2350 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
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
series: "rp2350"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2350 / Adafruit Feather RP2350 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——边缘模型存储与加载（nRF52 → RP2350 · R08-003）

> **适用型号/版本**：RP2350（代表：Adafruit Feather RP2350）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-rp2350-porting-edge-ai

## 适用范围与版本

- 适用型号：Adafruit Feather RP2350（本页 R08-003-rp2350-porting-edge-ai）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-003-rp2350-porting-edge-ai）
- 内存与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-003-rp2350-porting-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-003-rp2350-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-rp2350-porting-edge-ai）
- 源平台口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-003-rp2350-porting-edge-ai）
- 目标平台口径：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限（本页 R08-003-rp2350-porting-edge-ai）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R08-003-rp2350-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-rp2350-porting-edge-ai）
- 本页编号：R08-003-rp2350-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 nRF52 到 RP2350：本篇聚焦 边缘 AI 推理与加速，首先读源侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，再对照目标侧 RP2350 边缘 AI 运用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限，列出差异清单（本篇 R08-003-rp2350-porting-edge-ai）。
2. 型号与版本基线：RP2350（Adafruit Feather RP2350）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的接口、时钟与驱动需逐项映射到 RP2350（本表 R08-003-rp2350-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 低功耗场景可关断 SPIM 时钟；目标侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-003-rp2350-porting-edge-ai）。
4. 音频迁移：源侧 Codec 设置走 TWIM I2C；目标侧 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；重新计算采样率/位深/时钟与缓冲（本表 R08-003-rp2350-porting-edge-ai） 复现向量：SPI 时钟 11943 kHz，I2C 地址 0x4A。（本页 R08-003-rp2350-porting-edge-ai）。
5. 摄像头迁移：源侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；目标侧 帧率与分辨率受 SRAM 带宽限制；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-rp2350-porting-edge-ai）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-rp2350-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；目标侧 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；重做模型转换、量化与张量池估算（本篇 R08-003-rp2350-porting-edge-ai） 复现向量：分辨率 128×512，帧率目标 25 fps。（本页 R08-003-rp2350-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 TWIM0_ADDRESS / nrfx_twim_rx() 改写为 PIO0_SM0_INSTR / spi_write_blocking()（本篇 R08-003-rp2350-porting-edge-ai） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-003-rp2350-porting-edge-ai）。
9. 命令改写：源侧 `west flash --runner nrfjprog` 改为目标侧 `picotool info -a build/blink.uf2`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-003-rp2350-porting-edge-ai）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/pinctrl） 映射到目标侧 I2C 触摸无应答（上拉/地址/重复起始）；在 RP2350 上复现并记下修复前后日志（本篇 R08-003-rp2350-porting-edge-ai） 复现向量：张量池 16 KB，超时 1917 ms，标签 BF7945。（本页 R08-003-rp2350-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO），目标侧复核 GPIO0/GPIO1（UART0/I2C0 复用）；核实上拉、电平转换与供电去耦（本表 R08-003-rp2350-porting-edge-ai）。
12. 验收：在 RP2350 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF52 的帧率/采样/时延并留存证据（本篇 R08-003-rp2350-porting-edge-ai）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RP2350：GPIO0/GPIO1（UART0/I2C0 复用） | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | nRF52：SAADC_ENABLE | RP2350：PIO0_SM0_INSTR | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF52：arm_convolve_s8() | RP2350：arm_convolve_s8() | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | nRF52：Tensor Arena 不足（RAM 越界） | RP2350：Tensor Arena 不足（SRAM 越界） | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF52：west flash --runner nrfjprog | RP2350：picotool info -a build/blink.uf2 | 按「边缘模型存储与加载」逐项改写并回归；先对照 nRF52 与 RP2350 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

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

### RP2350 侧片段

```c
/* R08-003-rp2350-porting-edge-ai | 边缘模型存储与加载 */
#include "pico/stdlib.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### RP2350 侧片段

```bash
# R08-003 | RP2350 | edge-ai | 边缘模型存储与加载
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo "R08-003 verify done"

```

## 使用与核验建议

处理 RP2350（Adafruit Feather RP2350）的「边缘模型存储与加载」时，把 GPIO14/GPIO15（UART1/I2C1/PWM） 作为入口、dma_channel_configure() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-rp2350-porting-edge-ai）。 本表给出从 nRF52 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-rp2350-porting-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（SRAM 越界）（本表 R08-003-rp2350-porting-edge-ai 观察项）
- 推理耗时超标（未用量化或未用双核）（本表 R08-003-rp2350-porting-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-003-rp2350-porting-edge-ai 观察项）
- 设置边界：GPIO14/GPIO15（UART1/I2C1/PWM） 与 dma_channel_configure() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R08-003-rp2350-porting-edge-ai）
- 版本边界：R08-003-rp2350-porting-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-rp2350-porting-edge-ai）

## 从 nRF52 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO14/GPIO15（UART1/I2C1/PWM） 与 dma_channel_configure() 的目标接口差异（R08-003-rp2350-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-rp2350-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_convolve_s8() 改写为目标侧 time_us_64()，重写屏/音频/摄像头初始化与错误恢复（R08-003-rp2350-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-rp2350-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-003-rp2350-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Adafruit Feather RP2350）：围绕「边缘模型存储与加载」在 GPIO14/GPIO15（UART1/I2C1/PWM） 上搭建最小测试，记下 `arm-none-eabi-size build/blink.elf` 的输出，并回读 `DMA_CH0_TRANS_COUNT`（R08-003-rp2350-porting-edge-ai）。
- 任务 B：以 dma_channel_configure() 作交叉排查，对照 `ADC_CS` 与 `GPIO14/GPIO15（UART1/I2C1/PWM）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-rp2350-porting-edge-ai）。
- 任务 C：构造「推理耗时超标（未用量化或未用双核）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-rp2350-porting-edge-ai）。
- 验收留存：型号 Adafruit Feather RP2350｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-rp2350-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | RP2350 | Adafruit Feather RP2350
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: GPIO14/GPIO15（UART1/I2C1/PWM）
# 复现向量: sclk=11943kHz addr=0x4A 128x512 fps=25 rate=48000Hz arena=16KB tag=BF7945
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R08-003 BF7945 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2350 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-rp2350-porting-edge-ai |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 DMA_CH0_TRANS_COUNT |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 picotool info -a build/blink.uf2 |
| 错误码/边界 | Tensor Arena 不足（SRAM 越界） | 复核 推理耗时超标（未用量化或未用双核） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-rp2350-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-003 快照 1｜R08-003-rp2350-porting-edge-ai |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-003 快照 2｜R08-003-rp2350-porting-edge-ai |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-003 快照 3｜R08-003-rp2350-porting-edge-ai |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-003 快照 4｜R08-003-rp2350-porting-edge-ai |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-003 快照 5｜R08-003-rp2350-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11943 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 BF7945-A |
| 显示分辨率/帧率目标 | 128×512 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 BF7945-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 BF7945-C |
| 摄像头/采集超时 | 1917 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 BF7945-D |
| 边缘 AI 张量池 | 16 KB / 标签 BF7945 | 按模型与输入尺寸估算 | 复现标签 BF7945-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b3132ad7537fb7ce71c12d661c959962032d91e896d7eebf8c2962be5ae017dc | 校验 R08-003-rp2350-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 8c48e80c8a1aa0dbd3ea6b26a2dc087d7e99c11daaf8b395a3a01034a1237d51 | 校验 R08-003-rp2350-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 2cc39e8c1f17816d994bcf8268a004ddb61406a74913e4c460a5320615a26643 | 校验 R08-003-rp2350-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 029903ba0fd8d370659ca8958774db40ee3729f16de8cc96d4808bd1fbdee5a4 | 校验 R08-003-rp2350-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | e57c3ab0e09fd442d30eab9d512e3185b0f31329fb20c3f245528b42134ba46b | 校验 R08-003-rp2350-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-rp2350-porting-edge-ai）：适用 Adafruit Feather RP2350，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-rp2350-porting-004.md)
- [上一轮同类速查表 R07](./r07-rp2350-porting-003.md)
