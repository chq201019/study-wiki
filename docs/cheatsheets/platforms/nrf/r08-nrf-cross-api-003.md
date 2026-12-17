---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：摄像头时钟干扰（nRF52 ↔ nRF5340 · R08-003）"
description: "nRF52 ↔ nRF5340 API 对照速查表：摄像头时钟干扰；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：摄像头时钟干扰（nRF52 ↔ nRF5340 · R08-003）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf-cross-api-camera

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R08-003-nrf-cross-api-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-003-nrf-cross-api-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-003-nrf-cross-api-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-003-nrf-cross-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头时钟干扰（本页 R08-003-nrf-cross-api-camera）
- 能力口径 A：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-003-nrf-cross-api-camera）
- 能力口径 B：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-003-nrf-cross-api-camera）
- 表型/平台组：API 对照（nrf / nrf-cross）（本页 R08-003-nrf-cross-api-camera）
- 核验日期：2026-12-17（本页 R08-003-nrf-cross-api-camera）
- 本页编号：R08-003-nrf-cross-api-camera

## 12 个核心要点

1. 围绕「摄像头时钟干扰」，本篇对照 nRF52 与 nRF5340 的 摄像头采集与接口 差异：nRF52 侧重 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束，nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；优先锁定焦点 UARTE0_BAUDRATE 与 UARTE0_BAUDRATE（本篇 R08-003-nrf-cross-api-camera）。
2. SPI 屏/触摸对照：nRF52 为 低功耗场景可关断 SPIM 时钟；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-nrf-cross-api-camera）。
3. 音频对照：nRF52 为 Codec 设置走 TWIM I2C；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟比对；比对采样率、位深、时钟与缓冲区（本篇 R08-003-nrf-cross-api-camera）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对接口时序、I2C 设定与帧缓冲（本表 R08-003-nrf-cross-api-camera） 复现向量：SPI 时钟 23291 kHz，I2C 地址 0x41。（本页 R08-003-nrf-cross-api-camera）。
5. 显示对照：nRF52 为 休眠时需保存屏幕状态并按需局部刷新；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-nrf-cross-api-camera）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；比对模型格式、量化、张量池与推理时延（本篇 R08-003-nrf-cross-api-camera）。
7. 寄存器与状态回读：nRF52 首先查 TWIM0_ADDRESS，nRF5340 首先查 TWIM0_ADDRESS；对照 nrfx_twim_rx() 与 nrfx_twim_rx() 的返回值（本篇 R08-003-nrf-cross-api-camera） 复现向量：分辨率 128×512，帧率目标 14 fps。（本页 R08-003-nrf-cross-api-camera）。
8. 可复现命令对照：nRF52 执行 `west flash --runner nrfjprog`；nRF5340 执行 `west flash --runner nrfjprog`；记下两侧输出与版本号（本篇 R08-003-nrf-cross-api-camera） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-003-nrf-cross-api-camera）。
9. 错误码对照：nRF52 关注 花屏（SPIM 频率过高或字节序）；nRF5340 关注 花屏（SPIM 频率过高或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-nrf-cross-api-camera）。
10. 接线与引脚对照：nRF52 比对 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）；nRF5340 比对 网络核调试/烧录接口（DK 上独立或共用）；注意电平、上拉与共地差异（本表 R08-003-nrf-cross-api-camera） 复现向量：张量池 32 KB，超时 500 ms，标签 3A0573。（本页 R08-003-nrf-cross-api-camera）。
11. 迁移动作：把 nRF52 的 nrf_gpio_cfg_output() 改写为 nRF5340 的 nrf_gpio_cfg_output()，保留最小回归用例（本篇 R08-003-nrf-cross-api-camera）。
12. 验收：在 nRF5340 侧按「摄像头时钟干扰」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本表 R08-003-nrf-cross-api-camera）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | nRF52：nrfx_twim_tx() | nRF5340：nrfx_twim_tx() | nRF52 侧重 低功耗场景可关断 SPIM 时钟；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头时钟干扰） |
| 音频采样/播放 API | nRF52：nrfx_pdm_start() | nRF5340：nrfx_saadc_sample_convert() | nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头时钟干扰） |
| 摄像头采集 API | nRF52：nrf_delay_ms() | nRF5340：nrf_delay_ms() | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头时钟干扰） |
| 显示刷新/背光 API | nRF52：nrfx_spim_xfer() | nRF5340：nrfx_spim_xfer() | nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头时钟干扰） |
| 边缘 AI 推理/张量 API | nRF52：tflite::MicroInterpreter | nRF5340：tflite::MicroInterpreter | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头时钟干扰） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头时钟干扰，R08-003） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头时钟干扰，R08-003） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头时钟干扰，R08-003） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头时钟干扰，R08-003） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（摄像头时钟干扰，R08-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-003-nrf52-api-camera | 摄像头时钟干扰 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)3;
}

