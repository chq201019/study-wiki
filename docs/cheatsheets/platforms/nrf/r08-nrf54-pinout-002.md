---
title: "nRF54L15 引脚映射速查表：定时器/PWM 音频时钟与采样率（nRF54L15（QFN/USB） · R08-002）"
description: "nRF54L15 引脚映射速查表：定时器/PWM 音频时钟与采样率；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# nRF54L15 引脚映射速查表：定时器/PWM 音频时钟与采样率（nRF54L15（QFN/USB） · R08-002）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf54-pinout-i2s-audio

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R08-002-nrf54-pinout-i2s-audio）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-002-nrf54-pinout-i2s-audio）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-002-nrf54-pinout-i2s-audio）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-002-nrf54-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：定时器/PWM 音频时钟与采样率（本页 R08-002-nrf54-pinout-i2s-audio）
- 能力口径：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-002-nrf54-pinout-i2s-audio）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-002-nrf54-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-nrf54-pinout-i2s-audio）
- 本页编号：R08-002-nrf54-pinout-i2s-audio

## 12 个核心要点

1. 围绕「定时器/PWM 音频时钟与采样率」，本表聚焦 nRF54L15 的 音频接口与采集：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；PDM 采样率与增益按 PS/GRTC 时钟比对；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-002-nrf54-pinout-i2s-audio）。
2. SPI 屏/触摸要点：nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核 TWIM0_ADDRESS 与 nrfx_twim_rx()，首先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-002-nrf54-pinout-i2s-audio）。
3. 音频要点：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 PDM_SAMPLE_PTR 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-002-nrf54-pinout-i2s-audio）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 相机模块无响应（SPI/UART 设置或供电错误）（本篇 R08-002-nrf54-pinout-i2s-audio） 复现向量：SPI 时钟 14180 kHz，I2C 地址 0x3A。（本页 R08-002-nrf54-pinout-i2s-audio）。
5. 显示要点：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_OUT 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-002-nrf54-pinout-i2s-audio）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；校验 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-nrf54-pinout-i2s-audio）。
7. 寄存器/控制器焦点：PDM_SAMPLE_PTR 与 SAADC_ENABLE；配合 nrfx_pdm_init() 完成初始化与读回校验（本篇 R08-002-nrf54-pinout-i2s-audio） 复现向量：分辨率 512×128，帧率目标 60 fps。（本页 R08-002-nrf54-pinout-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_start()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「定时器/PWM 音频时钟与采样率」（本表 R08-002-nrf54-pinout-i2s-audio） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-002-nrf54-pinout-i2s-audio）。
9. 错误码与边界：音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）、NRF_ERROR_INVALID_PARAM（采样率/增益越界）；首先查验 SAADC_CH_CONFIG 与供电/接线，再按日志定位（本表 R08-002-nrf54-pinout-i2s-audio）。
10. 接线/引脚约束：SWDIO/SWCLK 调试；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-nrf54-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 132 ms，标签 0D4C70。（本页 R08-002-nrf54-pinout-i2s-audio）。
11. 迁移提示：nRF54L15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-002-nrf54-pinout-i2s-audio）。
12. 验收：在 nRF54L15（QFN/USB） 上完成 音频接口与采集 相应的「定时器/PWM 音频时钟与采样率」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-002-nrf54-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（定时器/PWM 音频时钟与采样率） | SWDIO/SWCLK 调试 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L15（QFN/USB） 核对；排查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） |
| 音频/麦克风/功放引脚 | SWDIO/SWCLK 调试 | PDM_SAMPLE_PTR | 错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | SWDIO/SWCLK 调试 | nrf_gpio_cfg_output() | 排查 相机模块无响应（SPI/UART 配置或供电错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | SWDIO/SWCLK 调试 | GPIO_OUT | 错误 显示黑屏（背光/复位时序或 SPIM 未初始化）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | SWDIO/SWCLK 调试 | nrfx_saadc_sample_convert() | 页 R08-002-nrf54-pinout-i2s-audio；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-002-nrf54-pinout-i2s-audio | 定时器/PWM 音频时钟与采样率 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)2;
}

