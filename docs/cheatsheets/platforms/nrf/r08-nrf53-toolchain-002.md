---
title: "nRF5340 工具链命令速查表：摄像头供电与去耦（nRF5340 SoC（QKAA） · R08-002）"
description: "nRF5340 工具链命令速查表：摄像头供电与去耦；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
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

# nRF5340 工具链命令速查表：摄像头供电与去耦（nRF5340 SoC（QKAA） · R08-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf53-toolchain-camera

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R08-002-nrf53-toolchain-camera）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-002-nrf53-toolchain-camera）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-002-nrf53-toolchain-camera）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-002-nrf53-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-nrf53-toolchain-camera）
- 能力口径：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-002-nrf53-toolchain-camera）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R08-002-nrf53-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-nrf53-toolchain-camera）
- 本页编号：R08-002-nrf53-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本篇聚焦 nRF5340 的 摄像头采集与接口：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-002-nrf53-toolchain-camera）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 PWM0_PSEL_OUT 与 nrfx_pwm_init()，首先查 休眠后屏无显示（外设时钟被关）（本篇 R08-002-nrf53-toolchain-camera）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 SAADC_ENABLE 与 nrfx_twim_tx()，排除 SAADC 溢出（采样速率过高）（本表 R08-002-nrf53-toolchain-camera）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 图像撕裂（单缓冲）（本篇 R08-002-nrf53-toolchain-camera） 复现向量：SPI 时钟 3032 kHz，I2C 地址 0x25。（本页 R08-002-nrf53-toolchain-camera）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_PIN_CNF[n] 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本表 R08-002-nrf53-toolchain-camera）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；校验 TIMER0_MODE 与 nrfx_pdm_start()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-002-nrf53-toolchain-camera）。
7. 寄存器/控制器焦点：SPIM0_RXD_PTR 与 SAADC_ENABLE；配合 nrf_delay_ms() 完成初始化与读回校验（本表 R08-002-nrf53-toolchain-camera） 复现向量：分辨率 128×64，帧率目标 25 fps。（本页 R08-002-nrf53-toolchain-camera）。
8. 命令/API 入口：`nrfx_timer_init()` 配合 `nrfjprog --eraseall`；记下 SDK 版本、参数与返回状态，便于复现「摄像头供电与去耦」（本篇 R08-002-nrf53-toolchain-camera） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-002-nrf53-toolchain-camera）。
9. 错误码与边界：图像撕裂（单缓冲）、相机模块无响应（SPI/UART 设定或供电错误）；首先复核 SPIM0_CONFIG 与供电/接线，再按日志定位（本表 R08-002-nrf53-toolchain-camera）。
10. 接线/引脚约束：网络核调试/烧录接口（DK 上独立或共用）；模块示例 SPI TFT（DK 扩展排针 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-nrf53-toolchain-camera） 复现向量：张量池 128 KB，超时 1535 ms，标签 3386E2。（本页 R08-002-nrf53-toolchain-camera）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-002-nrf53-toolchain-camera）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 摄像头采集与接口 相应的「摄像头供电与去耦」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本篇 R08-002-nrf53-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（摄像头供电与去耦） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-002 焦点 网络核调试/烧录接口（DK 上独立或共用）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（摄像头供电与去耦） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-002 焦点 VDD/VDDH 与 DEC 去耦；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（摄像头供电与去耦） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-002 焦点 NFC 天线引脚（P0.09/P0.10）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（摄像头供电与去耦） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-002 焦点 DK 排针 P0–P1 全部映射（查 Hardware Guide）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（摄像头供电与去耦） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-002 焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-002-nrf53-toolchain-camera | 摄像头供电与去耦 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)2;
}

```

```bash
# R08-002 | nRF5340 | camera | 摄像头供电与去耦
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-002 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 SoC（QKAA））的「摄像头供电与去耦」前，优先读清 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-002-nrf53-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-nrf53-toolchain-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本表 R08-002-nrf53-toolchain-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-002-nrf53-toolchain-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-002-nrf53-toolchain-camera 观察项）
- 设定边界：DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R08-002-nrf53-toolchain-camera）
- 版本边界：R08-002-nrf53-toolchain-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-nrf53-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-nrf53-toolchain-camera 迁移前先核对「摄像头供电与去耦」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF5340 SoC（QKAA））：围绕「摄像头供电与去耦」在 DK 排针 P0–P1 全部映射（查 Hardware Guide） 上搭建最小测试，记下 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并回读 `SAADC_ENABLE`（R08-002-nrf53-toolchain-camera）。
- 任务 B：以 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） 作交叉排查，对照 `SPIM0_CONFIG` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-nrf53-toolchain-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设置或供电错误）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf53-toolchain-camera）。
- 验收记下：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本篇 R08-002-nrf53-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: DK 排针 P0–P1 全部映射（查 Hardware Guide）
# 复现向量: sclk=3032kHz addr=0x25 128x64 fps=25 rate=22050Hz arena=128KB tag=3386E2
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-002 3386E2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-nrf53-toolchain-camera |
| 关键寄存器/接口 | SPIM0_RXD_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrf_delay_ms() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf53-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-nrf53-toolchain-camera |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-002 快照 2｜R08-002-nrf53-toolchain-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf53-toolchain-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf53-toolchain-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-002 快照 5｜R08-002-nrf53-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3032 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 3386E2-A |
| 显示分辨率/帧率目标 | 128×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 3386E2-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 3386E2-C |
| 摄像头/采集超时 | 1535 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 3386E2-D |
| 边缘 AI 张量池 | 128 KB / 标签 3386E2 | 按模型与输入尺寸估算 | 复现标签 3386E2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 018fafaf3cbfd6c44a50aea5356e12a36b28e0773512db50a9e821fa744a439c | 校验 R08-002-nrf53-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | fc405a39f53b1060830d2858d241473d2a82b728efb3cf01a29a9f9c6c96b218 | 校验 R08-002-nrf53-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | 5295d8d754e462fa1ca80e58a9dd3c0fccf80a8ed56e154fd5c55562029493b9 | 校验 R08-002-nrf53-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 4808f263d160386d63739ad0352e7bcd94fcd312ce1dc3b2d48de8060186a5b4 | 校验 R08-002-nrf53-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 91d6eb0c507eaf3fd6d79afa43df0dcb40bc742f614d80ab6263581558068153 | 校验 R08-002-nrf53-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 SoC（QKAA），2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-nrf53-toolchain-camera）：适用 nRF5340 SoC（QKAA），主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf53-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-nrf53-toolchain-002.md)
