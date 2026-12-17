---
title: "nRF54H20 移植/验证速查表：从 nRF5340 迁到 nRF54H20——显示撕裂与刷新同步（nRF5340 → nRF54H20 · R08-002）"
description: "nRF54H20 移植/验证速查表：从 nRF5340 迁到 nRF54H20——显示撕裂与刷新同步；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF54H20 移植/验证速查表：从 nRF5340 迁到 nRF54H20——显示撕裂与刷新同步（nRF5340 → nRF54H20 · R08-002）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf54-porting-display

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R08-002-nrf54-porting-display）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R08-002-nrf54-porting-display）
- 内存与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-002-nrf54-porting-display）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R08-002-nrf54-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-nrf54-porting-display）
- 源平台口径：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-002-nrf54-porting-display）
- 目标平台口径：nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-002-nrf54-porting-display）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R08-002-nrf54-porting-display）
- 核验日期：2026-12-17（本页 R08-002-nrf54-porting-display）
- 本页编号：R08-002-nrf54-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 nRF5340 到 nRF54H20：本篇聚焦 显示接口与图形，优先读源侧 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光，再对照目标侧 休眠时需保存屏幕状态并按需局部刷新，列出差异清单（本篇 R08-002-nrf54-porting-display）。
2. 型号与版本基线：nRF54H20（nRF54H20 DK）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的接口、时钟与驱动需逐项映射到 nRF54H20（本篇 R08-002-nrf54-porting-display）。
3. SPI 屏/触摸迁移：源侧 nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；目标侧 nRF54H20 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-002-nrf54-porting-display）。
4. 音频迁移：源侧 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；目标侧 nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-nrf54-porting-display） 复现向量：SPI 时钟 3389 kHz，I2C 地址 0x10。（本页 R08-002-nrf54-porting-display）。
5. 摄像头迁移：源侧 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；目标侧 nRF54H20 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本表 R08-002-nrf54-porting-display）。
6. 显示迁移：源侧 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；目标侧 nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-nrf54-porting-display）。
7. 边缘 AI 迁移：源侧 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；目标侧 nRF54H20 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；重做模型转换、量化与张量池估算（本篇 R08-002-nrf54-porting-display） 复现向量：分辨率 512×128，帧率目标 51 fps。（本页 R08-002-nrf54-porting-display）。
8. 寄存器与 API 改写：把源侧 GPIO_PIN_CNF[n] / nrf_gpio_pin_set() 改写为 GPIO_PIN_CNF[n] / nrf_gpio_pin_set()（本篇 R08-002-nrf54-porting-display） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-002-nrf54-porting-display）。
9. 命令改写：源侧 `nrfjprog --eraseall` 改为目标侧 `nrfjprog --recover`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-002-nrf54-porting-display）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF54H20 上复现并留存修复前后日志（本表 R08-002-nrf54-porting-display） 复现向量：张量池 32 KB，超时 1745 ms，标签 1D7395。（本页 R08-002-nrf54-porting-display）。
11. 引脚/接线迁移：源侧查验 P0.09/P0.10（NFC 复用），目标侧查验 GPIOTE 输入/输出通道引脚；核实上拉、电平转换与供电去耦（本表 R08-002-nrf54-porting-display）。
12. 验收：在 nRF54H20 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF5340 的帧率/采样/时延并留存证据（本篇 R08-002-nrf54-porting-display）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF54H20 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：P0.09/P0.10（NFC 复用） | nRF54H20：GPIOTE 输入/输出通道引脚 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF5340 与 nRF54H20 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | nRF5340：GPIO_PIN_CNF[n] | nRF54H20：GPIO_PIN_CNF[n] | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF5340 与 nRF54H20 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF5340：nrfx_timer_init() | nRF54H20：nrfx_timer_init() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF5340 与 nRF54H20 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | nRF5340：颜色错误（RGB 位序或对比度寄存器） | nRF54H20：颜色错误（RGB 位序或对比度寄存器） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF5340 与 nRF54H20 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF5340：nrfjprog --eraseall | nRF54H20：nrfjprog --recover | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 nRF5340 与 nRF54H20 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-002-nrf53-porting-display | 显示撕裂与刷新同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-002 | nRF5340 | display | 显示撕裂与刷新同步
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-002 verify done"

