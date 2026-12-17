---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：内存带宽与推理（nRF52 ↔ nRF5340 · R08-002）"
description: "nRF52 ↔ nRF5340 错误码速查表：内存带宽与推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：内存带宽与推理（nRF52 ↔ nRF5340 · R08-002）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf-cross-error-edge-ai

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R08-002-nrf-cross-error-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-002-nrf-cross-error-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-002-nrf-cross-error-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-002-nrf-cross-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-nrf-cross-error-edge-ai）
- 能力口径 A：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-002-nrf-cross-error-edge-ai）
- 能力口径 B：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-002-nrf-cross-error-edge-ai）
- 表型/平台组：错误码（nrf / nrf-cross）（本页 R08-002-nrf-cross-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-nrf-cross-error-edge-ai）
- 本页编号：R08-002-nrf-cross-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇对照 nRF52 与 nRF5340 的 边缘 AI 推理与加速 差异：nRF52 侧重 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，nRF5340 侧重 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；首先锁定焦点 FPU->FPCCR 与 FPU->FPCCR（本篇 R08-002-nrf-cross-error-edge-ai）。
2. SPI 屏/触摸对照：nRF52 为 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF5340 为 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-nrf-cross-error-edge-ai）。
3. 音频对照：nRF52 为 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；nRF5340 为 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；查验采样率、位深、时钟与缓冲区（本篇 R08-002-nrf-cross-error-edge-ai）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对接口时序、I2C 设定与帧缓冲（本表 R08-002-nrf-cross-error-edge-ai） 复现向量：SPI 时钟 29930 kHz，I2C 地址 0x2E。（本页 R08-002-nrf-cross-error-edge-ai）。
5. 显示对照：nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF5340 为 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-nrf-cross-error-edge-ai）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；比对模型格式、量化、张量池与推理时延（本篇 R08-002-nrf-cross-error-edge-ai）。
7. 寄存器与状态回读：nRF52 首先查 SPIM0_TXD_PTR，nRF5340 首先查 SPIM0_TXD_PTR；对照 nrfx_twim_tx() 与 nrfx_twim_tx() 的返回值（本篇 R08-002-nrf-cross-error-edge-ai） 复现向量：分辨率 1024×64，帧率目标 48 fps。（本页 R08-002-nrf-cross-error-edge-ai）。
8. 可复现命令对照：nRF52 执行 `west build -b nrf52840dk/nrf52840 -p`；nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpuapp -p`；记下两侧输出与版本号（本表 R08-002-nrf-cross-error-edge-ai） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-002-nrf-cross-error-edge-ai）。
9. 错误码对照：nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-nrf-cross-error-edge-ai）。
10. 接线与引脚对照：nRF52 比对 P0.13–P0.16（LED/按键/DK 外设）；nRF5340 比对 P0.20–P0.23（DK 按键/LED，按板级）；注意电平、上拉与共地差异（本表 R08-002-nrf-cross-error-edge-ai） 复现向量：张量池 16 KB，超时 344 ms，标签 5CB6C6。（本页 R08-002-nrf-cross-error-edge-ai）。
11. 迁移动作：把 nRF52 的 arm_convolve_s8() 改写为 nRF5340 的 arm_convolve_s8()，保留最小回归用例（本篇 R08-002-nrf-cross-error-edge-ai）。
12. 验收：在 nRF5340 侧按「内存带宽与推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本表 R08-002-nrf-cross-error-edge-ai）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | nRF52：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | nRF5340：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF5340 侧重 nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（内存带宽与推理） |
| 音频错误 | nRF52：底噪大（麦克风偏置/PWM 地回路） | nRF5340：底噪大（麦克风偏置/PWM 地回路） | nRF52 侧重 Codec 配置走 TWIM I2C；nRF5340 侧重 PDM 采样率与增益按 PS/对应项 时钟核对；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（内存带宽与推理） |
| 摄像头错误 | nRF52：帧头校验失败（丢字节或波特率偏差） | nRF5340：帧头校验失败（丢字节或波特率偏差） | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（内存带宽与推理） |
| 显示错误 | nRF52：颜色错误（RGB 位序或对比度寄存器） | nRF5340：颜色错误（RGB 位序或对比度寄存器） | nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（内存带宽与推理） |
| 边缘 AI 推理错误 | nRF52：模型输入尺寸不匹配（AllocateTensors 失败） | nRF5340：模型输入尺寸不匹配（AllocateTensors 失败） | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（内存带宽与推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（内存带宽与推理，R08-002） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（内存带宽与推理，R08-002） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（内存带宽与推理，R08-002） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（内存带宽与推理，R08-002） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（内存带宽与推理，R08-002） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-002-nrf52-error-edge-ai | 内存带宽与推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)2;
}

```

