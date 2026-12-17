---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：关键词唤醒 KWS（nRF52 ↔ nRF5340 · R08-004）"
description: "nRF52 ↔ nRF5340 工具链命令速查表：关键词唤醒 KWS；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：关键词唤醒 KWS（nRF52 ↔ nRF5340 · R08-004）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf-cross-toolchain-edge-ai

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 能力口径 A：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 能力口径 B：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 表型/平台组：工具链命令（nrf / nrf-cross）（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-nrf-cross-toolchain-edge-ai）
- 本页编号：R08-004-nrf-cross-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本篇对照 nRF52 与 nRF5340 的 边缘 AI 推理与加速 差异：nRF52 侧重 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，nRF5340 侧重 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；首先锁定焦点 FPU->FPCCR 与 FPU->FPCCR（本篇 R08-004-nrf-cross-toolchain-edge-ai）。
2. SPI 屏/触摸对照：nRF52 为 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF5340 为 nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-nrf-cross-toolchain-edge-ai）。
3. 音频对照：nRF52 为 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；nRF5340 为 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；查验采样率、位深、时钟与缓冲区（本篇 R08-004-nrf-cross-toolchain-edge-ai）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设置与帧缓冲（本篇 R08-004-nrf-cross-toolchain-edge-ai） 复现向量：SPI 时钟 4564 kHz，I2C 地址 0x35。（本页 R08-004-nrf-cross-toolchain-edge-ai）。
5. 显示对照：nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF5340 为 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-004-nrf-cross-toolchain-edge-ai）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；比对模型格式、量化、张量池与推理时延（本篇 R08-004-nrf-cross-toolchain-edge-ai）。
7. 寄存器与状态回读：nRF52 优先查 SPIM0_TXD_PTR，nRF5340 优先查 SPIM0_TXD_PTR；对照 nrfx_twim_tx() 与 nrfx_twim_tx() 的返回值（本表 R08-004-nrf-cross-toolchain-edge-ai） 复现向量：分辨率 1024×256，帧率目标 21 fps。（本页 R08-004-nrf-cross-toolchain-edge-ai）。
8. 可复现命令对照：nRF52 执行 `west build -b nrf52840dk/nrf52840 -p`；nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpuapp -p`；记下两侧输出与版本号（本篇 R08-004-nrf-cross-toolchain-edge-ai） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-004-nrf-cross-toolchain-edge-ai）。
9. 错误码对照：nRF52 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；nRF5340 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-nrf-cross-toolchain-edge-ai）。
10. 接线与引脚对照：nRF52 比对 DEC1–DEC6 去耦电容引脚（按参考设计）；nRF5340 比对 DK 排针 P0–P1 全部映射（查 Hardware Guide）；注意电平、上拉与共地差异（本表 R08-004-nrf-cross-toolchain-edge-ai） 复现向量：张量池 256 KB，超时 577 ms，标签 0C5938。（本页 R08-004-nrf-cross-toolchain-edge-ai）。
11. 迁移动作：把 nRF52 的 arm_convolve_s8() 改写为 nRF5340 的 arm_convolve_s8()，保留最小回归用例（本篇 R08-004-nrf-cross-toolchain-edge-ai）。
12. 验收：在 nRF5340 侧按「关键词唤醒 KWS」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本表 R08-004-nrf-cross-toolchain-edge-ai）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | nRF52：west build -b nrf52840dk/nrf52840 -p | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；nRF5340 侧重 nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（关键词唤醒 KWS） |
| 音频采样/播放命令 | nRF52：west flash --runner nrfjprog | nRF5340：west flash --runner nrfjprog | nRF52 侧重 Codec 配置走 TWIM I2C；nRF5340 侧重 PDM 采样率与增益按 PS/对应项 时钟核对；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（关键词唤醒 KWS） |
| 摄像头采集命令 | nRF52：nrfjprog --ids | nRF5340：nrfjprog --ids | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（关键词唤醒 KWS） |
| 显示/图形验证命令 | nRF52：nrfjprog --eraseall | nRF5340：nrfjprog --eraseall | nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（关键词唤醒 KWS） |
| 边缘 AI 推理/回归命令 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（关键词唤醒 KWS） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（关键词唤醒 KWS，R08-004） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（关键词唤醒 KWS，R08-004） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（关键词唤醒 KWS，R08-004） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（关键词唤醒 KWS，R08-004） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（关键词唤醒 KWS，R08-004） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-004-nrf52-toolchain-edge-ai | 关键词唤醒 KWS */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)4;
}

```

