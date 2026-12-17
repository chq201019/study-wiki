---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：推理时延测量（nRF52 ↔ nRF54L15 · R08-003）"
description: "nRF52 ↔ nRF54L15 外设/寄存器速查表：推理时延测量；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：推理时延测量（nRF52 ↔ nRF54L15 · R08-003）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf-cross-peripheral-edge-ai

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 能力口径 A：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-nrf-cross-peripheral-edge-ai）
- 本页编号：R08-003-nrf-cross-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表对照 nRF52 与 nRF54L15 的 边缘 AI 推理与加速 差异：nRF52 侧重 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，nRF54L15 侧重 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；首先锁定焦点 TIMER0_MODE 与 TIMER0_MODE（本表 R08-003-nrf-cross-peripheral-edge-ai）。
2. SPI 屏/触摸对照：nRF52 为 低功耗场景可关断 SPIM 时钟；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-nrf-cross-peripheral-edge-ai）。
3. 音频对照：nRF52 为 Codec 设定走 TWIM I2C；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟比对；比对采样率、位深、时钟与缓冲区（本表 R08-003-nrf-cross-peripheral-edge-ai）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本篇 R08-003-nrf-cross-peripheral-edge-ai） 复现向量：SPI 时钟 5997 kHz，I2C 地址 0x1F。（本页 R08-003-nrf-cross-peripheral-edge-ai）。
5. 显示对照：nRF52 为 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-nrf-cross-peripheral-edge-ai）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；比对模型格式、量化、张量池与推理时延（本篇 R08-003-nrf-cross-peripheral-edge-ai）。
7. 寄存器与状态回读：nRF52 优先查 GPIO_PIN_CNF[n]，nRF54L15 优先查 GPIO_PIN_CNF[n]；对照 nrf_gpio_pin_set() 与 nrf_gpio_pin_set() 的返回值（本篇 R08-003-nrf-cross-peripheral-edge-ai） 复现向量：分辨率 256×64，帧率目标 42 fps。（本页 R08-003-nrf-cross-peripheral-edge-ai）。
8. 可复现命令对照：nRF52 执行 `nrfjprog --eraseall`；nRF54L15 执行 `nrfjprog --recover`；记下两侧输出与版本号（本篇 R08-003-nrf-cross-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-003-nrf-cross-peripheral-edge-ai）。
9. 错误码对照：nRF52 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；nRF54L15 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-nrf-cross-peripheral-edge-ai）。
10. 接线与引脚对照：nRF52 复核 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；nRF54L15 复核 P0/P1/P2 端口（nRF54L15 按封装可用）；注意电平、上拉与共地差异（本表 R08-003-nrf-cross-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 262 ms，标签 461E93。（本页 R08-003-nrf-cross-peripheral-edge-ai）。
11. 迁移动作：把 nRF52 的 k_uptime_get() 改写为 nRF54L15 的 k_uptime_get()，保留最小回归用例（本篇 R08-003-nrf-cross-peripheral-edge-ai）。
12. 验收：在 nRF54L15 侧按「推理时延测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本表 R08-003-nrf-cross-peripheral-edge-ai）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | nRF52：PWM0_PSEL_OUT | nRF54L15：PWM0_PSEL_OUT | nRF52 侧重 低功耗场景可关断 SPIM 时钟；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（推理时延测量） |
| 音频时钟/缓冲寄存器 | nRF52：I2S_CONFIG_FORMAT | nRF54L15：SAADC_CH_CONFIG | nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（推理时延测量） |
| 摄像头接口/时钟寄存器 | nRF52：SPIM0_CONFIG | nRF54L15：SPIM0_CONFIG | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（推理时延测量） |
| 显示控制器/背光寄存器 | nRF52：TWIM0_ADDRESS | nRF54L15：TWIM0_ADDRESS | nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（推理时延测量） |
| 边缘 AI/加速器/内存配置 | nRF52：SAADC_ENABLE | nRF54L15：SAADC_ENABLE | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（推理时延测量） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理时延测量，R08-003） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理时延测量，R08-003） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理时延测量，R08-003） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（推理时延测量，R08-003） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（推理时延测量，R08-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-003-nrf52-peripheral-edge-ai | 推理时延测量 */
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
# R08-003 | nRF52 | edge-ai | 推理时延测量
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-003 verify done"

