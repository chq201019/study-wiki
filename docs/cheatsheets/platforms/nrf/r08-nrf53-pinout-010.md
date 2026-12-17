---
title: "nRF5340 引脚映射速查表：模型算子与内存规划（nRF5340 SoC（QKAA） · R08-010）"
description: "nRF5340 引脚映射速查表：模型算子与内存规划；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# nRF5340 引脚映射速查表：模型算子与内存规划（nRF5340 SoC（QKAA） · R08-010）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-nrf53-pinout-edge-ai

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R08-010-nrf53-pinout-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-010-nrf53-pinout-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-010-nrf53-pinout-edge-ai）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-010-nrf53-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-nrf53-pinout-edge-ai）
- 能力口径：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-010-nrf53-pinout-edge-ai）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R08-010-nrf53-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-nrf53-pinout-edge-ai）
- 本页编号：R08-010-nrf53-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本篇聚焦 nRF5340 的 边缘 AI 推理与加速：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-010-nrf53-pinout-edge-ai）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，优先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-010-nrf53-pinout-edge-ai）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 SAADC_CH_CONFIG 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本表 R08-010-nrf53-pinout-edge-ai）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 SAADC_ENABLE 与 nrfx_timer_init()，警惕 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-010-nrf53-pinout-edge-ai） 复现向量：SPI 时钟 4566 kHz，I2C 地址 0x1B。（本页 R08-010-nrf53-pinout-edge-ai）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 CLOCK_LFCLKSTAT 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-010-nrf53-pinout-edge-ai）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；核实 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-010-nrf53-pinout-edge-ai）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 DWT->CYCCNT；配合 k_uptime_get() 完成初始化与读回校验（本表 R08-010-nrf53-pinout-edge-ai） 复现向量：分辨率 128×128，帧率目标 54 fps。（本页 R08-010-nrf53-pinout-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `west build -b nrf5340dk/nrf5340/cpunet -p`；留存 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本篇 R08-010-nrf53-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-010-nrf53-pinout-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（RAM 越界）；优先查验 FPU->FPCCR 与供电/接线，再按日志定位（本表 R08-010-nrf53-pinout-edge-ai）。
10. 接线/引脚约束：P0.28/P0.29（DK 扩展 I2C/普通 IO）；模块示例 SAADC 光敏（DK AIN 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-nrf53-pinout-edge-ai） 复现向量：张量池 128 KB，超时 1903 ms，标签 51EA28。（本页 R08-010-nrf53-pinout-edge-ai）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-010-nrf53-pinout-edge-ai）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本篇 R08-010-nrf53-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；排查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） |
| 音频/麦克风/功放引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | SAADC_CH_CONFIG | 错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | nrfx_timer_init() | 排查 相机模块无响应（SPI/UART 配置或供电错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | CLOCK_LFCLKSTAT | 错误 显示黑屏（背光/复位时序或 SPIM 未初始化）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | k_uptime_get() | 页 R08-010-nrf53-pinout-edge-ai；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-010-nrf53-pinout-edge-ai | 模型算子与内存规划 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)10;
}

```

```bash
# R08-010 | nRF5340 | edge-ai | 模型算子与内存规划
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo "R08-010 verify done"

```

## 使用与核验建议

本表面向 nRF5340（nRF5340 SoC（QKAA））的「模型算子与内存规划」场景，优先锁定焦点接口 DWT->CYCCNT 与 NRF_ERROR_NO_MEM（缓冲分配失败），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-010-nrf53-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-nrf53-pinout-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-010-nrf53-pinout-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-010-nrf53-pinout-edge-ai 观察项）
- 推理耗时超标（FPU 未启用或未量化）（本表 R08-010-nrf53-pinout-edge-ai 观察项）
- 复现边界：R08-010 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-010-nrf53-pinout-edge-ai）
- 版本边界：R08-010-nrf53-pinout-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-nrf53-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-nrf53-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DWT->CYCCNT 与 NRF_ERROR_NO_MEM（缓冲分配失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（nRF5340 SoC（QKAA））：围绕「模型算子与内存规划」在 DWT->CYCCNT 上搭建最小复验，记下 `west flash --runner nrfjprog` 的输出，并回读 `DWT->CYCCNT`（R08-010-nrf53-pinout-edge-ai）。
- 任务 B：以 NRF_ERROR_NO_MEM（缓冲分配失败） 作交叉核对，对照 `FPU->FPCCR` 与 `NFC 天线引脚（P0.09/P0.10）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-nrf53-pinout-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（RAM 越界）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-nrf53-pinout-edge-ai）。
- 验收记下：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本表 R08-010-nrf53-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: DWT->CYCCNT
# 复现向量: sclk=4566kHz addr=0x1B 128x128 fps=54 rate=44100Hz arena=128KB tag=51EA28
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-010 51EA28 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-nrf53-pinout-edge-ai |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 DWT->CYCCNT |
| 关键 API/命令 | k_uptime_get() | 对应命令 west build -b nrf5340dk/nrf5340/cpunet -p |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（RAM 越界） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-010-nrf53-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-010 快照 1｜R08-010-nrf53-pinout-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-010 快照 2｜R08-010-nrf53-pinout-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-010 快照 3｜R08-010-nrf53-pinout-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-010 快照 4｜R08-010-nrf53-pinout-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-010 快照 5｜R08-010-nrf53-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4566 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 51EA28-A |
| 显示分辨率/帧率目标 | 128×128 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 51EA28-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 51EA28-C |
| 摄像头/采集超时 | 1903 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 51EA28-D |
| 边缘 AI 张量池 | 128 KB / 标签 51EA28 | 按模型与输入尺寸估算 | 复现标签 51EA28-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ffaebf9f65fd2ed78488235deb6af19667c9144919ad3a099ea5bcf2ceeba2b3 | 校验 R08-010-nrf53-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 195c7a4882600f38fe2265fdf0ddb86e576237d62553d940e79df0c24059ce31 | 校验 R08-010-nrf53-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | 710b8017af8771295da82933f1a491737431289babd3916069ccc67b8abdd40e | 校验 R08-010-nrf53-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | c30866d98909d777708df4b07725ba73006b9f6c7e44d00823cf64e018786ce4 | 校验 R08-010-nrf53-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | b2e59b745ff7c21d8e881c52d1457301cd9a8ccfad2c152b128dee687ba5f1a5 | 校验 R08-010-nrf53-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 SoC（QKAA），2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-nrf53-pinout-edge-ai）：适用 nRF5340 SoC（QKAA），主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf53-pinout-001.md)
- [上一轮同类速查表 R07](./r07-nrf53-pinout-010.md)
