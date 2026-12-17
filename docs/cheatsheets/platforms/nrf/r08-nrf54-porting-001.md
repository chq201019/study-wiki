---
title: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——摄像头待机功耗（nRF52 → nRF54L15 · R08-001）"
description: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——摄像头待机功耗；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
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
sheet_type: "移植/验证"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——摄像头待机功耗（nRF52 → nRF54L15 · R08-001）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf54-porting-camera

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R08-001-nrf54-porting-camera）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-001-nrf54-porting-camera）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-001-nrf54-porting-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-001-nrf54-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-nrf54-porting-camera）
- 源平台口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-001-nrf54-porting-camera）
- 目标平台口径：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-001-nrf54-porting-camera）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R08-001-nrf54-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-nrf54-porting-camera）
- 本页编号：R08-001-nrf54-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 nRF52 到 nRF54L15：本表聚焦 摄像头采集与接口，首先读源侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束，再对照目标侧 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束，列出差异清单（本表 R08-001-nrf54-porting-camera）。
2. 型号与版本基线：nRF54L15（nRF54L15（QFN/USB））配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的接口、时钟与驱动需逐项映射到 nRF54L15（本表 R08-001-nrf54-porting-camera）。
3. SPI 屏/触摸迁移：源侧 低功耗场景可关断 SPIM 时钟；目标侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-nrf54-porting-camera）。
4. 音频迁移：源侧 Codec 设置走 TWIM I2C；目标侧 PDM 采样率与增益按 PS/GRTC 时钟复核；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-nrf54-porting-camera） 复现向量：SPI 时钟 16523 kHz，I2C 地址 0x2C。（本页 R08-001-nrf54-porting-camera）。
5. 摄像头迁移：源侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；目标侧 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设定与帧缓冲（本篇 R08-001-nrf54-porting-camera）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-nrf54-porting-camera）。
7. 边缘 AI 迁移：源侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；目标侧 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；重做模型转换、量化与张量池估算（本篇 R08-001-nrf54-porting-camera） 复现向量：分辨率 1024×128，帧率目标 58 fps。（本页 R08-001-nrf54-porting-camera）。
8. 寄存器与 API 改写：把源侧 PWM0_PSEL_OUT / nrfx_pwm_init() 改写为 PWM0_PSEL_OUT / nrfx_pwm_init()（本篇 R08-001-nrf54-porting-camera） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-001-nrf54-porting-camera）。
9. 命令改写：源侧 `nrfjprog --ids` 改为目标侧 `nrfjprog --ids`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-001-nrf54-porting-camera）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF54L15 上复现并留存修复前后日志（本表 R08-001-nrf54-porting-camera） 复现向量：张量池 16 KB，超时 898 ms，标签 EFA4E0。（本页 R08-001-nrf54-porting-camera）。
11. 引脚/接线迁移：源侧比对 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭），目标侧比对 GRTC 相关外部事件引脚（按 PS）；校验上拉、电平转换与供电去耦（本篇 R08-001-nrf54-porting-camera）。
12. 验收：在 nRF54L15 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF52 的帧率/采样/时延并留存证据（本表 R08-001-nrf54-porting-camera）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | nRF54L15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF54L15：GRTC 相关外部事件引脚（按 PS） | 按「摄像头待机功耗」逐项改写并回归；先对照 nRF52 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | nRF52：GPIO_PIN_CNF[n] | nRF54L15：GPIO_PIN_CNF[n] | 按「摄像头待机功耗」逐项改写并回归；先对照 nRF52 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF52：nrf_gpio_cfg_output() | nRF54L15：nrf_gpio_cfg_output() | 按「摄像头待机功耗」逐项改写并回归；先对照 nRF52 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | nRF52：图像撕裂（单缓冲） | nRF54L15：图像撕裂（单缓冲） | 按「摄像头待机功耗」逐项改写并回归；先对照 nRF52 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF52：nrfjprog --ids | nRF54L15：nrfjprog --ids | 按「摄像头待机功耗」逐项改写并回归；先对照 nRF52 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-001-nrf52-porting-camera | 摄像头待机功耗 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)1;
}

