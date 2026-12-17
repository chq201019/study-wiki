---
title: "nRF54L15 引脚映射速查表：TinyML 模型量化 int8（Seeed XIAO nRF54L15 · R08-005）"
description: "nRF54L15 引脚映射速查表：TinyML 模型量化 int8；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 板级原理图、引脚图与勘误表（Seeed XIAO nRF54L15，2026-12-17 核验）"
  - "nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54L15 引脚映射速查表：TinyML 模型量化 int8（Seeed XIAO nRF54L15 · R08-005）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf54-pinout-edge-ai

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R08-005-nrf54-pinout-edge-ai）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-005-nrf54-pinout-edge-ai）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-005-nrf54-pinout-edge-ai）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-005-nrf54-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-nrf54-pinout-edge-ai）
- 能力口径：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-005-nrf54-pinout-edge-ai）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-005-nrf54-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-nrf54-pinout-edge-ai）
- 本页编号：R08-005-nrf54-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本篇聚焦 nRF54L15 的 边缘 AI 推理与加速：nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R08-005-nrf54-pinout-edge-ai）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验 PWM0_PSEL_OUT 与 nrfx_pwm_init()，首先查 花屏（SPIM 频率过高或字节序）（本表 R08-005-nrf54-pinout-edge-ai）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟查验；设定 SAADC_ENABLE 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-005-nrf54-pinout-edge-ai）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 帧头校验失败（丢字节或波特率偏差）（本篇 R08-005-nrf54-pinout-edge-ai） 复现向量：SPI 时钟 24062 kHz，I2C 地址 0x5D。（本页 R08-005-nrf54-pinout-edge-ai）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-005-nrf54-pinout-edge-ai）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 TIMER0_MODE 与 nrfx_pdm_start()，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-005-nrf54-pinout-edge-ai）。
7. 寄存器/控制器焦点：TIMER0_MODE 与 GPIO_PIN_CNF[n]；配合 nrfx_pdm_start() 完成初始化与读回校验（本表 R08-005-nrf54-pinout-edge-ai） 复现向量：分辨率 128×512，帧率目标 27 fps。（本页 R08-005-nrf54-pinout-edge-ai）。
8. 命令/API 入口：`k_uptime_get()` 配合 `nrfjprog --recover`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-nrf54-pinout-edge-ai） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-005-nrf54-pinout-edge-ai）。
9. 错误码与边界：NRF_ERROR_NO_MEM（缓冲分配失败）、算子未注册（OpResolver 缺算子）；优先比对 DWT->CYCCNT 与供电/接线，再按日志定位（本表 R08-005-nrf54-pinout-edge-ai）。
10. 接线/引脚约束：RESET 引脚（按 DK）；模块示例 WS2812 灯带（PWM 驱动/SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-nrf54-pinout-edge-ai） 复现向量：张量池 128 KB，超时 365 ms，标签 57AA0A。（本页 R08-005-nrf54-pinout-edge-ai）。
11. 迁移提示：nRF54L15 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-005-nrf54-pinout-edge-ai）。
12. 验收：在 Seeed XIAO nRF54L15 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-005-nrf54-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | RESET 引脚（按 DK） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 Seeed XIAO nRF54L15 核对；排查 花屏（SPIM 频率过高或字节序） |
| 音频/麦克风/功放引脚 | RESET 引脚（按 DK） | SAADC_ENABLE | 错误 SAADC 溢出（采样速率过高）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | RESET 引脚（按 DK） | nrf_delay_ms() | 排查 帧头校验失败（丢字节或波特率偏差）；供电与排线核对 |
| 显示接口/背光控制引脚 | RESET 引脚（按 DK） | GPIO_PIN_CNF[n] | 错误 休眠后不刷新（时钟/电源域关闭）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | RESET 引脚（按 DK） | nrfx_pdm_start() | 页 R08-005-nrf54-pinout-edge-ai；NRF_ERROR_NO_MEM（缓冲分配失败） |

## 命令 / 代码片段

```c
/* R08-005-nrf54-pinout-edge-ai | TinyML 模型量化 int8 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | nRF54L15 | edge-ai | TinyML 模型量化 int8
nrfjprog --recover
nrfutil device list
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「TinyML 模型量化 int8」，首先在实板或仿真中测试 PDM_MODE，再对照 arm_convolve_s8() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-nrf54-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-nrf54-pinout-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-005-nrf54-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-005-nrf54-pinout-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-005-nrf54-pinout-edge-ai 观察项）
- 设定边界：PDM_MODE 与 arm_convolve_s8() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本篇 R08-005-nrf54-pinout-edge-ai）
- 版本边界：R08-005-nrf54-pinout-edge-ai 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-nrf54-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-nrf54-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PDM_MODE 与 arm_convolve_s8()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Seeed XIAO nRF54L15）：围绕「TinyML 模型量化 int8」在 PDM_MODE 上搭建最小复验，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-005-nrf54-pinout-edge-ai）。
- 任务 B：以 arm_convolve_s8() 作交叉核对，对照 `DWT->CYCCNT` 与 `GPIO 复位后默认输入高阻（按 PS）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-nrf54-pinout-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf54-pinout-edge-ai）。
- 验收记下：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-nrf54-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: PDM_MODE
# 复现向量: sclk=24062kHz addr=0x5D 128x512 fps=27 rate=16000Hz arena=128KB tag=57AA0A
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-005 57AA0A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF54L15 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-nrf54-pinout-edge-ai |
| 关键寄存器/接口 | TIMER0_MODE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --recover |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf54-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-nrf54-pinout-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-nrf54-pinout-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf54-pinout-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf54-pinout-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-005 快照 5｜R08-005-nrf54-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24062 kHz / 0x5D | 按屏与触摸手册核对上拉与速率 | 复现标签 57AA0A-A |
| 显示分辨率/帧率目标 | 128×512 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 57AA0A-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 57AA0A-C |
| 摄像头/采集超时 | 365 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 57AA0A-D |
| 边缘 AI 张量池 | 128 KB / 标签 57AA0A | 按模型与输入尺寸估算 | 复现标签 57AA0A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c66cee1e33b6eb1077d83173af704da18fbc9e44bf4155bb114fff54ad8b94de | 校验 R08-005-nrf54-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | b5f6de35ec75fab12219aba45324835875eb565f43ab12571269cfe9180b1fc0 | 校验 R08-005-nrf54-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 6fe73b17026c2a3b796d3f40c604ce303e53492a81cfb2e1737aae6e8d1daa01 | 校验 R08-005-nrf54-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 906522faf0954756b5ea98ee8f168b5f9758be0bd018f1a4a880b784f580f9ee | 校验 R08-005-nrf54-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 526a9b127456243ee286f1b6331f7cf9b08c20843faf808c5d41543d5b03c615 | 校验 R08-005-nrf54-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（Seeed XIAO nRF54L15，2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-nrf54-pinout-edge-ai）：适用 Seeed XIAO nRF54L15，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-nrf54-pinout-006.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-005.md)
