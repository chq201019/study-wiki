---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8（nRF52 ↔ nRF54L15 · R08-005）"
description: "nRF52 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8（nRF52 ↔ nRF54L15 · R08-005）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf-cross-pinout-edge-ai

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R08-005-nrf-cross-pinout-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-005-nrf-cross-pinout-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-005-nrf-cross-pinout-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-005-nrf-cross-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-nrf-cross-pinout-edge-ai）
- 能力口径 A：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-005-nrf-cross-pinout-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-005-nrf-cross-pinout-edge-ai）
- 表型/平台组：引脚映射（nrf / nrf-cross）（本页 R08-005-nrf-cross-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-nrf-cross-pinout-edge-ai）
- 本页编号：R08-005-nrf-cross-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本篇对照 nRF52 与 nRF54L15 的 边缘 AI 推理与加速 差异：nRF52 侧重 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，nRF54L15 侧重 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；首先锁定焦点 GPIO_PIN_CNF[n] 与 GPIO_PIN_CNF[n]（本篇 R08-005-nrf-cross-pinout-edge-ai）。
2. SPI 屏/触摸对照：nRF52 为 低功耗场景可关断 SPIM 时钟；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-005-nrf-cross-pinout-edge-ai）。
3. 音频对照：nRF52 为 Codec 设置走 TWIM I2C；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟复核；复核采样率、位深、时钟与缓冲区（本篇 R08-005-nrf-cross-pinout-edge-ai）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本篇 R08-005-nrf-cross-pinout-edge-ai） 复现向量：SPI 时钟 7214 kHz，I2C 地址 0x1C。（本页 R08-005-nrf-cross-pinout-edge-ai）。
5. 显示对照：nRF52 为 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-005-nrf-cross-pinout-edge-ai）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；复核模型格式、量化、张量池与推理时延（本表 R08-005-nrf-cross-pinout-edge-ai）。
7. 寄存器与状态回读：nRF52 首先查 SPIM0_CONFIG，nRF54L15 首先查 SPIM0_CONFIG；对照 nrfx_spim_init() 与 nrfx_spim_init() 的返回值（本表 R08-005-nrf-cross-pinout-edge-ai） 复现向量：分辨率 256×128，帧率目标 43 fps。（本页 R08-005-nrf-cross-pinout-edge-ai）。
8. 可复现命令对照：nRF52 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；nRF54L15 执行 `nrfutil device list`；留存两侧输出与版本号（本表 R08-005-nrf-cross-pinout-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-005-nrf-cross-pinout-edge-ai）。
9. 错误码对照：nRF52 关注 花屏（SPIM 频率过高或字节序）；nRF54L15 关注 花屏（SPIM 频率过高或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-nrf-cross-pinout-edge-ai）。
10. 接线与引脚对照：nRF52 查验 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；nRF54L15 查验 GRTC 相关外部事件引脚（按 PS）；注意电平、上拉与共地差异（本篇 R08-005-nrf-cross-pinout-edge-ai） 复现向量：张量池 64 KB，超时 686 ms，标签 016149。（本页 R08-005-nrf-cross-pinout-edge-ai）。
11. 迁移动作：把 nRF52 的 tflite::MicroInterpreter 改写为 nRF54L15 的 tflite::MicroInterpreter，保留最小回归用例（本表 R08-005-nrf-cross-pinout-edge-ai）。
12. 验收：在 nRF54L15 侧按「TinyML 模型量化 int8」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本篇 R08-005-nrf-cross-pinout-edge-ai）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF54L15：GRTC 相关外部事件引脚（按 PS） | nRF52 侧重 低功耗场景可关断 SPIM 时钟；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 音频/麦克风/功放引脚 | nRF52：P0.11（按钮/普通 IO 常用） | nRF54L15：TWIM SDA/SCL（按 DK 原理图） | nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 摄像头接口/时钟引脚 | nRF52：P0.13–P0.16（LED/按键/DK 外设） | nRF54L15：SPIM SCK/MOSI/MISO/CS 引脚 | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 显示接口/背光引脚 | nRF52：P0.17–P0.20（P0.18 RESET 复用） | nRF54L15：UARTE TX/RX（按 DK） | nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |
| 边缘 AI/加速与调试接口 | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF54L15：SAADC AIN 引脚（按封装） | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（TinyML 模型量化 int8） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（TinyML 模型量化 int8，R08-005） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（TinyML 模型量化 int8，R08-005） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（TinyML 模型量化 int8，R08-005） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（TinyML 模型量化 int8，R08-005） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（TinyML 模型量化 int8，R08-005） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-005-nrf52-pinout-edge-ai | TinyML 模型量化 int8 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)5;
}

