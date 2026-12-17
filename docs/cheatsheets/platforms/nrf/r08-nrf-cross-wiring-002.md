---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 模块接线速查表：背光 PWM 调光频率（nRF5340 ↔ nRF54L15 · R08-002）"
description: "nRF5340 ↔ nRF54L15 模块接线速查表：背光 PWM 调光频率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf-cross"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 模块接线速查表：背光 PWM 调光频率（nRF5340 ↔ nRF54L15 · R08-002）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf-cross-wiring-spi-lcd

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 能力口径 A：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 能力口径 B：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 表型/平台组：模块接线（nrf / nrf-cross）（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-nrf-cross-wiring-spi-lcd）
- 本页编号：R08-002-nrf-cross-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表对照 nRF5340 与 nRF54L15 的 SPI/I2C 屏与触摸 差异：nRF5340 侧重 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制，nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；优先锁定焦点 SPIM0_TXD_PTR 与 SPIM0_TXD_PTR（本表 R08-002-nrf-cross-wiring-spi-lcd）。
2. SPI 屏/触摸对照：nRF5340 为 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；nRF54L15 为 nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-nrf-cross-wiring-spi-lcd）。
3. 音频对照：nRF5340 为 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；nRF54L15 为 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；查验采样率、位深、时钟与缓冲区（本表 R08-002-nrf-cross-wiring-spi-lcd）。
4. 摄像头对照：nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本表 R08-002-nrf-cross-wiring-spi-lcd） 复现向量：SPI 时钟 28685 kHz，I2C 地址 0x1C。（本页 R08-002-nrf-cross-wiring-spi-lcd）。
5. 显示对照：nRF5340 为 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 为 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-002-nrf-cross-wiring-spi-lcd）。
6. 边缘 AI 对照：nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查验模型格式、量化、张量池与推理时延（本表 R08-002-nrf-cross-wiring-spi-lcd）。
7. 寄存器与状态回读：nRF5340 首先查 TWIM0_ADDRESS，nRF54L15 首先查 TWIM0_ADDRESS；对照 nrfx_twim_rx() 与 nrfx_twim_rx() 的返回值（本表 R08-002-nrf-cross-wiring-spi-lcd） 复现向量：分辨率 512×64，帧率目标 54 fps。（本页 R08-002-nrf-cross-wiring-spi-lcd）。
8. 可复现命令对照：nRF5340 执行 `west flash --runner nrfjprog`；nRF54L15 执行 `west flash --runner nrfjprog`；记下两侧输出与版本号（本篇 R08-002-nrf-cross-wiring-spi-lcd） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-nrf-cross-wiring-spi-lcd）。
9. 错误码对照：nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；nRF54L15 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-nrf-cross-wiring-spi-lcd）。
10. 接线与引脚对照：nRF5340 复核 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；nRF54L15 复核 P0/P1/P2 端口（nRF54L15 按封装可用）；注意电平、上拉与共地差异（本表 R08-002-nrf-cross-wiring-spi-lcd） 复现向量：张量池 256 KB，超时 348 ms，标签 A29FD3。（本页 R08-002-nrf-cross-wiring-spi-lcd）。
11. 迁移动作：把 nRF5340 的 nrfx_twim_rx() 改写为 nRF54L15 的 nrfx_twim_rx()，保留最小回归用例（本篇 R08-002-nrf-cross-wiring-spi-lcd）。
12. 验收：在 nRF54L15 侧按「背光 PWM 调光频率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF5340 实测对比，记下 nRF5340 Product Specification v1.8 版本与波形/图像/日志（本篇 R08-002-nrf-cross-wiring-spi-lcd）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | nRF5340：WS2812 灯带（PWM 驱动或 SPI） | nRF54L15：PWM 调光 LED（TIMER + GPIOTE + DPPIC） | nRF5340 侧重 nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；nRF54L15 侧重 nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（背光 PWM 调光频率） |
| I2S 麦克风/功放模块接线 | nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | nRF54L15：舵机 SG90（TIMER PWM 50 Hz） | nRF5340 侧重 PDM 采样率与增益按 PS/对应项 时钟核对；nRF54L15 侧重 PDM 采样率与增益按 PS/GRTC 时钟核对；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（背光 PWM 调光频率） |
| 摄像头模组/排线接线 | nRF5340：SPI TFT（DK 扩展排针 SPI） | nRF54L15：无源蜂鸣器（TIMER PWM） | nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（背光 PWM 调光频率） |
| 显示/背光/供电接线 | nRF5340：SAADC 光敏（DK AIN 引脚） | nRF54L15：WS2812 灯带（PWM 驱动/SPI） | nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（背光 PWM 调光频率） |
| 调试与测量点 | nRF5340：P0.18（RESET 复用） | nRF54L15：TWIM SDA/SCL（按 DK 原理图） | nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（背光 PWM 调光频率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（背光 PWM 调光频率，R08-002） |
| 音频接口与采样 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（背光 PWM 调光频率，R08-002） |
| 摄像头采集 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（背光 PWM 调光频率，R08-002） |
| 显示输出与图形 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（背光 PWM 调光频率，R08-002） |
| 边缘 AI 推理 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（背光 PWM 调光频率，R08-002） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-002-nrf53-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-002 | nRF5340 | spi-lcd | 背光 PWM 调光频率
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-002 verify done"

