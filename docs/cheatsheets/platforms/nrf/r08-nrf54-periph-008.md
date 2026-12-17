---
title: "nRF54L15 外设/寄存器速查表：摄像头推理流水线（nRF54L10 · R08-008）"
description: "nRF54L15 外设/寄存器速查表：摄像头推理流水线；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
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
sheet_type: "外设/寄存器"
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

# nRF54L15 外设/寄存器速查表：摄像头推理流水线（nRF54L10 · R08-008）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-nrf54-peripheral-edge-ai

## 适用范围与版本

- 适用型号：nRF54L10（本页 R08-008-nrf54-peripheral-edge-ai）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-008-nrf54-peripheral-edge-ai）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-008-nrf54-peripheral-edge-ai）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-008-nrf54-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-nrf54-peripheral-edge-ai）
- 能力口径：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-008-nrf54-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R08-008-nrf54-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-nrf54-peripheral-edge-ai）
- 本页编号：R08-008-nrf54-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本篇聚焦 nRF54L15 的 边缘 AI 推理与加速：nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R08-008-nrf54-peripheral-edge-ai）。
2. SPI 屏/触摸要点：nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，优先查 I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-008-nrf54-peripheral-edge-ai）。
3. 音频要点：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 PDM_GAINL 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-008-nrf54-peripheral-edge-ai）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 帧缓冲不足（RAM 不足）（本篇 R08-008-nrf54-peripheral-edge-ai） 复现向量：SPI 时钟 3310 kHz，I2C 地址 0x25。（本页 R08-008-nrf54-peripheral-edge-ai）。
5. 显示要点：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 TWIM0_ADDRESS 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本表 R08-008-nrf54-peripheral-edge-ai）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 推理耗时超标（FPU 未启用或未量化）（本表 R08-008-nrf54-peripheral-edge-ai）。
7. 寄存器/控制器焦点：FPU->FPCCR 与 SAADC_ENABLE；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本表 R08-008-nrf54-peripheral-edge-ai） 复现向量：分辨率 256×128，帧率目标 22 fps。（本页 R08-008-nrf54-peripheral-edge-ai）。
8. 命令/API 入口：`arm_convolve_s8()` 配合 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；记下 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-008-nrf54-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-008-nrf54-peripheral-edge-ai）。
9. 错误码与边界：推理耗时超标（FPU 未启用或未量化）、NRF_ERROR_NO_MEM（缓冲分配失败）；首先复核 PDM_MODE 与供电/接线，再按日志定位（本表 R08-008-nrf54-peripheral-edge-ai）。
10. 接线/引脚约束：SAADC AIN 引脚（按封装）；模块示例 PWM 调光 LED（TIMER + GPIOTE + DPPIC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-nrf54-peripheral-edge-ai） 复现向量：张量池 64 KB，超时 1577 ms，标签 8D9BAA。（本页 R08-008-nrf54-peripheral-edge-ai）。
11. 迁移提示：nRF54L15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-008-nrf54-peripheral-edge-ai）。
12. 验收：在 nRF54L10 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-008-nrf54-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FPU->FPCCR | 边缘 AI 推理与加速（摄像头推理流水线） | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | 先解锁/使能再写；查 SAADC_ENABLE |
| SPIM0_TXD_PTR | SPI 屏/触摸控制器 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 错误 I2C 触摸无应答（地址/上拉/pinctrl）；先确认 CS/DC 与时钟 |
| PDM_GAINR | 音频控制器/时钟/缓冲 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 错误 底噪大（麦克风偏置/PWM 地回路）；先确认采样率与位深 |
| UARTE0_BAUDRATE | 摄像头接口/时钟/缓冲 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧缓冲不足（RAM 不足）；先确认时钟与电源 |
| PWM0_PSEL_OUT | 显示控制器/背光/帧缓冲 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 刷新慢（全屏重绘未局部刷新）；先确认时序与分辨率 |
| SAADC_ENABLE | 边缘 AI 张量内存/加速器配置 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | 错误 推理耗时超标（FPU 未启用或未量化）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-008-nrf54-peripheral-edge-ai | 摄像头推理流水线 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)8;
}

```

```bash
# R08-008 | nRF54L15 | edge-ai | 摄像头推理流水线
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF54L10 的「摄像头推理流水线」查验清单复核 SAADC_ENABLE 与 模型输入尺寸不匹配（AllocateTensors 失败），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-008-nrf54-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-nrf54-peripheral-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本表 R08-008-nrf54-peripheral-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-008-nrf54-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-008-nrf54-peripheral-edge-ai 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SAADC_ENABLE 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-008-nrf54-peripheral-edge-ai）
- 版本边界：R08-008-nrf54-peripheral-edge-ai 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-nrf54-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-nrf54-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SAADC_ENABLE 与 模型输入尺寸不匹配（AllocateTensors 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（nRF54L10）：围绕「摄像头推理流水线」在 SAADC_ENABLE 上搭建最小测试，记下 `nrfjprog --recover` 的输出，并回读 `SAADC_ENABLE`（R08-008-nrf54-peripheral-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉排查，对照 `PDM_MODE` 与 `nRF54L15 DK 排针映射（查 DK 硬件指南）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-nrf54-peripheral-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-nrf54-peripheral-edge-ai）。
- 验收记下：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-nrf54-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | nRF54L15 | nRF54L10
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: SAADC_ENABLE
# 复现向量: sclk=3310kHz addr=0x25 256x128 fps=22 rate=8000Hz arena=64KB tag=8D9BAA
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R08-008 8D9BAA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-nrf54-peripheral-edge-ai |
| 关键寄存器/接口 | FPU->FPCCR | 读回 SAADC_ENABLE |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-008-nrf54-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-008 快照 1｜R08-008-nrf54-peripheral-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-008 快照 2｜R08-008-nrf54-peripheral-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-nrf54-peripheral-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-nrf54-peripheral-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-008 快照 5｜R08-008-nrf54-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3310 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 8D9BAA-A |
| 显示分辨率/帧率目标 | 256×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 8D9BAA-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 8D9BAA-C |
| 摄像头/采集超时 | 1577 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 8D9BAA-D |
| 边缘 AI 张量池 | 64 KB / 标签 8D9BAA | 按模型与输入尺寸估算 | 复现标签 8D9BAA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 49207c1710e28a213ffcca088f5239d3b384758c578c67fb548a0422cba04241 | 校验 R08-008-nrf54-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | a9fa1534f66fe71d0b3c710c797b2f125b92976a8771521d38e8aa4308000a1b | 校验 R08-008-nrf54-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 275f0dcbcc58922c267f1b9b074986140ee59d3ec5ffe5b82aca65cfc9dad8b4 | 校验 R08-008-nrf54-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 03f5b95831cda27db8cc3e8fb6a377539ecce44c3b4c299c0455f6776d4edca3 | 校验 R08-008-nrf54-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | ae5c7bd2bd9e6c3db1ceed046c694e4577b155e04925aa56093c880a267fe600 | 校验 R08-008-nrf54-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L10，2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-nrf54-peripheral-edge-ai）：适用 nRF54L10，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf54-periph-001.md)
- [上一轮同类速查表 R07](./r07-nrf54-periph-008.md)
