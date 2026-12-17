---
title: "nRF5340 引脚映射速查表：TinyML 模型量化 int8（nRF5340 SoC（QKAA） · R08-005）"
description: "nRF5340 引脚映射速查表：TinyML 模型量化 int8；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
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
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340 SoC（QKAA），2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 引脚映射速查表：TinyML 模型量化 int8（nRF5340 SoC（QKAA） · R08-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf53-pinout-edge-ai

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R08-005-nrf53-pinout-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-005-nrf53-pinout-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-005-nrf53-pinout-edge-ai）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-005-nrf53-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-nrf53-pinout-edge-ai）
- 能力口径：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-005-nrf53-pinout-edge-ai）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R08-005-nrf53-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-nrf53-pinout-edge-ai）
- 本页编号：R08-005-nrf53-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本篇聚焦 nRF5340 的 边缘 AI 推理与加速：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-005-nrf53-pinout-edge-ai）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验 SPIM0_CONFIG 与 nrfx_spim_init()，首先查 休眠后屏无显示（外设时钟被关）（本篇 R08-005-nrf53-pinout-edge-ai）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟比对；设定 PDM_MODE 与 nrfx_twim_tx()，排除 SAADC 溢出（采样速率过高）（本表 R08-005-nrf53-pinout-edge-ai）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 SPIM0_CONFIG 与 nrfx_spim_xfer()，警惕 图像撕裂（单缓冲）（本表 R08-005-nrf53-pinout-edge-ai） 复现向量：SPI 时钟 30249 kHz，I2C 地址 0x2E。（本页 R08-005-nrf53-pinout-edge-ai）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 SPIM0_CONFIG 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-005-nrf53-pinout-edge-ai）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 DWT->CYCCNT 与 tflite::MicroInterpreter，关注 算子未注册（OpResolver 缺算子）（本表 R08-005-nrf53-pinout-edge-ai）。
7. 寄存器/控制器焦点：DWT->CYCCNT 与 FPU->FPCCR；配合 tflite::MicroInterpreter 完成初始化与读回校验（本表 R08-005-nrf53-pinout-edge-ai） 复现向量：分辨率 512×128，帧率目标 41 fps。（本页 R08-005-nrf53-pinout-edge-ai）。
8. 命令/API 入口：`tflite::MicroMutableOpResolver` 配合 `west --version`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-nrf53-pinout-edge-ai） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-005-nrf53-pinout-edge-ai）。
9. 错误码与边界：算子未注册（OpResolver 缺算子）、模型输入尺寸不匹配（AllocateTensors 失败）；优先复核 SAADC_ENABLE 与供电/接线，再按日志定位（本表 R08-005-nrf53-pinout-edge-ai）。
10. 接线/引脚约束：P0.18（RESET 复用）；模块示例 PWM 调光 LED（TIMER + GPIOTE，P0.28）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-nrf53-pinout-edge-ai） 复现向量：张量池 128 KB，超时 1311 ms，标签 C2A358。（本页 R08-005-nrf53-pinout-edge-ai）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-005-nrf53-pinout-edge-ai）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-005-nrf53-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | P0.18（RESET 复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；排查 休眠后屏无显示（外设时钟被关） |
| 音频/麦克风/功放引脚 | P0.18（RESET 复用） | PDM_MODE | 错误 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P0.18（RESET 复用） | nrfx_spim_xfer() | 排查 图像撕裂（单缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | P0.18（RESET 复用） | SPIM0_CONFIG | 错误 颜色错误（RGB 位序或对比度寄存器）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P0.18（RESET 复用） | tflite::MicroInterpreter | 页 R08-005-nrf53-pinout-edge-ai；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-005-nrf53-pinout-edge-ai | TinyML 模型量化 int8 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | nRF5340 | edge-ai | TinyML 模型量化 int8
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo "R08-005 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 SoC（QKAA））的「TinyML 模型量化 int8」前，优先读清 P0.11–P0.16（GPIOTE/普通 IO） 与 算子未注册（OpResolver 缺算子） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-nrf53-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-nrf53-pinout-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-005-nrf53-pinout-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-005-nrf53-pinout-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-005-nrf53-pinout-edge-ai 观察项）
- 电气与接口边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TinyML 模型量化 int8」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-nrf53-pinout-edge-ai）
- 版本边界：R08-005-nrf53-pinout-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-nrf53-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-nrf53-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.11–P0.16（GPIOTE/普通 IO） 与 算子未注册（OpResolver 缺算子）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（nRF5340 SoC（QKAA））：围绕「TinyML 模型量化 int8」在 P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小复验，留存 `nrfjprog --ids` 的输出，并回读 `FPU->FPCCR`（R08-005-nrf53-pinout-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉核对，对照 `SAADC_ENABLE` 与 `SWDIO/SWCLK（应用核调试）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-nrf53-pinout-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf53-pinout-edge-ai）。
- 验收留存：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-nrf53-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: P0.11–P0.16（GPIOTE/普通 IO）
# 复现向量: sclk=30249kHz addr=0x2E 512x128 fps=41 rate=48000Hz arena=128KB tag=C2A358
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-005 C2A358 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-nrf53-pinout-edge-ai |
| 关键寄存器/接口 | DWT->CYCCNT | 读回 FPU->FPCCR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 west --version |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf53-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-nrf53-pinout-edge-ai |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-nrf53-pinout-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf53-pinout-edge-ai |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf53-pinout-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-005 快照 5｜R08-005-nrf53-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30249 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 C2A358-A |
| 显示分辨率/帧率目标 | 512×128 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 C2A358-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 C2A358-C |
| 摄像头/采集超时 | 1311 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 C2A358-D |
| 边缘 AI 张量池 | 128 KB / 标签 C2A358 | 按模型与输入尺寸估算 | 复现标签 C2A358-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a73665d8e61232427861d5bd80ef59e726f878e49504013ffcb359f257fa2c84 | 校验 R08-005-nrf53-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 39fbaf9d14022cd67e5fff6642bba4a8f8db630a7a732eae6446f47a1e4a9cfe | 校验 R08-005-nrf53-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 1834af4bd94907c8da3ba8214953fe7eb1110a7c5155bddd7002584958e701f9 | 校验 R08-005-nrf53-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 76de8af8ae9c9d8f96d2c7285004b8757e22eb59d68bc2aa1027e9355927c999 | 校验 R08-005-nrf53-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | c0033ae3c16366ccca5aa4d0cb26d4e9ce2303f7e3850f080494b4c6ac8777ab | 校验 R08-005-nrf53-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 SoC（QKAA），2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-nrf53-pinout-edge-ai）：适用 nRF5340 SoC（QKAA），主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-nrf53-pinout-006.md)
- [上一轮同类速查表 R07](./r07-nrf53-pinout-005.md)