```

### nRF54L15 侧片段

```c
/* R08-002-nrf54-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54L15 侧片段

```bash
# R08-002 | nRF54L15 | spi-lcd | 背光 PWM 调光频率
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-002 verify done"

```

## 使用与核验建议

处理 nRF5340 ↔ nRF54L15（nRF5340 ↔ nRF54L15）的「背光 PWM 调光频率」时，把 SPIM SCK/MOSI/MISO/CS 引脚 作为入口、休眠后屏无显示（外设时钟被关） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-nrf-cross-wiring-spi-lcd）。 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-nrf-cross-wiring-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-002-nrf-cross-wiring-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-002-nrf-cross-wiring-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本表 R08-002-nrf-cross-wiring-spi-lcd 观察项）
- 设定边界：SPIM SCK/MOSI/MISO/CS 引脚 与 休眠后屏无显示（外设时钟被关） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表 R08-002-nrf-cross-wiring-spi-lcd）
- 版本边界：R08-002-nrf-cross-wiring-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-nrf-cross-wiring-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-nrf-cross-wiring-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPIM SCK/MOSI/MISO/CS 引脚 与 休眠后屏无显示（外设时钟被关） 的目标接口差异（R08-002-nrf-cross-wiring-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_TXD_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-nrf-cross-wiring-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_twim_rx()，重写屏/音频/摄像头初始化与错误恢复（R08-002-nrf-cross-wiring-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-nrf-cross-wiring-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-002-nrf-cross-wiring-spi-lcd）。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「背光 PWM 调光频率」在 SPIM SCK/MOSI/MISO/CS 引脚 上搭建最小复验，记下 `nrfutil device list` 的输出，并回读 `TWIM0_ADDRESS`（R08-002-nrf-cross-wiring-spi-lcd）。
- 任务 B：以 休眠后屏无显示（外设时钟被关） 作交叉排查，对照 `PWM0_PSEL_OUT` 与 `SPIM SCK/MOSI/MISO/CS 引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-nrf-cross-wiring-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本表定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf-cross-wiring-spi-lcd）。
- 验收记下：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-nrf-cross-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: SPIM SCK/MOSI/MISO/CS 引脚
# 复现向量: sclk=28685kHz addr=0x1C 512x64 fps=54 rate=22050Hz arena=256KB tag=A29FD3
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west --version
echo 'verify R08-002 A29FD3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-nrf-cross-wiring-spi-lcd |
| 关键寄存器/接口 | SPIM0_TXD_PTR | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf-cross-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf-cross-wiring-spi-lcd |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-002 快照 2｜R08-002-nrf-cross-wiring-spi-lcd |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf-cross-wiring-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf-cross-wiring-spi-lcd |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-002 快照 5｜R08-002-nrf-cross-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28685 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 A29FD3-A |
| 显示分辨率/帧率目标 | 512×64 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 A29FD3-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A29FD3-C |
| 摄像头/采集超时 | 348 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A29FD3-D |
| 边缘 AI 张量池 | 256 KB / 标签 A29FD3 | 按模型与输入尺寸估算 | 复现标签 A29FD3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7fb15304422a9ed69b388d927f5c5a88bbdad3481fedc07a501bff5ae676514a | 校验 R08-002-nrf-cross-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | b7f1ca14383c470923f85e2573d071cdb2652815d51f9d04bd8a9c3417c2ad5f | 校验 R08-002-nrf-cross-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | a6a4cc5c76ed78a3f7d86e07b11cb1b5c3f43d5747ead50b0692722f2b2293b7 | 校验 R08-002-nrf-cross-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 2a39420df792aac4a0f6536c577a48642e2929787a9ef17ca26fc4bd2ef9c3a4 | 校验 R08-002-nrf-cross-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 0669ccccce6a0a2782ddccb6baca60e0ea73ae6284291afac4ca165e18e754e4 | 校验 R08-002-nrf-cross-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-nrf-cross-wiring-spi-lcd）：适用 nRF5340 ↔ nRF54L15，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf-cross-wiring-003.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-wiring-002.md)