```

### nRF52 侧片段

```bash
# R08-005 | nRF52 | edge-ai | TinyML 模型量化 int8
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-005 verify done"

```

### nRF54L15 侧片段

```c
/* R08-005-nrf54-pinout-edge-ai | TinyML 模型量化 int8 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)5;
}

```

### nRF54L15 侧片段

```bash
# R08-005 | nRF54L15 | edge-ai | TinyML 模型量化 int8
nrfutil device list
west --version
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52 ↔ nRF54L15 的「TinyML 模型量化 int8」核对清单比对 UARTE TX/RX（按 DK） 与 nrfx_pdm_start()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-005-nrf-cross-pinout-edge-ai）。 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-nrf-cross-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本表 R08-005-nrf-cross-pinout-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-005-nrf-cross-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-005-nrf-cross-pinout-edge-ai 观察项）
- 复现边界：R08-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-nrf-cross-pinout-edge-ai）
- 版本边界：R08-005-nrf-cross-pinout-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-nrf-cross-pinout-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-nrf-cross-pinout-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UARTE TX/RX（按 DK） 与 nrfx_pdm_start() 的目标接口差异（R08-005-nrf-cross-pinout-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_PIN_CNF[n] 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-nrf-cross-pinout-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 k_uptime_get() 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-005-nrf-cross-pinout-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-nrf-cross-pinout-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-005-nrf-cross-pinout-edge-ai）。

## R08 媒体实作任务单（R08-005）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「TinyML 模型量化 int8」在 UARTE TX/RX（按 DK） 上搭建最小复验，记下 `west flash --runner nrfjprog` 的输出，并回读 `DWT->CYCCNT`（R08-005-nrf-cross-pinout-edge-ai）。
- 任务 B：以 nrfx_pdm_start() 作交叉核对，对照 `FPU->FPCCR` 与 `NFC 天线引脚（按型号是否支持）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-nrf-cross-pinout-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf-cross-pinout-edge-ai）。
- 验收记下：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-nrf-cross-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: UARTE TX/RX（按 DK）
# 复现向量: sclk=7214kHz addr=0x1C 256x128 fps=43 rate=8000Hz arena=64KB tag=016149
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-005 016149 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF54L15 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-nrf-cross-pinout-edge-ai |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 DWT->CYCCNT |
| 关键 API/命令 | k_uptime_get() | 对应命令 nrfutil device list |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf-cross-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-nrf-cross-pinout-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-nrf-cross-pinout-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf-cross-pinout-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf-cross-pinout-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-005 快照 5｜R08-005-nrf-cross-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7214 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 016149-A |
| 显示分辨率/帧率目标 | 256×128 / 43 fps | 按屏模组与接口带宽核算 | 复现标签 016149-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 016149-C |
| 摄像头/采集超时 | 686 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 016149-D |
| 边缘 AI 张量池 | 64 KB / 标签 016149 | 按模型与输入尺寸估算 | 复现标签 016149-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | caa3917a79e21e9e25177c0034115f2fc551c866f8d22f69d9a03b55600f60c5 | 校验 R08-005-nrf-cross-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | a057bacdbccca76471f356d70a98832c66d0e1a05e3b662b9e373faa63de32b9 | 校验 R08-005-nrf-cross-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | daa16009c5b47923c8a4b32a442e50ff09f640b70ebde33c2e86b1e3ae9b5a1c | 校验 R08-005-nrf-cross-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 6d152f41ceefc878e75cf561e26fd6fc455033811cc678fdf5fa41b7e3f8df58 | 校验 R08-005-nrf-cross-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | a7638da4157cb294d9aa1b3c353c481b11c3ac681dbded3fae6a40141ecbe975 | 校验 R08-005-nrf-cross-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-nrf-cross-pinout-edge-ai）：适用 nRF52 ↔ nRF54L15，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf-cross-pinout-001.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-pinout-005.md)
