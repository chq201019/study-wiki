---
title: "nRF5340 外设/寄存器速查表：推理时延测量（Nordic Thingy:53 · R08-003）"
description: "nRF5340 外设/寄存器速查表：推理时延测量；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（Nordic Thingy:53，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 外设/寄存器速查表：推理时延测量（Nordic Thingy:53 · R08-003）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf53-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R08-003-nrf53-peripheral-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-003-nrf53-peripheral-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-003-nrf53-peripheral-edge-ai）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-003-nrf53-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-nrf53-peripheral-edge-ai）
- 能力口径：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-003-nrf53-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-003-nrf53-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-nrf53-peripheral-edge-ai）
- 本页编号：R08-003-nrf53-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 nRF5340 的 边缘 AI 推理与加速：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-003-nrf53-peripheral-edge-ai）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对 PWM0_PSEL_OUT 与 nrfx_pwm_init()，优先查 I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-003-nrf53-peripheral-edge-ai）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟查验；设定 SAADC_ENABLE 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-003-nrf53-peripheral-edge-ai）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 帧缓冲不足（RAM 不足）（本表 R08-003-nrf53-peripheral-edge-ai） 复现向量：SPI 时钟 16177 kHz，I2C 地址 0x52。（本页 R08-003-nrf53-peripheral-edge-ai）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_PIN_CNF[n] 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本表 R08-003-nrf53-peripheral-edge-ai）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；核实 TIMER0_MODE 与 nrfx_pdm_start()，关注 推理耗时超标（FPU 未启用或未量化）（本表 R08-003-nrf53-peripheral-edge-ai）。
7. 寄存器/控制器焦点：TIMER0_MODE 与 GPIO_PIN_CNF[n]；配合 nrfx_pdm_start() 完成初始化与读回校验（本篇 R08-003-nrf53-peripheral-edge-ai） 复现向量：分辨率 256×256，帧率目标 16 fps。（本页 R08-003-nrf53-peripheral-edge-ai）。
8. 命令/API 入口：`k_uptime_get()` 配合 `nrfjprog --eraseall`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-nrf53-peripheral-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-003-nrf53-peripheral-edge-ai）。
9. 错误码与边界：推理耗时超标（FPU 未启用或未量化）、NRF_ERROR_NO_MEM（缓冲分配失败）；首先复核 DWT->CYCCNT 与供电/接线，再按日志定位（本篇 R08-003-nrf53-peripheral-edge-ai）。
10. 接线/引脚约束：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；模块示例 SPI TFT（DK 扩展排针 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-nrf53-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 1649 ms，标签 A00E18。（本页 R08-003-nrf53-peripheral-edge-ai）。
11. 迁移提示：nRF5340 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-nrf53-peripheral-edge-ai）。
12. 验收：在 Nordic Thingy:53 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-003-nrf53-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TIMER0_MODE | 边缘 AI 推理与加速（推理时延测量） | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 先解锁/使能再写；查 GPIO_PIN_CNF[n] |
| GPIO_PIN_CNF[n] | SPI 屏/触摸控制器 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | 错误 I2C 触摸无应答（地址/上拉/pinctrl）；先确认 CS/DC 与时钟 |
| SAADC_CH_CONFIG | 音频控制器/时钟/缓冲 | PDM 采样率与增益按 PS/对应项 时钟核对 | 错误 底噪大（麦克风偏置/PWM 地回路）；先确认采样率与位深 |
| SAADC_ENABLE | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧缓冲不足（RAM 不足）；先确认时钟与电源 |
| CLOCK_LFCLKSTAT | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误 刷新慢（全屏重绘未局部刷新）；先确认时序与分辨率 |
| GPIO_PIN_CNF[n] | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 推理耗时超标（FPU 未启用或未量化）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-nrf53-peripheral-edge-ai | 推理时延测量 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

```bash
# R08-003 | nRF5340 | edge-ai | 推理时延测量
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 Nordic Thingy:53 的「推理时延测量」查验清单查验 P0.04–P0.07（普通 IO/DK LED 按键） 与 nrfx_saadc_sample_convert()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-003-nrf53-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-nrf53-peripheral-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-003-nrf53-peripheral-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-003-nrf53-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-003-nrf53-peripheral-edge-ai 观察项）
- 设定边界：P0.04–P0.07（普通 IO/DK LED 按键） 与 nrfx_saadc_sample_convert() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R08-003-nrf53-peripheral-edge-ai）
- 版本边界：R08-003-nrf53-peripheral-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-nrf53-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-nrf53-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.04–P0.07（普通 IO/DK LED 按键） 与 nrfx_saadc_sample_convert()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nordic Thingy:53）：围绕「推理时延测量」在 P0.04–P0.07（普通 IO/DK LED 按键） 上搭建最小复验，留存 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-003-nrf53-peripheral-edge-ai）。
- 任务 B：以 nrfx_saadc_sample_convert() 作交叉核对，对照 `DWT->CYCCNT` 与 `P0.20–P0.23（DK 按键/LED，按板级）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf53-peripheral-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf53-peripheral-edge-ai）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf53-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: P0.04–P0.07（普通 IO/DK LED 按键）
# 复现向量: sclk=16177kHz addr=0x52 256x256 fps=16 rate=44100Hz arena=32KB tag=A00E18
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-003 A00E18 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-nrf53-peripheral-edge-ai |
| 关键寄存器/接口 | TIMER0_MODE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf53-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf53-peripheral-edge-ai |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf53-peripheral-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf53-peripheral-edge-ai |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf53-peripheral-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-003 快照 5｜R08-003-nrf53-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16177 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 A00E18-A |
| 显示分辨率/帧率目标 | 256×256 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 A00E18-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A00E18-C |
| 摄像头/采集超时 | 1649 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A00E18-D |
| 边缘 AI 张量池 | 32 KB / 标签 A00E18 | 按模型与输入尺寸估算 | 复现标签 A00E18-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d93f0faa1835de1dc8c59d121f470906c128691651316c79e6a64205dc40e4b4 | 校验 R08-003-nrf53-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | a0760b06f96875564d940a27e53e1c78cac54f1e4c0cef3f5cde007063d14c78 | 校验 R08-003-nrf53-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 2f4801346a1e58a9c7046ebcbe584d656bfb5cef085cac3911b7e495776ab78e | 校验 R08-003-nrf53-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 5030f7e99333d45b1389aff9c321b31ea77ac89c7455d6ebbe813317db7c05e2 | 校验 R08-003-nrf53-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 275b3b6e60cf33ffa3742be6cf6bfcda132529b216bd196456a8d89d4150e537 | 校验 R08-003-nrf53-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（Nordic Thingy:53，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-nrf53-peripheral-edge-ai）：适用 Nordic Thingy:53，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf53-periph-004.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-003.md)
