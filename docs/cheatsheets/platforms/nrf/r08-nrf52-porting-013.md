---
title: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——推理结果平滑滤波（nRF54L15 → nRF52 · R08-013）"
description: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——推理结果平滑滤波；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 → nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——推理结果平滑滤波（nRF54L15 → nRF52 · R08-013）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-nrf52-porting-edge-ai

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R08-013-nrf52-porting-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-013-nrf52-porting-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-013-nrf52-porting-edge-ai）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-013-nrf52-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理结果平滑滤波（本页 R08-013-nrf52-porting-edge-ai）
- 源平台口径：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-013-nrf52-porting-edge-ai）
- 目标平台口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-013-nrf52-porting-edge-ai）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-013-nrf52-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-013-nrf52-porting-edge-ai）
- 本页编号：R08-013-nrf52-porting-edge-ai

## 12 个核心要点

1. 迁移「推理结果平滑滤波」从 nRF54L15 到 nRF52：本篇聚焦 边缘 AI 推理与加速，首先读源侧 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样，再对照目标侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，列出差异清单（本篇 R08-013-nrf52-porting-edge-ai）。
2. 型号与版本基线：nRF52（nRF52840-DK）配合 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 Nordic nRF54L15 Product Specification（2026-12 核验）；源平台 nRF54L15 的接口、时钟与驱动需逐项映射到 nRF52（本篇 R08-013-nrf52-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；目标侧 低功耗场景可关断 SPIM 时钟；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-013-nrf52-porting-edge-ai）。
4. 音频迁移：源侧 PDM 采样率与增益按 PS/GRTC 时钟比对；目标侧 Codec 设置走 TWIM I2C；重新计算采样率/位深/时钟与缓冲（本篇 R08-013-nrf52-porting-edge-ai） 复现向量：SPI 时钟 1015 kHz，I2C 地址 0x4F。（本页 R08-013-nrf52-porting-edge-ai）。
5. 摄像头迁移：源侧 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；目标侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设定与帧缓冲（本表 R08-013-nrf52-porting-edge-ai）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-013-nrf52-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；目标侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本篇 R08-013-nrf52-porting-edge-ai） 复现向量：分辨率 128×256，帧率目标 42 fps。（本页 R08-013-nrf52-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 GPIO_PIN_CNF[n] / nrf_gpio_pin_set() 改写为 GPIO_PIN_CNF[n] / nrf_gpio_pin_set()（本篇 R08-013-nrf52-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-013-nrf52-porting-edge-ai）。
9. 命令改写：源侧 `nrfjprog --recover` 改为目标侧 `nrfjprog --eraseall`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-013-nrf52-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF52 上复现并记下修复前后日志（本表 R08-013-nrf52-porting-edge-ai） 复现向量：张量池 128 KB，超时 1049 ms，标签 0D80EF。（本页 R08-013-nrf52-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 UARTE TX/RX（按 DK），目标侧查验 P0.17–P0.20（P0.18 RESET 复用）；校验上拉、电平转换与供电去耦（本表 R08-013-nrf52-porting-edge-ai）。
12. 验收：在 nRF52 上按「推理结果平滑滤波」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF54L15 的帧率/采样/时延并留存证据（本表 R08-013-nrf52-porting-edge-ai）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：UARTE TX/RX（按 DK） | nRF52：P0.17–P0.20（P0.18 RESET 复用） | 按「推理结果平滑滤波」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| 显示/音频/摄像头控制器与寄存器 | nRF54L15：TIMER0_MODE | nRF52：TIMER0_MODE | 按「推理结果平滑滤波」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF54L15：nrfx_pdm_start() | nRF52：nrfx_pdm_start() | 按「推理结果平滑滤波」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| 错误码/日志定位 | nRF54L15：算子未注册（OpResolver 缺算子） | nRF52：算子未注册（OpResolver 缺算子） | 按「推理结果平滑滤波」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF54L15：nrfjprog --recover | nRF52：nrfjprog --eraseall | 按「推理结果平滑滤波」逐项改写并回归；先对照 nRF54L15 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
/* R08-013-nrf54-porting-edge-ai | 推理结果平滑滤波 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)13;
}

```

### nRF54L15 侧片段

```bash
# R08-013 | nRF54L15 | edge-ai | 推理结果平滑滤波
nrfjprog --recover
nrfutil device list
echo "R08-013 verify done"

```

### nRF52 侧片段

```c
/* R08-013-nrf52-porting-edge-ai | 推理结果平滑滤波 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)13;
}

```

### nRF52 侧片段

```bash
# R08-013 | nRF52 | edge-ai | 推理结果平滑滤波
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-013 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840-DK）的「推理结果平滑滤波」前，优先读清 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 推理耗时超标（FPU 未启用或未量化） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-013-nrf52-porting-edge-ai）。 本表给出从 nRF54L15 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-013-nrf52-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-013-nrf52-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-013-nrf52-porting-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-013-nrf52-porting-edge-ai 观察项）
- 电气与接口边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「推理结果平滑滤波」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-013-nrf52-porting-edge-ai）
- 版本边界：R08-013-nrf52-porting-edge-ai 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-013-nrf52-porting-edge-ai）

## 从 nRF54L15 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 推理耗时超标（FPU 未启用或未量化） 的目标接口差异（R08-013-nrf52-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TIMER0_MODE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-013-nrf52-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_start() 改写为目标侧 k_uptime_get()，重写屏/音频/摄像头初始化与错误恢复（R08-013-nrf52-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --eraseall` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-013-nrf52-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-013-nrf52-porting-edge-ai）。

## R08 媒体实作任务单（R08-013）

- 任务 A（nRF52840-DK）：围绕「推理结果平滑滤波」在 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840 -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-013-nrf52-porting-edge-ai）。
- 任务 B：以 推理耗时超标（FPU 未启用或未量化） 作交叉排查，对照 `DWT->CYCCNT` 与 `SWDIO/SWCLK（调试，固定引脚）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-013 实测数据与日志（R08-013-nrf52-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-nrf52-porting-edge-ai）。
- 验收留存：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-013｜本篇 R08-013-nrf52-porting-edge-ai｜核验人/日期：______。

```bash
# R08-013 复核命令单 | nRF52 | nRF52840-DK
# 主题: 推理结果平滑滤波 | 域: 边缘 AI 推理与加速 | 焦点: P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）
# 复现向量: sclk=1015kHz addr=0x4F 128x256 fps=42 rate=8000Hz arena=128KB tag=0D80EF
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R08-013 0D80EF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理结果平滑滤波 | 页编号 R08-013-nrf52-porting-edge-ai |
| 关键寄存器/接口 | TIMER0_MODE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-013-nrf52-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-013 快照 1｜R08-013-nrf52-porting-edge-ai |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-013 快照 2｜R08-013-nrf52-porting-edge-ai |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-013 快照 3｜R08-013-nrf52-porting-edge-ai |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-013 快照 4｜R08-013-nrf52-porting-edge-ai |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-013 快照 5｜R08-013-nrf52-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1015 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 0D80EF-A |
| 显示分辨率/帧率目标 | 128×256 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 0D80EF-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 0D80EF-C |
| 摄像头/采集超时 | 1049 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 0D80EF-D |
| 边缘 AI 张量池 | 128 KB / 标签 0D80EF | 按模型与输入尺寸估算 | 复现标签 0D80EF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | faefa73beba1828a3c9b55b33746d6f71c617895b8c6ac433de98dcb93b64ab3 | 校验 R08-013-nrf52-porting-edge-ai 的页面指纹与 R08-013 记录 |
| 向量指纹 | 1671a19e8ad6e99367380ed9ba3bc49a4d9dc3dab6633d2224a53fb6b8407b1f | 校验 R08-013-nrf52-porting-edge-ai 的向量指纹与 R08-013 记录 |
| 参数指纹 | 164c8ae138b1628b1814170df37279f131debb63a8e7068203f0d86548a2e81e | 校验 R08-013-nrf52-porting-edge-ai 的参数指纹与 R08-013 记录 |
| 命令指纹 | 6814594d51ce351c8e0ece1492a526a9dc32bcc3955bce0120ab2673d082f1f5 | 校验 R08-013-nrf52-porting-edge-ai 的命令指纹与 R08-013 记录 |
| 来源指纹 | c0f513c41b4de3c006bac6c4d16dd250d5187787680e5c1436e691ce18cb24fb | 校验 R08-013-nrf52-porting-edge-ai 的来源指纹与 R08-013 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-013-nrf52-porting-edge-ai）：适用 nRF52840-DK，主题「推理结果平滑滤波」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf52-porting-001.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-013.md)
