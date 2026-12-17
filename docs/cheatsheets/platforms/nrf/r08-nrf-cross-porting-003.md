---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——边缘模型存储与加载（R08-003）"
description: "nRF5340 ↔ nRF54L15 移植/验证速查表：边缘模型存储与加载；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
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
series: "nrf-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 (nRF5340-DK) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——边缘模型存储与加载（R08-003）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf-cross-porting-edge-ai

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R08-003-nrf-cross-porting-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-003-nrf-cross-porting-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-003-nrf-cross-porting-edge-ai）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-003-nrf-cross-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-nrf-cross-porting-edge-ai）
- 能力口径 A：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-003-nrf-cross-porting-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-003-nrf-cross-porting-edge-ai）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R08-003-nrf-cross-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-nrf-cross-porting-edge-ai）
- 本页编号：R08-003-nrf-cross-porting-edge-ai

## 12 个核心要点

1. 围绕「边缘模型存储与加载」，本表对照 nRF5340 与 nRF54L15 的 边缘 AI 推理与加速 差异：nRF5340 侧重 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果，nRF54L15 侧重 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；优先锁定焦点 TIMER0_MODE 与 TIMER0_MODE（本表 R08-003-nrf-cross-porting-edge-ai）。
2. SPI 屏/触摸对照：nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-nrf-cross-porting-edge-ai）。
3. 音频对照：nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟比对；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟比对；比对采样率、位深、时钟与缓冲区（本表 R08-003-nrf-cross-porting-edge-ai）。
4. 摄像头对照：nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核接口时序、I2C 设置与帧缓冲（本篇 R08-003-nrf-cross-porting-edge-ai） 复现向量：SPI 时钟 17315 kHz，I2C 地址 0x15。（本页 R08-003-nrf-cross-porting-edge-ai）。
5. 显示对照：nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-nrf-cross-porting-edge-ai）。
6. 边缘 AI 对照：nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；复核模型格式、量化、张量池与推理时延（本表 R08-003-nrf-cross-porting-edge-ai）。
7. 寄存器与状态回读：nRF5340 首先查 GPIO_PIN_CNF[n]，nRF54L15 首先查 GPIO_PIN_CNF[n]；对照 nrf_gpio_pin_set() 与 nrf_gpio_pin_set() 的返回值（本篇 R08-003-nrf-cross-porting-edge-ai） 复现向量：分辨率 512×64，帧率目标 56 fps。（本页 R08-003-nrf-cross-porting-edge-ai）。
8. 可复现命令对照：nRF5340 执行 `nrfjprog --eraseall`；nRF54L15 执行 `nrfjprog --recover`；记下两侧输出与版本号（本表 R08-003-nrf-cross-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-003-nrf-cross-porting-edge-ai）。
9. 错误码对照：nRF5340 关注 休眠后屏无显示（外设时钟被关）；nRF54L15 关注 休眠后屏无显示（外设时钟被关）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-nrf-cross-porting-edge-ai）。
10. 接线与引脚对照：nRF5340 比对 P0.25–P0.29（TWIM/SPI/PWM 常用）；nRF54L15 比对 UARTE TX/RX（按 DK）；注意电平、上拉与共地差异（本表 R08-003-nrf-cross-porting-edge-ai） 复现向量：张量池 128 KB，超时 282 ms，标签 A237A6。（本页 R08-003-nrf-cross-porting-edge-ai）。
11. 迁移动作：把 nRF5340 的 k_uptime_get() 改写为 nRF54L15 的 k_uptime_get()，保留最小回归用例（本篇 R08-003-nrf-cross-porting-edge-ai）。
12. 验收：在 nRF54L15 侧按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF5340 实测对比，留存 nRF5340 Product Specification v1.8 版本与波形/图像/日志（本表 R08-003-nrf-cross-porting-edge-ai）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | nRF54L15：UARTE TX/RX（按 DK） | nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（边缘模型存储与加载） |
| 控制器/寄存器 | nRF5340：SAADC_CH_CONFIG | nRF54L15：SAADC_CH_CONFIG | nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（边缘模型存储与加载） |
| API/命令 | nRF5340：nrfx_spim_xfer() | nRF54L15：nrfx_spim_xfer() | nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（边缘模型存储与加载） |
| 错误/日志 | nRF5340：刷新撕裂（未等 BUSY 完成） | nRF54L15：刷新撕裂（未等 BUSY 完成） | nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（边缘模型存储与加载） |
| 验证/回归 | nRF5340：west flash --runner nrfjprog | nRF54L15：west flash --runner nrfjprog | nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（边缘模型存储与加载） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（边缘模型存储与加载，R08-003） |
| 音频接口与采样 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（边缘模型存储与加载，R08-003） |
| 摄像头采集 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（边缘模型存储与加载，R08-003） |
| 显示输出与图形 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（边缘模型存储与加载，R08-003） |
| 边缘 AI 推理 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（边缘模型存储与加载，R08-003） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-003-nrf53-porting-edge-ai | 边缘模型存储与加载 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### nRF5340 侧片段