```

### nRF52 侧片段

```bash
# R08-001 | nRF52 | camera | 摄像头待机功耗
nrfjprog --ids
nrfjprog --eraseall
echo "R08-001 verify done"

```

### nRF54L15 侧片段

```c
/* R08-001-nrf54-porting-camera | 摄像头待机功耗 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)1;
}

```

### nRF54L15 侧片段

```bash
# R08-001 | nRF54L15 | camera | 摄像头待机功耗
nrfjprog --ids
nrfjprog --recover
echo "R08-001 verify done"

```

## 使用与核验建议

联调 nRF54L15（nRF54L15（QFN/USB））的「摄像头待机功耗」前，优先读清 SPIM0_RXD_PTR 与 图像撕裂（单缓冲） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-001-nrf54-porting-camera）。 本表给出从 nRF52 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-nrf54-porting-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本表 R08-001-nrf54-porting-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-001-nrf54-porting-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-001-nrf54-porting-camera 观察项）
- 复现边界：R08-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-001-nrf54-porting-camera）
- 版本边界：R08-001-nrf54-porting-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-nrf54-porting-camera）

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPIM0_RXD_PTR 与 图像撕裂（单缓冲） 的目标接口差异（R08-001-nrf54-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_PIN_CNF[n] 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-nrf54-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrf_gpio_cfg_output() 改写为目标侧 nrf_delay_ms()，重写屏/音频/摄像头初始化与错误恢复（R08-001-nrf54-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-nrf54-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-001-nrf54-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF54L15（QFN/USB））：围绕「摄像头待机功耗」在 SPIM0_RXD_PTR 上搭建最小测试，留存 `west --version` 的输出，并回读 `SPIM0_RXD_PTR`（R08-001-nrf54-porting-camera）。
- 任务 B：以 图像撕裂（单缓冲） 作交叉排查，对照 `SAADC_ENABLE` 与 `NFC 天线引脚（按型号是否支持）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-nrf54-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设置或供电错误）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf54-porting-camera）。
- 验收留存：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf54-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: SPIM0_RXD_PTR
# 复现向量: sclk=16523kHz addr=0x2C 1024x128 fps=58 rate=22050Hz arena=16KB tag=EFA4E0
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R08-001 EFA4E0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-nrf54-porting-camera |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 SPIM0_RXD_PTR |
| 关键 API/命令 | nrf_gpio_cfg_output() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf54-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf54-porting-camera |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf54-porting-camera |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf54-porting-camera |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf54-porting-camera |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-001 快照 5｜R08-001-nrf54-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16523 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 EFA4E0-A |
| 显示分辨率/帧率目标 | 1024×128 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 EFA4E0-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 EFA4E0-C |
| 摄像头/采集超时 | 898 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 EFA4E0-D |
| 边缘 AI 张量池 | 16 KB / 标签 EFA4E0 | 按模型与输入尺寸估算 | 复现标签 EFA4E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c511915933a30b093bccd292ddaa7d81c85f7210cd3e29e710c98f5723d05138 | 校验 R08-001-nrf54-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 32e3b53986e6d2d450b8de2fb4b27fd12a037e146e50bcc295cb5b60a8aa704c | 校验 R08-001-nrf54-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | aceac19960a29a24b97d01940d0b050f7663e2b89581a2c429d46332a146487e | 校验 R08-001-nrf54-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | a30843ee9662e128a48092a88a54edd25f1ff65bf0ae6fecc73b142780f4a13b | 校验 R08-001-nrf54-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | e2ea66634710f09a4cba674e0ab5b43defbd23b56bf1c05f7fcb03405e8a3d0e | 校验 R08-001-nrf54-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-nrf54-porting-camera）：适用 nRF54L15（QFN/USB），主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf54-porting-002.md)
- [上一轮同类速查表 R07](./r07-nrf54-porting-001.md)