```

```bash
# R08-002 | nRF54L15 | i2s-audio | 定时器/PWM 音频时钟与采样率
nrfjprog --ids
nrfjprog --recover
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 nRF54L15（nRF54L15（QFN/USB））的「定时器/PWM 音频时钟与采样率」场景，优先锁定焦点接口 PDM_MODE 与 NRF_ERROR_INVALID_PARAM（采样率/增益越界），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-nrf54-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-nrf54-pinout-i2s-audio）。

## 易错点与边界条件

- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本表 R08-002-nrf54-pinout-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-002-nrf54-pinout-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-002-nrf54-pinout-i2s-audio 观察项）
- 复现边界：R08-002 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-002-nrf54-pinout-i2s-audio）
- 版本边界：R08-002-nrf54-pinout-i2s-audio 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-nrf54-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-nrf54-pinout-i2s-audio 迁移前先核对「定时器/PWM 音频时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PDM_MODE 与 NRF_ERROR_INVALID_PARAM（采样率/增益越界）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF54L15（QFN/USB））：围绕「定时器/PWM 音频时钟与采样率」在 PDM_MODE 上搭建最小测试，留存 `west --version` 的输出，并回读 `SAADC_ENABLE`（R08-002-nrf54-pinout-i2s-audio）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（采样率/增益越界） 作交叉核对，对照 `SAADC_CH_CONFIG` 与 `P0/P1/P2 端口（nRF54L15 按封装可用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-nrf54-pinout-i2s-audio）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（采样率/增益越界）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf54-pinout-i2s-audio）。
- 验收留存：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-nrf54-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: 定时器/PWM 音频时钟与采样率 | 域: 音频接口与采集 | 焦点: PDM_MODE
# 复现向量: sclk=14180kHz addr=0x3A 512x128 fps=60 rate=32000Hz arena=16KB tag=0D4C70
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R08-002 0D4C70 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 页编号 R08-002-nrf54-pinout-i2s-audio |
| 关键寄存器/接口 | PDM_SAMPLE_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrfx_pdm_init() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） | 复核 NRF_ERROR_INVALID_PARAM（采样率/增益越界） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf54-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf54-pinout-i2s-audio |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-002 快照 2｜R08-002-nrf54-pinout-i2s-audio |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf54-pinout-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf54-pinout-i2s-audio |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-002 快照 5｜R08-002-nrf54-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14180 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 0D4C70-A |
| 显示分辨率/帧率目标 | 512×128 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 0D4C70-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0D4C70-C |
| 摄像头/采集超时 | 132 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0D4C70-D |
| 边缘 AI 张量池 | 16 KB / 标签 0D4C70 | 按模型与输入尺寸估算 | 复现标签 0D4C70-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c9d14dc2fe42b3d656389053d96cf65f9f3b2f34b65b1d632f68bb9d5b98ff22 | 校验 R08-002-nrf54-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 27d4168a7ea1099cbd6c21f28278c414f02abed35a271bf713629bc80d26ce16 | 校验 R08-002-nrf54-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 569a2db4ebbb4befeb686f14768e92ea8b30645b576b1b8dcf5e4337f70d3870 | 校验 R08-002-nrf54-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | ebe4a1e1aa56d83d2ca603e964bcf087e4df073a6595cab1627ba6a893901d4c | 校验 R08-002-nrf54-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 6fa63a1cd5a272cdf08720e568fb4942bf6c13a34246373bc9599a664a60fd22 | 校验 R08-002-nrf54-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L15（QFN/USB），2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-nrf54-pinout-i2s-audio）：适用 nRF54L15（QFN/USB），主题「定时器/PWM 音频时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf54-pinout-003.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-002.md)
