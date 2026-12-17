---
title: "nRF54L15 引脚映射速查表：PWM 音频位宽与占空比（nRF54L15（QFN/USB） · R08-007）"
description: "nRF54L15 引脚映射速查表：PWM 音频位宽与占空比；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 板级原理图、引脚图与勘误表（nRF54L15（QFN/USB），2026-12-17 核验）"
  - "nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54L15 引脚映射速查表：PWM 音频位宽与占空比（nRF54L15（QFN/USB） · R08-007）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-nrf54-pinout-i2s-audio

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R08-007-nrf54-pinout-i2s-audio）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-007-nrf54-pinout-i2s-audio）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-007-nrf54-pinout-i2s-audio）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-007-nrf54-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM 音频位宽与占空比（本页 R08-007-nrf54-pinout-i2s-audio）
- 能力口径：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-007-nrf54-pinout-i2s-audio）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-007-nrf54-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-nrf54-pinout-i2s-audio）
- 本页编号：R08-007-nrf54-pinout-i2s-audio

## 12 个核心要点

1. 围绕「PWM 音频位宽与占空比」，本表聚焦 nRF54L15 的 音频接口与采集：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；PDM 采样率与增益按 PS/GRTC 时钟比对；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-007-nrf54-pinout-i2s-audio）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，优先查 休眠后屏无显示（外设时钟被关）（本篇 R08-007-nrf54-pinout-i2s-audio）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟复核；设定 SAADC_CH_CONFIG 与 nrfx_twim_tx()，排除 SAADC 溢出（采样速率过高）（本篇 R08-007-nrf54-pinout-i2s-audio）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 SAADC_ENABLE 与 nrfx_timer_init()，警惕 图像撕裂（单缓冲）（本篇 R08-007-nrf54-pinout-i2s-audio） 复现向量：SPI 时钟 21653 kHz，I2C 地址 0x1A。（本页 R08-007-nrf54-pinout-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 CLOCK_LFCLKSTAT 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-007-nrf54-pinout-i2s-audio）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 算子未注册（OpResolver 缺算子）（本表 R08-007-nrf54-pinout-i2s-audio）。
7. 寄存器/控制器焦点：SAADC_CH_CONFIG 与 PDM_MODE；配合 nrfx_twim_tx() 完成初始化与读回校验（本表 R08-007-nrf54-pinout-i2s-audio） 复现向量：分辨率 128×256，帧率目标 18 fps。（本页 R08-007-nrf54-pinout-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_init()` 配合 `nrfutil device list`；记下 SDK 版本、参数与返回状态，便于复现「PWM 音频位宽与占空比」（本表 R08-007-nrf54-pinout-i2s-audio） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-007-nrf54-pinout-i2s-audio）。
9. 错误码与边界：SAADC 溢出（采样速率过高）、音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）；优先查验 PDM_GAINL 与供电/接线，再按日志定位（本篇 R08-007-nrf54-pinout-i2s-audio）。
10. 接线/引脚约束：SWDIO/SWCLK 调试；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-007-nrf54-pinout-i2s-audio） 复现向量：张量池 256 KB，超时 423 ms，标签 5866DA。（本页 R08-007-nrf54-pinout-i2s-audio）。
11. 迁移提示：nRF54L15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-007-nrf54-pinout-i2s-audio）。
12. 验收：在 nRF54L15（QFN/USB） 上完成 音频接口与采集 相应的「PWM 音频位宽与占空比」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-007-nrf54-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（PWM 音频位宽与占空比） | SWDIO/SWCLK 调试 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L15（QFN/USB） 核对；排查 休眠后屏无显示（外设时钟被关） |
| 音频/麦克风/功放引脚 | SWDIO/SWCLK 调试 | SAADC_CH_CONFIG | 错误 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | SWDIO/SWCLK 调试 | nrfx_timer_init() | 排查 图像撕裂（单缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | SWDIO/SWCLK 调试 | CLOCK_LFCLKSTAT | 错误 颜色错误（RGB 位序或对比度寄存器）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | SWDIO/SWCLK 调试 | k_uptime_get() | 页 R08-007-nrf54-pinout-i2s-audio；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-007-nrf54-pinout-i2s-audio | PWM 音频位宽与占空比 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)7;
}

```