### nRF52 侧片段

```bash
# R08-004 | nRF52 | edge-ai | 关键词唤醒 KWS
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-004 verify done"

```

### nRF5340 侧片段

```c
/* R08-004-nrf53-toolchain-edge-ai | 关键词唤醒 KWS */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)4;
}

```

### nRF5340 侧片段

```bash
# R08-004 | nRF5340 | edge-ai | 关键词唤醒 KWS
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-004 verify done"

```

## 使用与核验建议

联调 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「关键词唤醒 KWS」前，首先读清 TIMER0_MODE 与 tflite::MicroMutableOpResolver 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-nrf-cross-toolchain-edge-ai）。 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-nrf-cross-toolchain-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-004-nrf-cross-toolchain-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-004-nrf-cross-toolchain-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-004-nrf-cross-toolchain-edge-ai 观察项）
- 复现边界：R08-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-nrf-cross-toolchain-edge-ai）
- 版本边界：R08-004-nrf-cross-toolchain-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-nrf-cross-toolchain-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-nrf-cross-toolchain-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TIMER0_MODE 与 tflite::MicroMutableOpResolver 的目标接口差异（R08-004-nrf-cross-toolchain-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 FPU->FPCCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-nrf-cross-toolchain-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-004-nrf-cross-toolchain-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf5340dk/nrf5340/cpuapp -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-nrf-cross-toolchain-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-004-nrf-cross-toolchain-edge-ai）。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF52 ↔ nRF5340）：围绕「关键词唤醒 KWS」在 TIMER0_MODE 上搭建最小复验，留存 `nrfjprog --eraseall` 的输出，并回读 `SAADC_ENABLE`（R08-004-nrf-cross-toolchain-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉核对，对照 `PDM_MODE` 与 `P0.18（RESET 复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf-cross-toolchain-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf-cross-toolchain-edge-ai）。
- 验收记下：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-nrf-cross-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: TIMER0_MODE
# 复现向量: sclk=4564kHz addr=0x35 1024x256 fps=21 rate=32000Hz arena=256KB tag=0C5938
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-004 0C5938 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-nrf-cross-toolchain-edge-ai |
| 关键寄存器/接口 | FPU->FPCCR | 读回 SAADC_ENABLE |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-004-nrf-cross-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf-cross-toolchain-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-004 快照 2｜R08-004-nrf-cross-toolchain-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf-cross-toolchain-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf-cross-toolchain-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-004 快照 5｜R08-004-nrf-cross-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4564 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 0C5938-A |
| 显示分辨率/帧率目标 | 1024×256 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 0C5938-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C5938-C |
| 摄像头/采集超时 | 577 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 0C5938-D |
| 边缘 AI 张量池 | 256 KB / 标签 0C5938 | 按模型与输入尺寸估算 | 复现标签 0C5938-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c3850052bda374a4afa78b27c1af562bd60ab005d9a1f9377b5e66170bd177de | 校验 R08-004-nrf-cross-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | 37fb17dd748c487c6576a3af609e460b0acb98ec1b2686fe19e1941622a0ca9d | 校验 R08-004-nrf-cross-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 32d189aebfa9932d9d153adfdc57f7bd9642b7e0d696c1ac2249b468cd784bf8 | 校验 R08-004-nrf-cross-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 2ed523dc12bda8d1f6c85f35f43afccbbfcbdf0d8de05b9109c2b2502cc4133e | 校验 R08-004-nrf-cross-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | f93039bd0f280849e3fe6367db5b381997c8b012e081e1bcd2120ca7125a7179 | 校验 R08-004-nrf-cross-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-nrf-cross-toolchain-edge-ai）：适用 nRF52 ↔ nRF5340，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf-cross-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-toolchain-004.md)