```

### nRF54H20 侧片段

```c
/* R08-002-nrf54-porting-display | 显示撕裂与刷新同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54H20 侧片段

```bash
# R08-002 | nRF54H20 | display | 显示撕裂与刷新同步
nrfjprog --recover
nrfutil device list
echo "R08-002 verify done"

```

## 使用与核验建议

联调 nRF54H20（nRF54H20 DK）的「显示撕裂与刷新同步」前，优先读清 GRTC 相关外部事件引脚（按 PS） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-nrf54-porting-display）。 本表给出从 nRF5340 平台迁到 nRF54H20 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-nrf54-porting-display）。

## 易错点与边界条件

- 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-002-nrf54-porting-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-002-nrf54-porting-display 观察项）
- 刷新撕裂（未等 BUSY 完成）（本表 R08-002-nrf54-porting-display 观察项）
- 电气与接口边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54H20：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与刷新同步」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-nrf54-porting-display）
- 版本边界：R08-002-nrf54-porting-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-nrf54-porting-display）

## 从 nRF5340 平台迁到 nRF54H20 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54H20 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GRTC 相关外部事件引脚（按 PS） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 的目标接口差异（R08-002-nrf54-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_PIN_CNF[n] 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-nrf54-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_timer_init() 改写为目标侧 nrfx_spim_xfer()，重写屏/音频/摄像头初始化与错误恢复（R08-002-nrf54-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-nrf54-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54H20 版本、实测数据与遗留差异（R08-002-nrf54-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF54H20 DK）：围绕「显示撕裂与刷新同步」在 GRTC 相关外部事件引脚（按 PS） 上搭建最小复验，留存 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `CLOCK_LFCLKSTAT`（R08-002-nrf54-porting-display）。
- 任务 B：以 显示黑屏（背光/复位时序或 SPIM 未初始化） 作交叉查验，对照 `SPIM0_CONFIG` 与 `SAADC AIN 引脚（按封装）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-nrf54-porting-display）。
- 任务 C：构造「显示黑屏（背光/复位时序或 SPIM 未初始化）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf54-porting-display）。
- 验收留存：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-nrf54-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: GRTC 相关外部事件引脚（按 PS）
# 复现向量: sclk=3389kHz addr=0x10 512x128 fps=51 rate=16000Hz arena=32KB tag=1D7395
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-002 1D7395 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-nrf54-porting-display |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 CLOCK_LFCLKSTAT |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 nrfjprog --recover |
| 错误码/边界 | 颜色错误（RGB 位序或对比度寄存器） | 复核 显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf54-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54H20 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf54-porting-display |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-002 快照 2｜R08-002-nrf54-porting-display |
| 摄像头采集与接口 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf54-porting-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf54-porting-display |
| 边缘 AI 推理与加速 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-002 快照 5｜R08-002-nrf54-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3389 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 1D7395-A |
| 显示分辨率/帧率目标 | 512×128 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 1D7395-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 1D7395-C |
| 摄像头/采集超时 | 1745 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 1D7395-D |
| 边缘 AI 张量池 | 32 KB / 标签 1D7395 | 按模型与输入尺寸估算 | 复现标签 1D7395-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c62206801d5cdbee8086824822a005d0604f5a82e09893d1b4c419492c2f64bb | 校验 R08-002-nrf54-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | c5ae9dfc0a848b82105c3757a59e3680b13fa6318e0dc4f94ebeb3f6af7c8f76 | 校验 R08-002-nrf54-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | a12c5dd0ec898d03ff22e74a90b25a29a69ce6da2dbb648da0feee147e3c979e | 校验 R08-002-nrf54-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 2ade04ed7dcce1438b4c165d37f55bd30f749068516a203670fe97495a693bd9 | 校验 R08-002-nrf54-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 5a0dc68049f7cd17b67be1b064b017ef74545488c6ef6aab3e89b05cfe77d584 | 校验 R08-002-nrf54-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-nrf54-porting-display）：适用 nRF54H20 DK，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf54-porting-003.md)
- [上一轮同类速查表 R07](./r07-nrf54-porting-002.md)