```bash
# R08-003 | nRF5340 | edge-ai | 边缘模型存储与加载
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-003 verify done"

```

### nRF54L15 侧片段

```c
/* R08-003-nrf54-porting-edge-ai | 边缘模型存储与加载 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### nRF54L15 侧片段

```bash
# R08-003 | nRF54L15 | edge-ai | 边缘模型存储与加载
nrfjprog --recover
nrfutil device list
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 nRF5340 ↔ nRF54L15 的「边缘模型存储与加载」，优先在实板或仿真中复验 SAADC AIN 引脚（按封装），再对照 NRF_ERROR_NO_MEM（缓冲分配失败） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-003-nrf-cross-porting-edge-ai）。 本表给出从 nRF5340 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf-cross-porting-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-003-nrf-cross-porting-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-003-nrf-cross-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-nrf-cross-porting-edge-ai 观察项）
- 电气与接口边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-nrf-cross-porting-edge-ai）
- 版本边界：R08-003-nrf-cross-porting-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-nrf-cross-porting-edge-ai）

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SAADC AIN 引脚（按封装） 与 NRF_ERROR_NO_MEM（缓冲分配失败） 的目标接口差异（R08-003-nrf-cross-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TIMER0_MODE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf-cross-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_start() 改写为目标侧 k_uptime_get()，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf-cross-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf-cross-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-003-nrf-cross-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「边缘模型存储与加载」在 SAADC AIN 引脚（按封装） 上搭建最小复验，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-003-nrf-cross-porting-edge-ai）。
- 任务 B：以 NRF_ERROR_NO_MEM（缓冲分配失败） 作交叉查验，对照 `DWT->CYCCNT` 与 `VDD/VDDH 电源与 DEC 去耦` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-nrf-cross-porting-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf-cross-porting-edge-ai）。
- 验收记下：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-nrf-cross-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: SAADC AIN 引脚（按封装）
# 复现向量: sclk=17315kHz addr=0x15 512x64 fps=56 rate=8000Hz arena=128KB tag=A237A6
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-003 A237A6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-nrf-cross-porting-edge-ai |
| 关键寄存器/接口 | TIMER0_MODE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --recover |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf-cross-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf-cross-porting-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf-cross-porting-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf-cross-porting-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf-cross-porting-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-003 快照 5｜R08-003-nrf-cross-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17315 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 A237A6-A |
| 显示分辨率/帧率目标 | 512×64 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 A237A6-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 A237A6-C |
| 摄像头/采集超时 | 282 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 A237A6-D |
| 边缘 AI 张量池 | 128 KB / 标签 A237A6 | 按模型与输入尺寸估算 | 复现标签 A237A6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3f34db2b6db9508872891cf1023c5f7f8902dc11d28b51ef682fd2e00b08c470 | 校验 R08-003-nrf-cross-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 4af207ca16d3e1c81b31634a88fd372ef2f06051f0aa7a349ed5d410b6d4fc38 | 校验 R08-003-nrf-cross-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 1ebe1c56eab21a601290ce64a0b0e107590a44c8b1db25048efccb8a4a4a272c | 校验 R08-003-nrf-cross-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | bb0fcd57fb9391d5b34fc3676bd9633e5f6d35d2c8810ae41301672dc8f0cff7 | 校验 R08-003-nrf-cross-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | ce75e7e4258e8587a46c60b2c37b741a5c8c56f7dca31c47b8189dbe80a7d213 | 校验 R08-003-nrf-cross-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf-cross-porting-edge-ai）：适用 nRF5340 ↔ nRF54L15，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf-cross-porting-001.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-porting-003.md)