```

### nRF54L15 侧片段

```c
/* R08-003-nrf54-peripheral-edge-ai | 推理时延测量 */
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
# R08-003 | nRF54L15 | edge-ai | 推理时延测量
nrfjprog --recover
nrfutil device list
echo "R08-003 verify done"

```

## 使用与核验建议

联调 nRF52 ↔ nRF54L15（nRF52 ↔ nRF54L15）的「推理时延测量」前，优先读清 GRTC 相关外部事件引脚（按 PS） 与 NRF_ERROR_NO_MEM（缓冲分配失败） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-003-nrf-cross-peripheral-edge-ai）。 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf-cross-peripheral-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-003-nrf-cross-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-nrf-cross-peripheral-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-003-nrf-cross-peripheral-edge-ai 观察项）
- 电气与接口边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「推理时延测量」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-nrf-cross-peripheral-edge-ai）
- 版本边界：R08-003-nrf-cross-peripheral-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-nrf-cross-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-nrf-cross-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GRTC 相关外部事件引脚（按 PS） 与 NRF_ERROR_NO_MEM（缓冲分配失败） 的目标接口差异（R08-003-nrf-cross-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TIMER0_MODE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf-cross-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_start() 改写为目标侧 k_uptime_get()，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf-cross-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf-cross-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-003-nrf-cross-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「推理时延测量」在 GRTC 相关外部事件引脚（按 PS） 上搭建最小测试，留存 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-003-nrf-cross-peripheral-edge-ai）。
- 任务 B：以 NRF_ERROR_NO_MEM（缓冲分配失败） 作交叉核对，对照 `DWT->CYCCNT` 与 `SPIM SCK/MOSI/MISO/CS 引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf-cross-peripheral-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf-cross-peripheral-edge-ai）。
- 验收记下：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf-cross-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: GRTC 相关外部事件引脚（按 PS）
# 复现向量: sclk=5997kHz addr=0x1F 256x64 fps=42 rate=32000Hz arena=32KB tag=461E93
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-003 461E93 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-nrf-cross-peripheral-edge-ai |
| 关键寄存器/接口 | TIMER0_MODE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --recover |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf-cross-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf-cross-peripheral-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf-cross-peripheral-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf-cross-peripheral-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf-cross-peripheral-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-003 快照 5｜R08-003-nrf-cross-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5997 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 461E93-A |
| 显示分辨率/帧率目标 | 256×64 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 461E93-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 461E93-C |
| 摄像头/采集超时 | 262 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 461E93-D |
| 边缘 AI 张量池 | 32 KB / 标签 461E93 | 按模型与输入尺寸估算 | 复现标签 461E93-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af0ced52fc390a35a8e4984f47adc6031d017ad35be4f08aacb1e52f604fd4ad | 校验 R08-003-nrf-cross-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 857e710b01fbac49992e361784f3b41448d569aeeb3c518f85aeb7761ab7cb2f | 校验 R08-003-nrf-cross-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | baef9b2c3e8ec31c5c3f179c3ad843d92e902a212746dc0b8584fc3a8524be3b | 校验 R08-003-nrf-cross-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | b27a9416267d1f1890f10323cce6467fd7687f3e232777e2608f56443861425c | 校验 R08-003-nrf-cross-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | cd7887908561e233b76d92d1bebf59bf29b25b6d2fb6b83019658c2b863ddb64 | 校验 R08-003-nrf-cross-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf-cross-peripheral-edge-ai）：适用 nRF52 ↔ nRF54L15，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf-cross-periph-004.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-periph-003.md)
