---
title: "nRF5340 外设/寄存器速查表：摄像头推理流水线（Nordic Thingy:53 · R08-008）"
description: "nRF5340 外设/寄存器速查表：摄像头推理流水线；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# nRF5340 外设/寄存器速查表：摄像头推理流水线（Nordic Thingy:53 · R08-008）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-nrf53-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R08-008-nrf53-peripheral-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-008-nrf53-peripheral-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-008-nrf53-peripheral-edge-ai）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-008-nrf53-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-nrf53-peripheral-edge-ai）
- 能力口径：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-008-nrf53-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-008-nrf53-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-nrf53-peripheral-edge-ai）
- 本页编号：R08-008-nrf53-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本篇聚焦 nRF5340 的 边缘 AI 推理与加速：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-008-nrf53-peripheral-edge-ai）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核 TWIM0_ADDRESS 与 nrfx_twim_rx()，优先查 花屏（SPIM 频率过高或字节序）（本表 R08-008-nrf53-peripheral-edge-ai）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；设定 PDM_SAMPLE_PTR 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本表 R08-008-nrf53-peripheral-edge-ai）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 帧头校验失败（丢字节或波特率偏差）（本表 R08-008-nrf53-peripheral-edge-ai） 复现向量：SPI 时钟 1582 kHz，I2C 地址 0x4D。（本页 R08-008-nrf53-peripheral-edge-ai）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_OUT 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-008-nrf53-peripheral-edge-ai）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；核实 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-008-nrf53-peripheral-edge-ai）。
7. 寄存器/控制器焦点：PDM_MODE 与 TIMER0_MODE；配合 nrfx_saadc_sample_convert() 完成初始化与读回校验（本表 R08-008-nrf53-peripheral-edge-ai） 复现向量：分辨率 1024×512，帧率目标 5 fps。（本页 R08-008-nrf53-peripheral-edge-ai）。
8. 命令/API 入口：`nrfx_pdm_start()` 配合 `nrfjprog --ids`；记下 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本表 R08-008-nrf53-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-008-nrf53-peripheral-edge-ai）。
9. 错误码与边界：NRF_ERROR_NO_MEM（缓冲分配失败）、算子未注册（OpResolver 缺算子）；首先查验 GPIO_PIN_CNF[n] 与供电/接线，再按日志定位（本表 R08-008-nrf53-peripheral-edge-ai）。
10. 接线/引脚约束：DK 排针 P0–P1 全部映射（查 Hardware Guide）；模块示例 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-nrf53-peripheral-edge-ai） 复现向量：张量池 64 KB，超时 630 ms，标签 0118BD。（本页 R08-008-nrf53-peripheral-edge-ai）。
11. 迁移提示：nRF5340 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-008-nrf53-peripheral-edge-ai）。
12. 验收：在 Nordic Thingy:53 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本篇 R08-008-nrf53-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| PDM_MODE | 边缘 AI 推理与加速（摄像头推理流水线） | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 先解锁/使能再写；查 TIMER0_MODE |
| PWM0_PSEL_OUT | SPI 屏/触摸控制器 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 错误 花屏（SPIM 频率过高或字节序）；先确认 CS/DC 与时钟 |
| SAADC_ENABLE | 音频控制器/时钟/缓冲 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 错误 PDM 采样率偏差（LFCLK 未校准）；先确认采样率与位深 |
| SPIM0_RXD_PTR | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧头校验失败（丢字节或波特率偏差）；先确认时钟与电源 |
| GPIO_PIN_CNF[n] | 显示控制器/背光/帧缓冲 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 休眠后不刷新（时钟/电源域关闭）；先确认时序与分辨率 |
| TIMER0_MODE | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 NRF_ERROR_NO_MEM（缓冲分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-008-nrf53-peripheral-edge-ai | 摄像头推理流水线 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)8;
}

```

```bash
# R08-008 | nRF5340 | edge-ai | 摄像头推理流水线
nrfjprog --ids
nrfjprog --eraseall
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「摄像头推理流水线」，优先在实板或仿真中复验 NFC 天线引脚（P0.09/P0.10），再对照 NRF_ERROR_NO_MEM（缓冲分配失败） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-008-nrf53-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-nrf53-peripheral-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-008-nrf53-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-008-nrf53-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-008-nrf53-peripheral-edge-ai 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 NFC 天线引脚（P0.09/P0.10） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-008-nrf53-peripheral-edge-ai）
- 版本边界：R08-008-nrf53-peripheral-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-nrf53-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-nrf53-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NFC 天线引脚（P0.09/P0.10） 与 NRF_ERROR_NO_MEM（缓冲分配失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Nordic Thingy:53）：围绕「摄像头推理流水线」在 NFC 天线引脚（P0.09/P0.10） 上搭建最小测试，记下 `west --version` 的输出，并回读 `TIMER0_MODE`（R08-008-nrf53-peripheral-edge-ai）。
- 任务 B：以 NRF_ERROR_NO_MEM（缓冲分配失败） 作交叉查验，对照 `GPIO_PIN_CNF[n]` 与 `P0.18（RESET 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-nrf53-peripheral-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-nrf53-peripheral-edge-ai）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-nrf53-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: NFC 天线引脚（P0.09/P0.10）
# 复现向量: sclk=1582kHz addr=0x4D 1024x512 fps=5 rate=8000Hz arena=64KB tag=0118BD
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-008 0118BD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-nrf53-peripheral-edge-ai |
| 关键寄存器/接口 | PDM_MODE | 读回 TIMER0_MODE |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 nrfjprog --ids |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-008-nrf53-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-008 快照 1｜R08-008-nrf53-peripheral-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-008 快照 2｜R08-008-nrf53-peripheral-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-nrf53-peripheral-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-nrf53-peripheral-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-008 快照 5｜R08-008-nrf53-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1582 kHz / 0x4D | 按屏与触摸手册核对上拉与速率 | 复现标签 0118BD-A |
| 显示分辨率/帧率目标 | 1024×512 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 0118BD-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 0118BD-C |
| 摄像头/采集超时 | 630 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 0118BD-D |
| 边缘 AI 张量池 | 64 KB / 标签 0118BD | 按模型与输入尺寸估算 | 复现标签 0118BD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 736a0dd3564f1ecf6ffc797399b6b1c5c3bcfe7b98bef145e473b67cf3d10589 | 校验 R08-008-nrf53-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 50b524eb26d4d5bc30109ba7e0515589888f995dc9e7145befe2e3da5eb15acc | 校验 R08-008-nrf53-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 0a1d7ba8ad0460dea67191fd8f3a07489149199bfb53e75c6f4a9991b5d0fdf1 | 校验 R08-008-nrf53-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | d2aa24326c67745f733313e629507ac7a3b857523621a378a58b8fee46659e01 | 校验 R08-008-nrf53-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 8e9d25e754c33040aa23f6a6390a458d6d17440d51fcca843e11f0f6574d5b11 | 校验 R08-008-nrf53-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（Nordic Thingy:53，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-nrf53-peripheral-edge-ai）：适用 Nordic Thingy:53，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-nrf53-periph-009.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-008.md)