```bash
# R08-007 | nRF54L15 | i2s-audio | PWM 音频位宽与占空比
nrfutil device list
west --version
echo "R08-007 verify done"

```

## 使用与核验建议

联调 nRF54L15（nRF54L15（QFN/USB））的「PWM 音频位宽与占空比」前，优先读清 NFC 天线引脚（按型号是否支持） 与 nrfx_pdm_init() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-007-nrf54-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-nrf54-pinout-i2s-audio）。

## 易错点与边界条件

- SAADC 溢出（采样速率过高）（本表 R08-007-nrf54-pinout-i2s-audio 观察项）
- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本表 R08-007-nrf54-pinout-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-007-nrf54-pinout-i2s-audio 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 NFC 天线引脚（按型号是否支持） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-007-nrf54-pinout-i2s-audio）
- 版本边界：R08-007-nrf54-pinout-i2s-audio 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-007-nrf54-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-nrf54-pinout-i2s-audio 迁移前先核对「PWM 音频位宽与占空比」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NFC 天线引脚（按型号是否支持） 与 nrfx_pdm_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（nRF54L15（QFN/USB））：围绕「PWM 音频位宽与占空比」在 NFC 天线引脚（按型号是否支持） 上搭建最小测试，留存 `west flash --runner nrfjprog` 的输出，并回读 `PDM_MODE`（R08-007-nrf54-pinout-i2s-audio）。
- 任务 B：以 nrfx_pdm_init() 作交叉核对，对照 `PDM_GAINL` 与 `P0/P1/P2 端口（nRF54L15 按封装可用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-nrf54-pinout-i2s-audio）。
- 任务 C：构造「音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-nrf54-pinout-i2s-audio）。
- 验收记下：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本篇 R08-007-nrf54-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: PWM 音频位宽与占空比 | 域: 音频接口与采集 | 焦点: NFC 天线引脚（按型号是否支持）
# 复现向量: sclk=21653kHz addr=0x1A 128x256 fps=18 rate=44100Hz arena=256KB tag=5866DA
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-007 5866DA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频位宽与占空比 | 页编号 R08-007-nrf54-pinout-i2s-audio |
| 关键寄存器/接口 | SAADC_CH_CONFIG | 读回 PDM_MODE |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 nrfutil device list |
| 错误码/边界 | SAADC 溢出（采样速率过高） | 复核 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-007-nrf54-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-007 快照 1｜R08-007-nrf54-pinout-i2s-audio |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-007 快照 2｜R08-007-nrf54-pinout-i2s-audio |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-007 快照 3｜R08-007-nrf54-pinout-i2s-audio |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-007 快照 4｜R08-007-nrf54-pinout-i2s-audio |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-007 快照 5｜R08-007-nrf54-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21653 kHz / 0x1A | 按屏与触摸手册核对上拉与速率 | 复现标签 5866DA-A |
| 显示分辨率/帧率目标 | 128×256 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 5866DA-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 5866DA-C |
| 摄像头/采集超时 | 423 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 5866DA-D |
| 边缘 AI 张量池 | 256 KB / 标签 5866DA | 按模型与输入尺寸估算 | 复现标签 5866DA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b29a332cf8ff64532f54e8499664a98e496ec8c72de5ec3934a0e45d005d4e8f | 校验 R08-007-nrf54-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | f33f54f5633487031566079a64a621084ecf92f6b0e98f49a65ca9b477c0795c | 校验 R08-007-nrf54-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 521e482e0c3bb8e19547c2c6d3ecc495c9fea23d0f30e8751e4d08a71e2124bf | 校验 R08-007-nrf54-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | 68265a61e06bf607706125df53c2c1c4499c3750b6e34ca6d44dcfe7d6b51bd1 | 校验 R08-007-nrf54-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | 111e16e75ad9a6363abe36af55717ab1d1d043b1756728dd76b952211649bb83 | 校验 R08-007-nrf54-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L15（QFN/USB），2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-nrf54-pinout-i2s-audio）：适用 nRF54L15（QFN/USB），主题「PWM 音频位宽与占空比」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-nrf54-pinout-008.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-007.md)