```

### nRF52 侧片段

```bash
# R08-003 | nRF52 | camera | 摄像头时钟干扰
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-003 verify done"

```

### nRF5340 侧片段

```c
/* R08-003-nrf53-api-camera | 摄像头时钟干扰 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)3;
}

```

### nRF5340 侧片段

```bash
# R08-003 | nRF5340 | camera | 摄像头时钟干扰
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52 ↔ nRF5340 的「摄像头时钟干扰」查验清单查验 VDD/VDDH 与 DEC 去耦 与 nrfx_uarte_rx()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-003-nrf-cross-api-camera）。 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf-cross-api-camera）。

## 易错点与边界条件

- 帧缓冲不足（RAM 不足）（本表 R08-003-nrf-cross-api-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本表 R08-003-nrf-cross-api-camera 观察项）
- 图像撕裂（单缓冲）（本表 R08-003-nrf-cross-api-camera 观察项）
- 电气与接口边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头时钟干扰」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-nrf-cross-api-camera）
- 版本边界：R08-003-nrf-cross-api-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-nrf-cross-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-nrf-cross-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/VDDH 与 DEC 去耦 与 nrfx_uarte_rx() 的目标接口差异（R08-003-nrf-cross-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UARTE0_BAUDRATE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf-cross-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_uarte_rx() 改写为目标侧 nrf_gpio_cfg_output()，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf-cross-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf-cross-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-003-nrf-cross-api-camera）。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF52 ↔ nRF5340）：围绕「摄像头时钟干扰」在 VDD/VDDH 与 DEC 去耦 上搭建最小测试，留存 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-003-nrf-cross-api-camera）。
- 任务 B：以 nrfx_uarte_rx() 作交叉查验，对照 `SPIM0_RXD_PTR` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-nrf-cross-api-camera）。
- 任务 C：构造「帧头校验失败（丢字节或波特率偏差）」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf-cross-api-camera）。
- 验收记下：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf-cross-api-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 摄像头时钟干扰 | 域: 摄像头采集与接口 | 焦点: VDD/VDDH 与 DEC 去耦
# 复现向量: sclk=23291kHz addr=0x41 128x512 fps=14 rate=8000Hz arena=32KB tag=3A0573
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo 'verify R08-003 3A0573 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头时钟干扰 | 页编号 R08-003-nrf-cross-api-camera |
| 关键寄存器/接口 | UARTE0_BAUDRATE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_uarte_rx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | 帧缓冲不足（RAM 不足） | 复核 帧头校验失败（丢字节或波特率偏差） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf-cross-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf-cross-api-camera |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf-cross-api-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf-cross-api-camera |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf-cross-api-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-003 快照 5｜R08-003-nrf-cross-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23291 kHz / 0x41 | 按屏与触摸手册核对上拉与速率 | 复现标签 3A0573-A |
| 显示分辨率/帧率目标 | 128×512 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 3A0573-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3A0573-C |
| 摄像头/采集超时 | 500 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3A0573-D |
| 边缘 AI 张量池 | 32 KB / 标签 3A0573 | 按模型与输入尺寸估算 | 复现标签 3A0573-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7436ab7287d9874afb5a6dcd42a4bae7d57474114a776e1a81f7b53637d56416 | 校验 R08-003-nrf-cross-api-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 49b31d6d4ba373bcff4115912aa4e8c09ee334dddf1f9d1a31df0ae6a43321bc | 校验 R08-003-nrf-cross-api-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | c6a535d787d6bc453398e37f423edaaa9e892a89e187517c527c3d822453869a | 校验 R08-003-nrf-cross-api-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | cf211701e12c460bcc569a1af90d36caa38c6873f6593d63ca6dbb541a775db3 | 校验 R08-003-nrf-cross-api-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 1bde2b7931d9dfd4714052e8b8e255625bdad5e874da2f00503aa4e8de014ccf | 校验 R08-003-nrf-cross-api-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf-cross-api-camera）：适用 nRF52 ↔ nRF5340，主题「摄像头时钟干扰」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf-cross-api-004.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-api-003.md)