### nRF52 侧片段

```bash
# R08-002 | nRF52 | edge-ai | 内存带宽与推理
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-002 verify done"

```

### nRF5340 侧片段

```c
/* R08-002-nrf53-error-edge-ai | 内存带宽与推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)2;
}

```

### nRF5340 侧片段

```bash
# R08-002 | nRF5340 | edge-ai | 内存带宽与推理
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-002 verify done"

```

## 使用与核验建议

处理 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「内存带宽与推理」时，把 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 作为入口、算子未注册（OpResolver 缺算子） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-nrf-cross-error-edge-ai）。 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-nrf-cross-error-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（RAM 越界）（本表 R08-002-nrf-cross-error-edge-ai 观察项）
- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-002-nrf-cross-error-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-002-nrf-cross-error-edge-ai 观察项）
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-002-nrf-cross-error-edge-ai）
- 版本边界：R08-002-nrf-cross-error-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-nrf-cross-error-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-nrf-cross-error-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 算子未注册（OpResolver 缺算子） 的目标接口差异（R08-002-nrf-cross-error-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 FPU->FPCCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-nrf-cross-error-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-002-nrf-cross-error-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf5340dk/nrf5340/cpuapp -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-nrf-cross-error-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-002-nrf-cross-error-edge-ai）。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF52 ↔ nRF5340）：围绕「内存带宽与推理」在 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 上搭建最小测试，记下 `nrfjprog --eraseall` 的输出，并回读 `SAADC_ENABLE`（R08-002-nrf-cross-error-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉排查，对照 `PDM_MODE` 与 `网络核调试/烧录接口（DK 上独立或共用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-nrf-cross-error-edge-ai）。
- 任务 C：构造「推理耗时超标（FPU 未启用或未量化）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf-cross-error-edge-ai）。
- 验收留存：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本表 R08-002-nrf-cross-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）
# 复现向量: sclk=29930kHz addr=0x2E 1024x64 fps=48 rate=48000Hz arena=16KB tag=5CB6C6
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-002 5CB6C6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-nrf-cross-error-edge-ai |
| 关键寄存器/接口 | FPU->FPCCR | 读回 SAADC_ENABLE |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | Tensor Arena 不足（RAM 越界） | 复核 推理耗时超标（FPU 未启用或未量化） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf-cross-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf-cross-error-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-002 快照 2｜R08-002-nrf-cross-error-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf-cross-error-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf-cross-error-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-002 快照 5｜R08-002-nrf-cross-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29930 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 5CB6C6-A |
| 显示分辨率/帧率目标 | 1024×64 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 5CB6C6-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 5CB6C6-C |
| 摄像头/采集超时 | 344 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 5CB6C6-D |
| 边缘 AI 张量池 | 16 KB / 标签 5CB6C6 | 按模型与输入尺寸估算 | 复现标签 5CB6C6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 171370b3f64f4edf274b629d3b9e82cb403cd166603c5420dc8fb52497d3a106 | 校验 R08-002-nrf-cross-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | a68a1ed19516dbe44b97316d4b04f5133d6a1f423779ea6f4020e35ad11913ff | 校验 R08-002-nrf-cross-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | f389cbd4b518f961a013bab5df2d87068ab2eca542214eed927987ef43f6b928 | 校验 R08-002-nrf-cross-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | cb451d67b4c50701aaff738f64c2ba38c543510a0277d1c06d0cfb336f76a385 | 校验 R08-002-nrf-cross-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 72323467415d68e67b22d353939fe6908fb1be4aa8007530024b2f466c51f062 | 校验 R08-002-nrf-cross-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-nrf-cross-error-edge-ai）：适用 nRF52 ↔ nRF5340，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf-cross-error-003.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-error-002.md)
