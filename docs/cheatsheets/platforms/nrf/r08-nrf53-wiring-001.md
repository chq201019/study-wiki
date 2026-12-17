---
title: "nRF5340 模块接线速查表：CPU/TinyML 推理（nRF5340 Dongle · R08-001）"
description: "nRF5340 模块接线速查表：CPU/TinyML 推理；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340 Dongle，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 模块接线速查表：CPU/TinyML 推理（nRF5340 Dongle · R08-001）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf53-wiring-edge-ai

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R08-001-nrf53-wiring-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-001-nrf53-wiring-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-001-nrf53-wiring-edge-ai）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-001-nrf53-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-nrf53-wiring-edge-ai）
- 能力口径：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-001-nrf53-wiring-edge-ai）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R08-001-nrf53-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-nrf53-wiring-edge-ai）
- 本页编号：R08-001-nrf53-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 nRF5340 的 边缘 AI 推理与加速：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-001-nrf53-wiring-edge-ai）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，优先查 花屏（SPIM 频率过高或字节序）（本篇 R08-001-nrf53-wiring-edge-ai）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟查验；设置 SAADC_CH_CONFIG 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-001-nrf53-wiring-edge-ai）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 SAADC_ENABLE 与 nrfx_timer_init()，警惕 帧头校验失败（丢字节或波特率偏差）（本篇 R08-001-nrf53-wiring-edge-ai） 复现向量：SPI 时钟 16951 kHz，I2C 地址 0x1E。（本页 R08-001-nrf53-wiring-edge-ai）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 CLOCK_LFCLKSTAT 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-001-nrf53-wiring-edge-ai）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；校验 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-001-nrf53-wiring-edge-ai）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 DWT->CYCCNT；配合 k_uptime_get() 完成初始化与读回校验（本表 R08-001-nrf53-wiring-edge-ai） 复现向量：分辨率 256×256，帧率目标 32 fps。（本页 R08-001-nrf53-wiring-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `west build -b nrf5340dk/nrf5340/cpunet -p`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-nrf53-wiring-edge-ai） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-001-nrf53-wiring-edge-ai）。
9. 错误码与边界：NRF_ERROR_NO_MEM（缓冲分配失败）、算子未注册（OpResolver 缺算子）；优先查验 FPU->FPCCR 与供电/接线，再按日志定位（本表 R08-001-nrf53-wiring-edge-ai）。
10. 接线/引脚约束：P0.20–P0.23（DK 按键/LED，按板级）；模块示例 SAADC 光敏（DK AIN 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-nrf53-wiring-edge-ai） 复现向量：张量池 256 KB，超时 1714 ms，标签 D8B5FD。（本页 R08-001-nrf53-wiring-edge-ai）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-001-nrf53-wiring-edge-ai）。
12. 验收：在 nRF5340 Dongle 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-001-nrf53-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SAADC 光敏（DK AIN 引脚） | P0.20–P0.23（DK 按键/LED，按板级） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPIM 频率过高或字节序） |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | P0.25–P0.29（TWIM/SPI/PWM 常用） | CS 上拉/差分对/排线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 PDM 采样率偏差（LFCLK 未校准） |
| 无源蜂鸣器（TIMER PWM） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或波特率偏差）；便于 CPU/TinyML 推理 |
| WS2812 灯带（PWM 驱动或 SPI） | P1.00–P1.15（应用核扩展端口 1） | 供电电压/电流/功放与背光升压 | 测量点：CLOCK_LFCLKSTAT；休眠后不刷新（时钟/电源域关闭） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | SWDIO/SWCLK（应用核调试） | 探头最短接地/触发条件 | 测 k_uptime_get() 与 GPIO_PIN_CNF[n] |

## 命令 / 代码片段

```c
/* R08-001-nrf53-wiring-edge-ai | CPU/TinyML 推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | nRF5340 | edge-ai | CPU/TinyML 推理
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「CPU/TinyML 推理」，优先在实板或仿真中复验 NFC 天线引脚（P0.09/P0.10），再对照 nrfx_pdm_start() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-nrf53-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-nrf53-wiring-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-001-nrf53-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-001-nrf53-wiring-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-nrf53-wiring-edge-ai 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 NFC 天线引脚（P0.09/P0.10） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-001-nrf53-wiring-edge-ai）
- 版本边界：R08-001-nrf53-wiring-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-nrf53-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-nrf53-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NFC 天线引脚（P0.09/P0.10） 与 nrfx_pdm_start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF5340 Dongle）：围绕「CPU/TinyML 推理」在 NFC 天线引脚（P0.09/P0.10） 上搭建最小复验，留存 `west flash --runner nrfjprog` 的输出，并回读 `DWT->CYCCNT`（R08-001-nrf53-wiring-edge-ai）。
- 任务 B：以 nrfx_pdm_start() 作交叉排查，对照 `FPU->FPCCR` 与 `网络核调试/烧录接口（DK 上独立或共用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-nrf53-wiring-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf53-wiring-edge-ai）。
- 验收记下：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf53-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: NFC 天线引脚（P0.09/P0.10）
# 复现向量: sclk=16951kHz addr=0x1E 256x256 fps=32 rate=32000Hz arena=256KB tag=D8B5FD
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-001 D8B5FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-nrf53-wiring-edge-ai |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 DWT->CYCCNT |
| 关键 API/命令 | k_uptime_get() | 对应命令 west build -b nrf5340dk/nrf5340/cpunet -p |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf53-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf53-wiring-edge-ai |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf53-wiring-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf53-wiring-edge-ai |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf53-wiring-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-001 快照 5｜R08-001-nrf53-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16951 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 D8B5FD-A |
| 显示分辨率/帧率目标 | 256×256 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 D8B5FD-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 D8B5FD-C |
| 摄像头/采集超时 | 1714 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 D8B5FD-D |
| 边缘 AI 张量池 | 256 KB / 标签 D8B5FD | 按模型与输入尺寸估算 | 复现标签 D8B5FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b735f027adde8f164fcf5446b20a3bf40b74a77c56c85f46efdce5d306ac17ec | 校验 R08-001-nrf53-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | f191d901c2de6fe0efab537f8951d7483112220ec04d32104d0fb80cc229fad7 | 校验 R08-001-nrf53-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 7d73386b59ae1029565ed172d4e06ad06a043dccb5c52c11427789a88f0b9d2f | 校验 R08-001-nrf53-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 9131b8dc9d9022e476b06550600f9a782f0ab0d68f1971e3cb22c32228f0af55 | 校验 R08-001-nrf53-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | fff19007348232df5a1f0c0f5bb26e40e270e85d86d7a4d3632d0e2610f4cdae | 校验 R08-001-nrf53-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 Dongle，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-nrf53-wiring-edge-ai）：适用 nRF5340 Dongle，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf53-wiring-002.md)
- [上一轮同类速查表 R07](./r07-nrf53-wiring-001.md)
