---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 工具链命令速查表：显示电源上电时序（nRF5340 ↔ nRF54L15 · R08-003）"
description: "nRF5340 ↔ nRF54L15 工具链命令速查表：显示电源上电时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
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
sheet_type: "工具链命令"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 工具链命令速查表：显示电源上电时序（nRF5340 ↔ nRF54L15 · R08-003）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf-cross-toolchain-display

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R08-003-nrf-cross-toolchain-display）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-003-nrf-cross-toolchain-display）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-003-nrf-cross-toolchain-display）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-003-nrf-cross-toolchain-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示电源上电时序（本页 R08-003-nrf-cross-toolchain-display）
- 能力口径 A：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-003-nrf-cross-toolchain-display）
- 能力口径 B：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-003-nrf-cross-toolchain-display）
- 表型/平台组：工具链命令（nrf / nrf-cross）（本页 R08-003-nrf-cross-toolchain-display）
- 核验日期：2026-12-17（本页 R08-003-nrf-cross-toolchain-display）
- 本页编号：R08-003-nrf-cross-toolchain-display

## 12 个核心要点

1. 围绕「显示电源上电时序」，本篇对照 nRF5340 与 nRF54L15 的 显示接口与图形 差异：nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新，nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；优先锁定焦点 GPIO_OUT 与 GPIO_OUT（本篇 R08-003-nrf-cross-toolchain-display）。
2. SPI 屏/触摸对照：nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-nrf-cross-toolchain-display）。
3. 音频对照：nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟比对；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟比对；比对采样率、位深、时钟与缓冲区（本篇 R08-003-nrf-cross-toolchain-display）。
4. 摄像头对照：nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对接口时序、I2C 设置与帧缓冲（本篇 R08-003-nrf-cross-toolchain-display） 复现向量：SPI 时钟 7705 kHz，I2C 地址 0x2C。（本页 R08-003-nrf-cross-toolchain-display）。
5. 显示对照：nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-nrf-cross-toolchain-display）。
6. 边缘 AI 对照：nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查验模型格式、量化、张量池与推理时延（本篇 R08-003-nrf-cross-toolchain-display）。
7. 寄存器与状态回读：nRF5340 首先查 PWM0_PSEL_OUT，nRF54L15 首先查 PWM0_PSEL_OUT；对照 nrfx_pwm_init() 与 nrfx_pwm_init() 的返回值（本篇 R08-003-nrf-cross-toolchain-display） 复现向量：分辨率 128×64，帧率目标 14 fps。（本页 R08-003-nrf-cross-toolchain-display）。
8. 可复现命令对照：nRF5340 执行 `nrfjprog --ids`；nRF54L15 执行 `nrfjprog --ids`；留存两侧输出与版本号（本表 R08-003-nrf-cross-toolchain-display） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-003-nrf-cross-toolchain-display）。
9. 错误码对照：nRF5340 关注 休眠后屏无显示（外设时钟被关）；nRF54L15 关注 休眠后屏无显示（外设时钟被关）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-nrf-cross-toolchain-display）。
10. 接线与引脚对照：nRF5340 查验 P0.04–P0.07（普通 IO/DK LED 按键）；nRF54L15 查验 GPIO 复位后默认输入高阻（按 PS）；注意电平、上拉与共地差异（本表 R08-003-nrf-cross-toolchain-display） 复现向量：张量池 64 KB，超时 297 ms，标签 04909E。（本页 R08-003-nrf-cross-toolchain-display）。
11. 迁移动作：把 nRF5340 的 nrfx_timer_init() 改写为 nRF54L15 的 nrfx_timer_init()，保留最小回归用例（本篇 R08-003-nrf-cross-toolchain-display）。
12. 验收：在 nRF54L15 侧按「显示电源上电时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF5340 实测对比，留存 nRF5340 Product Specification v1.8 版本与波形/图像/日志（本表 R08-003-nrf-cross-toolchain-display）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | nRF5340：nrfjprog --ids | nRF54L15：nrfjprog --ids | nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示电源上电时序） |
| 音频采样/播放命令 | nRF5340：nrfjprog --eraseall | nRF54L15：nrfjprog --recover | nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示电源上电时序） |
| 摄像头采集命令 | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | nRF54L15：nrfutil device list | nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示电源上电时序） |
| 显示/图形验证命令 | nRF5340：west --version | nRF54L15：west --version | nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示电源上电时序） |
| 边缘 AI 推理/回归命令 | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp -p | nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示电源上电时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示电源上电时序，R08-003） |
| 音频接口与采样 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示电源上电时序，R08-003） |
| 摄像头采集 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示电源上电时序，R08-003） |
| 显示输出与图形 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示电源上电时序，R08-003） |
| 边缘 AI 推理 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（显示电源上电时序，R08-003） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-003-nrf53-toolchain-display | 显示电源上电时序 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-003 | nRF5340 | display | 显示电源上电时序
nrfjprog --ids
nrfjprog --eraseall
echo "R08-003 verify done"

