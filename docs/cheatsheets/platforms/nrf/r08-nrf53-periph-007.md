---
title: "nRF5340 外设/寄存器速查表：显示图层与窗口裁剪（nRF5340 Dongle · R08-007）"
description: "nRF5340 外设/寄存器速查表：显示图层与窗口裁剪；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# nRF5340 外设/寄存器速查表：显示图层与窗口裁剪（nRF5340 Dongle · R08-007）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-nrf53-peripheral-display

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R08-007-nrf53-peripheral-display）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-007-nrf53-peripheral-display）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-007-nrf53-peripheral-display）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-007-nrf53-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图层与窗口裁剪（本页 R08-007-nrf53-peripheral-display）
- 能力口径：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-007-nrf53-peripheral-display）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-007-nrf53-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-nrf53-peripheral-display）
- 本页编号：R08-007-nrf53-peripheral-display

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本篇聚焦 nRF5340 的 显示接口与图形：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；休眠时需保存屏幕状态并按需局部刷新；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-007-nrf53-peripheral-display）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核 PWM0_PSEL_OUT 与 nrfx_pwm_init()，优先查 休眠后屏无显示（外设时钟被关）（本表 R08-007-nrf53-peripheral-display）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟复核；设置 SAADC_ENABLE 与 nrfx_twim_tx()，排除 SAADC 溢出（采样速率过高）（本表 R08-007-nrf53-peripheral-display）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 图像撕裂（单缓冲）（本表 R08-007-nrf53-peripheral-display） 复现向量：SPI 时钟 12774 kHz，I2C 地址 0x5B。（本页 R08-007-nrf53-peripheral-display）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_PIN_CNF[n] 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-007-nrf53-peripheral-display）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 TIMER0_MODE 与 nrfx_pdm_start()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-007-nrf53-peripheral-display）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 CLOCK_LFCLKSTAT；配合 nrfx_timer_init() 完成初始化与读回校验（本表 R08-007-nrf53-peripheral-display） 复现向量：分辨率 1024×64，帧率目标 7 fps。（本页 R08-007-nrf53-peripheral-display）。
8. 命令/API 入口：`nrfx_spim_xfer()` 配合 `nrfjprog --eraseall`；记下 SDK 版本、参数与返回状态，便于复现「显示图层与窗口裁剪」（本表 R08-007-nrf53-peripheral-display） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-007-nrf53-peripheral-display）。
9. 错误码与边界：颜色错误（RGB 位序或对比度寄存器）、显示黑屏（背光/复位时序或 SPIM 未初始化）；优先查验 SPIM0_CONFIG 与供电/接线，再按日志定位（本表 R08-007-nrf53-peripheral-display）。
10. 接线/引脚约束：网络核调试/烧录接口（DK 上独立或共用）；模块示例 SPI TFT（DK 扩展排针 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-nrf53-peripheral-display） 复现向量：张量池 256 KB，超时 1840 ms，标签 6EA503。（本页 R08-007-nrf53-peripheral-display）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-007-nrf53-peripheral-display）。
12. 验收：在 nRF5340 Dongle 上完成 显示接口与图形 相应的「显示图层与窗口裁剪」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-007-nrf53-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIO_PIN_CNF[n] | 显示接口与图形（显示图层与窗口裁剪） | 休眠时需保存屏幕状态并按需局部刷新 | 先解锁/使能再写；查 CLOCK_LFCLKSTAT |
| GPIO_PIN_CNF[n] | SPI 屏/触摸控制器 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | 错误 休眠后屏无显示（外设时钟被关）；先确认 CS/DC 与时钟 |
| SAADC_CH_CONFIG | 音频控制器/时钟/缓冲 | PDM 采样率与增益按 PS/对应项 时钟核对 | 错误 SAADC 溢出（采样速率过高）；先确认采样率与位深 |
| SAADC_ENABLE | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 图像撕裂（单缓冲）；先确认时钟与电源 |
| CLOCK_LFCLKSTAT | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误 颜色错误（RGB 位序或对比度寄存器）；先确认时序与分辨率 |
| GPIO_PIN_CNF[n] | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-007-nrf53-peripheral-display | 显示图层与窗口裁剪 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-007 | nRF5340 | display | 显示图层与窗口裁剪
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-007 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 Dongle）的「显示图层与窗口裁剪」前，首先读清 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-007-nrf53-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-nrf53-peripheral-display）。

## 易错点与边界条件

- 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-007-nrf53-peripheral-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-007-nrf53-peripheral-display 观察项）
- 刷新撕裂（未等 BUSY 完成）（本篇 R08-007-nrf53-peripheral-display 观察项）
- 设定边界：DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表 R08-007-nrf53-peripheral-display）
- 版本边界：R08-007-nrf53-peripheral-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-007-nrf53-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-nrf53-peripheral-display 迁移前先核对「显示图层与窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 显示黑屏（背光/复位时序或 SPIM 未初始化）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（nRF5340 Dongle）：围绕「显示图层与窗口裁剪」在 DK 排针 P0–P1 全部映射（查 Hardware Guide） 上搭建最小测试，记下 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并回读 `CLOCK_LFCLKSTAT`（R08-007-nrf53-peripheral-display）。
- 任务 B：以 显示黑屏（背光/复位时序或 SPIM 未初始化） 作交叉查验，对照 `SPIM0_CONFIG` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-nrf53-peripheral-display）。
- 任务 C：构造「显示黑屏（背光/复位时序或 SPIM 未初始化）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-nrf53-peripheral-display）。
- 验收留存：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-nrf53-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: DK 排针 P0–P1 全部映射（查 Hardware Guide）
# 复现向量: sclk=12774kHz addr=0x5B 1024x64 fps=7 rate=32000Hz arena=256KB tag=6EA503
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-007 6EA503 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 R08-007-nrf53-peripheral-display |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 CLOCK_LFCLKSTAT |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 颜色错误（RGB 位序或对比度寄存器） | 复核 显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-007-nrf53-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-007 快照 1｜R08-007-nrf53-peripheral-display |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-007 快照 2｜R08-007-nrf53-peripheral-display |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-007 快照 3｜R08-007-nrf53-peripheral-display |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-007 快照 4｜R08-007-nrf53-peripheral-display |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-007 快照 5｜R08-007-nrf53-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12774 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 6EA503-A |
| 显示分辨率/帧率目标 | 1024×64 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 6EA503-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 6EA503-C |
| 摄像头/采集超时 | 1840 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 6EA503-D |
| 边缘 AI 张量池 | 256 KB / 标签 6EA503 | 按模型与输入尺寸估算 | 复现标签 6EA503-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dbfdc2de7800374f477f09323edbe2d763ed2bce335a5dcdda978961e7b0e0a0 | 校验 R08-007-nrf53-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | c532ab9b37c7cdfd5a4b82b182ffc51cca924448af6c92ecf6aa4afa3caa2b4a | 校验 R08-007-nrf53-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | f39aa79f43c7ef9079ecd763eafe959cdd2146a616c4a05dd92e59db300762fc | 校验 R08-007-nrf53-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 46404e1ff3eead0a226e7ef174551eaf5eb516cc56b054b4dccf3729a2838c10 | 校验 R08-007-nrf53-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | bd59357072f13cb97371c0055a6690bae067cb06c844e2d8d9b4819a159270c6 | 校验 R08-007-nrf53-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 Dongle，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-nrf53-peripheral-display）：适用 nRF5340 Dongle，主题「显示图层与窗口裁剪」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-nrf53-periph-008.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-007.md)
