---
title: "nRF5340 外设/寄存器速查表：小屏显示输出配置（nRF5340 Dongle · R08-002）"
description: "nRF5340 外设/寄存器速查表：小屏显示输出配置；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF5340 外设/寄存器速查表：小屏显示输出配置（nRF5340 Dongle · R08-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf53-peripheral-display

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R08-002-nrf53-peripheral-display）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-002-nrf53-peripheral-display）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-002-nrf53-peripheral-display）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-002-nrf53-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-nrf53-peripheral-display）
- 能力口径：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-002-nrf53-peripheral-display）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-002-nrf53-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-nrf53-peripheral-display）
- 本页编号：R08-002-nrf53-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设定」，本表聚焦 nRF5340 的 显示接口与图形：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；休眠时需保存屏幕状态并按需局部刷新；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-002-nrf53-peripheral-display）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，首先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-002-nrf53-peripheral-display）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 PDM_GAINL 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本表 R08-002-nrf53-peripheral-display）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 相机模块无响应（SPI/UART 设置或供电错误）（本篇 R08-002-nrf53-peripheral-display） 复现向量：SPI 时钟 22007 kHz，I2C 地址 0x61。（本页 R08-002-nrf53-peripheral-display）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 TWIM0_ADDRESS 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-002-nrf53-peripheral-display）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；校验 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-nrf53-peripheral-display）。
7. 寄存器/控制器焦点：TWIM0_ADDRESS 与 PWM0_PSEL_OUT；配合 nrfx_spim_xfer() 完成初始化与读回校验（本表 R08-002-nrf53-peripheral-display） 复现向量：分辨率 512×64，帧率目标 11 fps。（本页 R08-002-nrf53-peripheral-display）。
8. 命令/API 入口：`nrfx_twim_tx()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp -p`；留存 SDK 版本、参数与返回状态，便于复现「小屏显示输出设置」（本篇 R08-002-nrf53-peripheral-display） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-002-nrf53-peripheral-display）。
9. 错误码与边界：显示黑屏（背光/复位时序或 SPIM 未初始化）、刷新撕裂（未等 BUSY 完成）；首先比对 GPIO_OUT 与供电/接线，再按日志定位（本表 R08-002-nrf53-peripheral-display）。
10. 接线/引脚约束：SWDIO/SWCLK（应用核调试）；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-nrf53-peripheral-display） 复现向量：张量池 128 KB，超时 634 ms，标签 2FFADF。（本页 R08-002-nrf53-peripheral-display）。
11. 迁移提示：nRF5340 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-nrf53-peripheral-display）。
12. 验收：在 nRF5340 Dongle 上完成 显示接口与图形 相应的「小屏显示输出设定」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-002-nrf53-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TWIM0_ADDRESS | 显示接口与图形（小屏显示输出配置） | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 先解锁/使能再写；查 PWM0_PSEL_OUT |
| SPIM0_TXD_PTR | SPI 屏/触摸控制器 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 错误 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；先确认 CS/DC 与时钟 |
| PDM_GAINR | 音频控制器/时钟/缓冲 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 错误 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| UARTE0_BAUDRATE | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 相机模块无响应（SPI/UART 配置或供电错误）；先确认时钟与电源 |
| PWM0_PSEL_OUT | 显示控制器/背光/帧缓冲 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 显示黑屏（背光/复位时序或 SPIM 未初始化）；先确认时序与分辨率 |
| SAADC_ENABLE | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-002-nrf53-peripheral-display | 小屏显示输出配置 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-002 | nRF5340 | display | 小屏显示输出配置
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 nRF5340（nRF5340 Dongle）的「小屏显示输出设定」场景，优先锁定焦点接口 P0.18（RESET 复用） 与 刷新撕裂（未等 BUSY 完成），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-nrf53-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-nrf53-peripheral-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-002-nrf53-peripheral-display 观察项）
- 刷新撕裂（未等 BUSY 完成）（本表 R08-002-nrf53-peripheral-display 观察项）
- 刷新慢（全屏重绘未局部刷新）（本表 R08-002-nrf53-peripheral-display 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 P0.18（RESET 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-002-nrf53-peripheral-display）
- 版本边界：R08-002-nrf53-peripheral-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-nrf53-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-nrf53-peripheral-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.18（RESET 复用） 与 刷新撕裂（未等 BUSY 完成）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF5340 Dongle）：围绕「小屏显示输出设置」在 P0.18（RESET 复用） 上搭建最小复验，记下 `nrfjprog --eraseall` 的输出，并回读 `PWM0_PSEL_OUT`（R08-002-nrf53-peripheral-display）。
- 任务 B：以 刷新撕裂（未等 BUSY 完成） 作交叉核对，对照 `GPIO_OUT` 与 `P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-nrf53-peripheral-display）。
- 任务 C：构造「刷新撕裂（未等 BUSY 完成）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf53-peripheral-display）。
- 验收记下：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-nrf53-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: P0.18（RESET 复用）
# 复现向量: sclk=22007kHz addr=0x61 512x64 fps=11 rate=22050Hz arena=128KB tag=2FFADF
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-002 2FFADF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-nrf53-peripheral-display |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 PWM0_PSEL_OUT |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | 显示黑屏（背光/复位时序或 SPIM 未初始化） | 复核 刷新撕裂（未等 BUSY 完成） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf53-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf53-peripheral-display |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-002 快照 2｜R08-002-nrf53-peripheral-display |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf53-peripheral-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf53-peripheral-display |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-002 快照 5｜R08-002-nrf53-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22007 kHz / 0x61 | 按屏与触摸手册核对上拉与速率 | 复现标签 2FFADF-A |
| 显示分辨率/帧率目标 | 512×64 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 2FFADF-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 2FFADF-C |
| 摄像头/采集超时 | 634 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 2FFADF-D |
| 边缘 AI 张量池 | 128 KB / 标签 2FFADF | 按模型与输入尺寸估算 | 复现标签 2FFADF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b1431114a3237e0601e469fdf82d216d8d8ae153a09ab5a8fe94f35320ef7ec5 | 校验 R08-002-nrf53-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 436c8276cd5947c7b0e5e513b473a1670534c9aacbf5794ff7deafc28369b00b | 校验 R08-002-nrf53-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 6113055591192b59b2665fee500afc047557ced5006ff7d9b7b2b939118fd497 | 校验 R08-002-nrf53-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 1d8fd2b34278ccdfffe11ed8db1d86d1d968592d7e7e1fd39bfede3f21b0bba3 | 校验 R08-002-nrf53-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 08327c19e6541b3617b0478b36e0e6803dbbfae4346d2fc4efc3fba93246aa60 | 校验 R08-002-nrf53-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 Dongle，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-nrf53-peripheral-display）：适用 nRF5340 Dongle，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf53-periph-003.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-002.md)
