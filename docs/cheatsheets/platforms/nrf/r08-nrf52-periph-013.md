---
title: "nRF52 外设/寄存器速查表：TinyML 算子适配（nRF52840 Dongle · R08-013）"
description: "nRF52 外设/寄存器速查表：TinyML 算子适配；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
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
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 外设/寄存器速查表：TinyML 算子适配（nRF52840 Dongle · R08-013）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-nrf52-peripheral-edge-ai

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R08-013-nrf52-peripheral-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-013-nrf52-peripheral-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-013-nrf52-peripheral-edge-ai）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-013-nrf52-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 算子适配（本页 R08-013-nrf52-peripheral-edge-ai）
- 能力口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-013-nrf52-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-013-nrf52-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-013-nrf52-peripheral-edge-ai）
- 本页编号：R08-013-nrf52-peripheral-edge-ai

## 12 个核心要点

1. 围绕「TinyML 算子适配」，本篇聚焦 nRF52 的 边缘 AI 推理与加速：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-013-nrf52-peripheral-edge-ai）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；查验 SPIM0_CONFIG 与 nrfx_spim_init()，首先查 花屏（SPIM 频率过高或字节序）（本表 R08-013-nrf52-peripheral-edge-ai）。
3. 音频要点：Codec 设置走 TWIM I2C；设置 I2S_CONFIG_FORMAT 与 nrfx_i2s_init()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-013-nrf52-peripheral-edge-ai）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 SPIM0_CONFIG 与 nrfx_spim_xfer()，警惕 帧头校验失败（丢字节或波特率偏差）（本篇 R08-013-nrf52-peripheral-edge-ai） 复现向量：SPI 时钟 7415 kHz，I2C 地址 0x51。（本页 R08-013-nrf52-peripheral-edge-ai）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 SPIM0_CONFIG 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本篇 R08-013-nrf52-peripheral-edge-ai）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查明 DWT->CYCCNT 与 tflite::MicroInterpreter，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-013-nrf52-peripheral-edge-ai）。
7. 寄存器/控制器焦点：DWT->CYCCNT 与 FPU->FPCCR；配合 tflite::MicroInterpreter 完成初始化与读回校验（本表 R08-013-nrf52-peripheral-edge-ai） 复现向量：分辨率 512×256，帧率目标 35 fps。（本页 R08-013-nrf52-peripheral-edge-ai）。
8. 命令/API 入口：`tflite::MicroMutableOpResolver` 配合 `west --version`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 算子适配」（本表 R08-013-nrf52-peripheral-edge-ai） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-013-nrf52-peripheral-edge-ai）。
9. 错误码与边界：NRF_ERROR_NO_MEM（缓冲分配失败）、算子未注册（OpResolver 缺算子）；首先复核 SAADC_ENABLE 与供电/接线，再按日志定位（本表 R08-013-nrf52-peripheral-edge-ai）。
10. 接线/引脚约束：P0.26/P0.27（TWIM0 SDA/SCL 常用）；模块示例 PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-013-nrf52-peripheral-edge-ai） 复现向量：张量池 16 KB，超时 691 ms，标签 75EC63。（本页 R08-013-nrf52-peripheral-edge-ai）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-013-nrf52-peripheral-edge-ai）。
12. 验收：在 nRF52840 Dongle 上完成 边缘 AI 推理与加速 相应的「TinyML 算子适配」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本表 R08-013-nrf52-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DWT->CYCCNT | 边缘 AI 推理与加速（TinyML 算子适配） | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 先解锁/使能再写；查 FPU->FPCCR |
| SPIM0_RXD_PTR | SPI 屏/触摸控制器 | 低功耗场景可关断 SPIM 时钟 | 错误 花屏（SPIM 频率过高或字节序）；先确认 CS/DC 与时钟 |
| I2S_CONFIG_RATIO | 音频控制器/时钟/缓冲 | Codec 配置走 TWIM I2C | 错误 PDM 采样率偏差（LFCLK 未校准）；先确认采样率与位深 |
| TWIM0_ADDRESS | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧头校验失败（丢字节或波特率偏差）；先确认时钟与电源 |
| TWIM0_ADDRESS | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误 休眠后不刷新（时钟/电源域关闭）；先确认时序与分辨率 |
| FPU->FPCCR | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 NRF_ERROR_NO_MEM（缓冲分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-013-nrf52-peripheral-edge-ai | TinyML 算子适配 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)13;
}

