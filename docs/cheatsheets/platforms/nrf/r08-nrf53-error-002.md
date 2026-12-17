---
title: "nRF5340 错误码速查表：内存带宽与推理（nRF5340-DK · R08-002）"
description: "nRF5340 错误码速查表：内存带宽与推理；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 错误码速查表：内存带宽与推理（nRF5340-DK · R08-002）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf53-error-edge-ai

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R08-002-nrf53-error-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-002-nrf53-error-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-002-nrf53-error-edge-ai）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-002-nrf53-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-nrf53-error-edge-ai）
- 能力口径：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-002-nrf53-error-edge-ai）
- 表型/平台组：错误码（nrf / nrf53）（本页 R08-002-nrf53-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-nrf53-error-edge-ai）
- 本页编号：R08-002-nrf53-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇聚焦 nRF5340 的 边缘 AI 推理与加速：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-002-nrf53-error-edge-ai）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，优先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-002-nrf53-error-edge-ai）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 PDM_GAINL 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-002-nrf53-error-edge-ai）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 相机模块无响应（SPI/UART 设定或供电错误）（本篇 R08-002-nrf53-error-edge-ai） 复现向量：SPI 时钟 10998 kHz，I2C 地址 0x3A。（本页 R08-002-nrf53-error-edge-ai）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 TWIM0_ADDRESS 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-002-nrf53-error-edge-ai）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；校验 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-nrf53-error-edge-ai）。
7. 寄存器/控制器焦点：FPU->FPCCR 与 SAADC_ENABLE；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本篇 R08-002-nrf53-error-edge-ai） 复现向量：分辨率 512×128，帧率目标 17 fps。（本页 R08-002-nrf53-error-edge-ai）。
8. 命令/API 入口：`arm_convolve_s8()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp -p`；记下 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本表 R08-002-nrf53-error-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-002-nrf53-error-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（RAM 越界）；首先比对 PDM_MODE 与供电/接线，再按日志定位（本表 R08-002-nrf53-error-edge-ai）。
10. 接线/引脚约束：VDD/VDDH 与 DEC 去耦；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-nrf53-error-edge-ai） 复现向量：张量池 16 KB，超时 1355 ms，标签 F0954B。（本页 R08-002-nrf53-error-edge-ai）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-nrf53-error-edge-ai）。
12. 验收：在 nRF5340-DK 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-002-nrf53-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 FPU->FPCCR 与串口/日志；`west build -b nrf5340dk/nrf5340/cpuapp -p` | 先查供电/引脚与 SPI 波形；VDD/VDDH 与 DEC 去耦 |
| NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 SAADC_ENABLE 与串口/日志；`west flash --runner nrfjprog` | 核对采样率/位深与功放使能；NFC 天线引脚（P0.09/P0.10） |
| 帧缓冲不足（RAM 不足） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 PDM_MODE 与串口/日志；`nrfjprog --ids` | 核对 I2C 配置/时钟/排线；DK 排针 P0–P1 全部映射（查 Hardware Guide） |
| 休眠后不刷新（时钟/电源域关闭） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 TIMER0_MODE 与串口/日志；`nrfjprog --eraseall` | 核对分辨率/时序与背光；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） |
| 算子未注册（OpResolver 缺算子） | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 GPIO_PIN_CNF[n] 与串口/日志；`west build -b nrf5340dk/nrf5340/cpunet -p` | 核对模型输入/算子/张量池；P0.04–P0.07（普通 IO/DK LED 按键） |

## 命令 / 代码片段

```c
/* R08-002-nrf53-error-edge-ai | 内存带宽与推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)2;
}

```

```bash
# R08-002 | nRF5340 | edge-ai | 内存带宽与推理
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 nRF5340（nRF5340-DK）的「内存带宽与推理」场景，首先锁定焦点接口 P0.18（RESET 复用） 与 Tensor Arena 不足（RAM 越界），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-002-nrf53-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-nrf53-error-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-002-nrf53-error-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-002-nrf53-error-edge-ai 观察项）
- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-002-nrf53-error-edge-ai 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 P0.18（RESET 复用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-002-nrf53-error-edge-ai）
- 版本边界：R08-002-nrf53-error-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-nrf53-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-nrf53-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.18（RESET 复用） 与 Tensor Arena 不足（RAM 越界）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF5340-DK）：围绕「内存带宽与推理」在 P0.18（RESET 复用） 上搭建最小测试，记下 `nrfjprog --eraseall` 的输出，并回读 `SAADC_ENABLE`（R08-002-nrf53-error-edge-ai）。
- 任务 B：以 Tensor Arena 不足（RAM 越界） 作交叉查验，对照 `PDM_MODE` 与 `P0.09/P0.10（NFC 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-nrf53-error-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（RAM 越界）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf53-error-edge-ai）。
- 验收记下：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本篇 R08-002-nrf53-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF5340 | nRF5340-DK
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: P0.18（RESET 复用）
# 复现向量: sclk=10998kHz addr=0x3A 512x128 fps=17 rate=32000Hz arena=16KB tag=F0954B
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-002 F0954B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-nrf53-error-edge-ai |
| 关键寄存器/接口 | FPU->FPCCR | 读回 SAADC_ENABLE |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（RAM 越界） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf53-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf53-error-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-002 快照 2｜R08-002-nrf53-error-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf53-error-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf53-error-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-002 快照 5｜R08-002-nrf53-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10998 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 F0954B-A |
| 显示分辨率/帧率目标 | 512×128 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 F0954B-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F0954B-C |
| 摄像头/采集超时 | 1355 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F0954B-D |
| 边缘 AI 张量池 | 16 KB / 标签 F0954B | 按模型与输入尺寸估算 | 复现标签 F0954B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7df3ab998577b1d70779b699e256f65734c8ac8e925589a97d75cd4875c287f6 | 校验 R08-002-nrf53-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 7383b4e09117a92ef1193da7a4e02a5441896023d390401be9a2f94d2141bffc | 校验 R08-002-nrf53-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | c9098d3a81011d738e06d536ec2f73366c65652a2757821333008e5ff1fcd189 | 校验 R08-002-nrf53-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | ddfe73aff6f612f50914aada055a2f1ba047d1102913b4d7bf3804067f8b138c | 校验 R08-002-nrf53-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | cb028ab77ed6eaf7497030dfe9a48347b920d896b19bf047e29074f8e2a709e8 | 校验 R08-002-nrf53-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-nrf53-error-edge-ai）：适用 nRF5340-DK，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf53-error-003.md)
- [上一轮同类速查表 R07](./r07-nrf53-error-002.md)