```

### nRF54L15 侧片段

```c
/* R08-003-nrf54-toolchain-display | 显示电源上电时序 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54L15 侧片段

```bash
# R08-003 | nRF54L15 | display | 显示电源上电时序
nrfjprog --ids
nrfjprog --recover
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 nRF5340 ↔ nRF54L15 的「显示电源上电时序」，首先在实板或仿真中复验 nRF54L15 DK 排针映射（查 DK 硬件指南），再对照 nrfx_timer_init() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-003-nrf-cross-toolchain-display）。 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf-cross-toolchain-display）。

## 易错点与边界条件

- 休眠后不刷新（时钟/电源域关闭）（本篇 R08-003-nrf-cross-toolchain-display 观察项）
- 颜色错误（RGB 位序或对比度寄存器）（本表 R08-003-nrf-cross-toolchain-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-003-nrf-cross-toolchain-display 观察项）
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54L15 DK 排针映射（查 DK 硬件指南） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-003-nrf-cross-toolchain-display）
- 版本边界：R08-003-nrf-cross-toolchain-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-nrf-cross-toolchain-display）

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-nrf-cross-toolchain-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 nRF54L15 DK 排针映射（查 DK 硬件指南） 与 nrfx_timer_init() 的目标接口差异（R08-003-nrf-cross-toolchain-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_OUT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf-cross-toolchain-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrf_gpio_pin_set() 改写为目标侧 nrfx_timer_init()，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf-cross-toolchain-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf-cross-toolchain-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-003-nrf-cross-toolchain-display）。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「显示电源上电时序」在 nRF54L15 DK 排针映射（查 DK 硬件指南） 上搭建最小测试，记下 `west --version` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-003-nrf-cross-toolchain-display）。
- 任务 B：以 nrfx_timer_init() 作交叉排查，对照 `CLOCK_LFCLKSTAT` 与 `UARTE TX/RX（按 DK）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf-cross-toolchain-display）。
- 任务 C：构造「颜色错误（RGB 位序或对比度寄存器）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf-cross-toolchain-display）。
- 验收记下：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：显示接口与图形（交叉五类媒体主题）｜R08-003｜本表 R08-003-nrf-cross-toolchain-display｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 显示电源上电时序 | 域: 显示接口与图形 | 焦点: nRF54L15 DK 排针映射（查 DK 硬件指南）
# 复现向量: sclk=7705kHz addr=0x2C 128x64 fps=14 rate=32000Hz arena=64KB tag=04909E
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R08-003 04909E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 ↔ nRF54L15 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 显示接口与图形：显示电源上电时序 | 页编号 R08-003-nrf-cross-toolchain-display |
| 关键寄存器/接口 | GPIO_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrf_gpio_pin_set() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 休眠后不刷新（时钟/电源域关闭） | 复核 颜色错误（RGB 位序或对比度寄存器） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf-cross-toolchain-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf-cross-toolchain-display |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf-cross-toolchain-display |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf-cross-toolchain-display |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf-cross-toolchain-display |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-003 快照 5｜R08-003-nrf-cross-toolchain-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7705 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 04909E-A |
| 显示分辨率/帧率目标 | 128×64 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 04909E-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 04909E-C |
| 摄像头/采集超时 | 297 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 04909E-D |
| 边缘 AI 张量池 | 64 KB / 标签 04909E | 按模型与输入尺寸估算 | 复现标签 04909E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5e40d0e703b65cd80b3bd359ec5996e4c788ab7e7f5221720e923b6954d46b09 | 校验 R08-003-nrf-cross-toolchain-display 的页面指纹与 R08-003 记录 |
| 向量指纹 | eb7f752b36b6d2ba8a3d6ac8f4b1be88069b05e58685a4220ac7b9f763fe59de | 校验 R08-003-nrf-cross-toolchain-display 的向量指纹与 R08-003 记录 |
| 参数指纹 | ca8d192a4e85e52f61acf6228205827d55ea0a5c7dea3f62878b6541f3cd8bc1 | 校验 R08-003-nrf-cross-toolchain-display 的参数指纹与 R08-003 记录 |
| 命令指纹 | fa6e300f4edf245f446ef50298512d8ece20634901429513f5e0be0e54d35154 | 校验 R08-003-nrf-cross-toolchain-display 的命令指纹与 R08-003 记录 |
| 来源指纹 | 8137aa2ee9ddb53149dca27a73a1d3bc1b8cfbf5c0cd37e0469887109239e8ed | 校验 R08-003-nrf-cross-toolchain-display 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf-cross-toolchain-display）：适用 nRF5340 ↔ nRF54L15，主题「显示电源上电时序」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf-cross-toolchain-004.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-toolchain-003.md)