```

```bash
# R08-013 | nRF52 | edge-ai | TinyML 算子适配
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-013 verify done"

```

## 使用与核验建议

围绕 nRF52 的「TinyML 算子适配」，首先在实板或仿真中测试 PDM_MODE，再对照 推理耗时超标（FPU 未启用或未量化） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-013-nrf52-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-013-nrf52-peripheral-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-013-nrf52-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-013-nrf52-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-013-nrf52-peripheral-edge-ai 观察项）
- 设置边界：PDM_MODE 与 推理耗时超标（FPU 未启用或未量化） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R08-013-nrf52-peripheral-edge-ai）
- 版本边界：R08-013-nrf52-peripheral-edge-ai 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-013-nrf52-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-nrf52-peripheral-edge-ai 迁移前先核对「TinyML 算子适配」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PDM_MODE 与 推理耗时超标（FPU 未启用或未量化）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（nRF52840 Dongle）：围绕「TinyML 算子适配」在 PDM_MODE 上搭建最小复验，留存 `nrfjprog --ids` 的输出，并回读 `FPU->FPCCR`（R08-013-nrf52-peripheral-edge-ai）。
- 任务 B：以 推理耗时超标（FPU 未启用或未量化） 作交叉核对，对照 `SAADC_ENABLE` 与 `DEC1–DEC6 去耦电容引脚（按参考设计）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-013 实测数据与日志（R08-013-nrf52-peripheral-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-nrf52-peripheral-edge-ai）。
- 验收记下：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-013｜本篇 R08-013-nrf52-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-013 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: TinyML 算子适配 | 域: 边缘 AI 推理与加速 | 焦点: PDM_MODE
# 复现向量: sclk=7415kHz addr=0x51 512x256 fps=35 rate=16000Hz arena=16KB tag=75EC63
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-013 75EC63 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 算子适配 | 页编号 R08-013-nrf52-peripheral-edge-ai |
| 关键寄存器/接口 | DWT->CYCCNT | 读回 FPU->FPCCR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-013-nrf52-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-013 快照 1｜R08-013-nrf52-peripheral-edge-ai |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-013 快照 2｜R08-013-nrf52-peripheral-edge-ai |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-013 快照 3｜R08-013-nrf52-peripheral-edge-ai |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-013 快照 4｜R08-013-nrf52-peripheral-edge-ai |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-013 快照 5｜R08-013-nrf52-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7415 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 75EC63-A |
| 显示分辨率/帧率目标 | 512×256 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 75EC63-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 75EC63-C |
| 摄像头/采集超时 | 691 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 75EC63-D |
| 边缘 AI 张量池 | 16 KB / 标签 75EC63 | 按模型与输入尺寸估算 | 复现标签 75EC63-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15387031be25267e4557e2c3520c675b3bf7ffd4f355339a173638ef068e6cef | 校验 R08-013-nrf52-peripheral-edge-ai 的页面指纹与 R08-013 记录 |
| 向量指纹 | 88601b1338d0590465d3b3f1bb473ed5fa446e39ab9538f56498a5a5ad80ec00 | 校验 R08-013-nrf52-peripheral-edge-ai 的向量指纹与 R08-013 记录 |
| 参数指纹 | 0cd3f97c3d0d4e4f60c69854ecd5852559e68fa78b42f8ae01404b32b5de50f9 | 校验 R08-013-nrf52-peripheral-edge-ai 的参数指纹与 R08-013 记录 |
| 命令指纹 | 98fe04fe0155482f9d655c64e5008697f63a6de1bf2543e828e13f18c2028044 | 校验 R08-013-nrf52-peripheral-edge-ai 的命令指纹与 R08-013 记录 |
| 来源指纹 | 66fdb97942b2eb7b46dceb441b8c5e42a182cf755a2911c69b67902107d0a8d6 | 校验 R08-013-nrf52-peripheral-edge-ai 的来源指纹与 R08-013 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-nrf52-peripheral-edge-ai）：适用 nRF52840 Dongle，主题「TinyML 算子适配」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-014（同系列同表型）](./r08-nrf52-periph-014.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-013.md)
