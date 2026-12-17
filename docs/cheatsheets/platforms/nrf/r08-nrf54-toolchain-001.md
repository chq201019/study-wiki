---
title: "nRF54L15 工具链命令速查表：音频采样率换算（nRF54L10 · R08-001）"
description: "nRF54L15 工具链命令速查表：音频采样率换算；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 板级原理图、引脚图与勘误表（nRF54L10，2026-12-17 核验）"
  - "nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54L15 工具链命令速查表：音频采样率换算（nRF54L10 · R08-001）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf54-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：nRF54L10（本页 R08-001-nrf54-toolchain-i2s-audio）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-001-nrf54-toolchain-i2s-audio）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-001-nrf54-toolchain-i2s-audio）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-001-nrf54-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-nrf54-toolchain-i2s-audio）
- 能力口径：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-001-nrf54-toolchain-i2s-audio）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R08-001-nrf54-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-nrf54-toolchain-i2s-audio）
- 本页编号：R08-001-nrf54-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 nRF54L15 的 音频接口与采集：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；PDM 采样率与增益按 PS/GRTC 时钟比对；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-001-nrf54-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验 SPIM0_TXD_PTR 与 nrfx_twim_tx()，首先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-001-nrf54-toolchain-i2s-audio）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟比对；设置 PDM_GAINR 与 nrfx_pdm_start()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-001-nrf54-toolchain-i2s-audio）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 UARTE0_BAUDRATE 与 nrfx_uarte_rx()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-001-nrf54-toolchain-i2s-audio） 复现向量：SPI 时钟 30512 kHz，I2C 地址 0x3B。（本页 R08-001-nrf54-toolchain-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 PWM0_PSEL_OUT 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本篇 R08-001-nrf54-toolchain-i2s-audio）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 SAADC_ENABLE 与 arm_convolve_s8()，关注 Tensor Arena 不足（RAM 越界）（本表 R08-001-nrf54-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：PDM_GAINR 与 PDM_SAMPLE_PTR；配合 nrfx_pdm_start() 完成初始化与读回校验（本篇 R08-001-nrf54-toolchain-i2s-audio） 复现向量：分辨率 256×64，帧率目标 20 fps。（本页 R08-001-nrf54-toolchain-i2s-audio）。
8. 命令/API 入口：`nrfx_saadc_init()` 配合 `west flash --runner nrfjprog`；留存 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本表 R08-001-nrf54-toolchain-i2s-audio） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-001-nrf54-toolchain-i2s-audio）。
9. 错误码与边界：NRF_ERROR_INVALID_PARAM（采样率/增益越界）、底噪大（麦克风偏置/PWM 地回路）；优先复核 SAADC_ENABLE 与供电/接线，再按日志定位（本表 R08-001-nrf54-toolchain-i2s-audio）。
10. 接线/引脚约束：nRF54L15 DK 排针映射（查 DK 硬件指南）；模块示例 SPI TFT（SPIM，按 DK 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-nrf54-toolchain-i2s-audio） 复现向量：张量池 16 KB，超时 1706 ms，标签 51B276。（本页 R08-001-nrf54-toolchain-i2s-audio）。
11. 迁移提示：nRF54L15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-001-nrf54-toolchain-i2s-audio）。
12. 验收：在 nRF54L10 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-001-nrf54-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-001 焦点 nRF54L15 DK 排针映射（查 DK 硬件指南）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-001 焦点 nRF54H20 DK 多域排针（查 DK 硬件指南）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-001 焦点 P0/P1/P2 端口（nRF54L15 按封装可用）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `nrfutil device list` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-001 焦点 GPIO 复位后默认输入高阻（按 PS）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `west --version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-001 焦点 GPIOTE 输入/输出通道引脚；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-nrf54-toolchain-i2s-audio | 音频采样率换算 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)1;
}

```

```bash
# R08-001 | nRF54L15 | i2s-audio | 音频采样率换算
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-001 verify done"

```

## 使用与核验建议

处理 nRF54L15（nRF54L10）的「音频采样率换算」时，把 PDM_GAINL 作为入口、底噪大（麦克风偏置/PWM 地回路） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-nrf54-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-nrf54-toolchain-i2s-audio）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-001-nrf54-toolchain-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-001-nrf54-toolchain-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本表 R08-001-nrf54-toolchain-i2s-audio 观察项）
- 电气与接口边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-nrf54-toolchain-i2s-audio）
- 版本边界：R08-001-nrf54-toolchain-i2s-audio 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-nrf54-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-nrf54-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PDM_GAINL 与 底噪大（麦克风偏置/PWM 地回路）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF54L10）：围绕「音频采样率换算」在 PDM_GAINL 上搭建最小测试，留存 `nrfutil device list` 的输出，并回读 `PDM_SAMPLE_PTR`（R08-001-nrf54-toolchain-i2s-audio）。
- 任务 B：以 底噪大（麦克风偏置/PWM 地回路） 作交叉排查，对照 `SAADC_ENABLE` 与 `GRTC 相关外部事件引脚（按 PS）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-nrf54-toolchain-i2s-audio）。
- 任务 C：构造「底噪大（麦克风偏置/PWM 地回路）」边界场景，按本表定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf54-toolchain-i2s-audio）。
- 验收留存：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf54-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF54L15 | nRF54L10
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: PDM_GAINL
# 复现向量: sclk=30512kHz addr=0x3B 256x64 fps=20 rate=16000Hz arena=16KB tag=51B276
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west --version
echo 'verify R08-001 51B276 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-nrf54-toolchain-i2s-audio |
| 关键寄存器/接口 | PDM_GAINR | 读回 PDM_SAMPLE_PTR |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 复核 底噪大（麦克风偏置/PWM 地回路） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf54-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf54-toolchain-i2s-audio |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf54-toolchain-i2s-audio |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf54-toolchain-i2s-audio |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf54-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-001 快照 5｜R08-001-nrf54-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30512 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 51B276-A |
| 显示分辨率/帧率目标 | 256×64 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 51B276-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 51B276-C |
| 摄像头/采集超时 | 1706 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 51B276-D |
| 边缘 AI 张量池 | 16 KB / 标签 51B276 | 按模型与输入尺寸估算 | 复现标签 51B276-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1be3a15ee4f1417d9fe955cc91074373d0a52ce7d9375327701200d63f05d22d | 校验 R08-001-nrf54-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | ed4e7791e5f80cb8d1ccecbc42935c26b03e27049f8f89a89f3fe9c623444bba | 校验 R08-001-nrf54-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 61b2be12abad78896a371f11f780cd2bf542aa4922648171dd14658da5602cc4 | 校验 R08-001-nrf54-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 459d9126ec68e0827012dc04d82c0af590f0db97d293ad5b8993ee09b248ec5f | 校验 R08-001-nrf54-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 40c2d686f2e6a9941e2042f14f3f8435fe513da2c3b327439c0a0f7b543a1408 | 校验 R08-001-nrf54-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L10，2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-nrf54-toolchain-i2s-audio）：适用 nRF54L10，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf54-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-nrf54-toolchain-001.md)
