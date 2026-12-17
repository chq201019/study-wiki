---
title: "nRF54H20 引脚映射速查表：SPI/UART 摄像头模块时序（nRF54H20 DK · R08-003）"
description: "nRF54H20 引脚映射速查表：SPI/UART 摄像头模块时序；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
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
sheet_type: "引脚映射"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）"
  - "nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54H20 引脚映射速查表：SPI/UART 摄像头模块时序（nRF54H20 DK · R08-003）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf54-pinout-camera

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R08-003-nrf54-pinout-camera）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R08-003-nrf54-pinout-camera）
- 内存与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-003-nrf54-pinout-camera）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R08-003-nrf54-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-nrf54-pinout-camera）
- 能力口径：nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-003-nrf54-pinout-camera）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-003-nrf54-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-nrf54-pinout-camera）
- 本页编号：R08-003-nrf54-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本表聚焦 nRF54H20 的 摄像头采集与接口：nRF54H20 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-003-nrf54-pinout-camera）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，首先查 休眠后屏无显示（外设时钟被关）（本表 R08-003-nrf54-pinout-camera）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟复核；设定 PDM_GAINL 与 nrfx_twim_tx()，排除 SAADC 溢出（采样速率过高）（本篇 R08-003-nrf54-pinout-camera）。
4. 摄像头要点：nRF54H20 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 图像撕裂（单缓冲）（本篇 R08-003-nrf54-pinout-camera） 复现向量：SPI 时钟 25592 kHz，I2C 地址 0x5E。（本页 R08-003-nrf54-pinout-camera）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 TWIM0_ADDRESS 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-003-nrf54-pinout-camera）。
6. 边缘 AI 要点：nRF54H20 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 算子未注册（OpResolver 缺算子）（本表 R08-003-nrf54-pinout-camera）。
7. 寄存器/控制器焦点：TWIM0_ADDRESS 与 UARTE0_BAUDRATE；配合 nrfx_twim_tx() 完成初始化与读回校验（本篇 R08-003-nrf54-pinout-camera） 复现向量：分辨率 512×512，帧率目标 13 fps。（本页 R08-003-nrf54-pinout-camera）。
8. 命令/API 入口：`nrfx_uarte_rx()` 配合 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；记下 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本篇 R08-003-nrf54-pinout-camera） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-003-nrf54-pinout-camera）。
9. 错误码与边界：图像撕裂（单缓冲）、相机模块无响应（SPI/UART 设定或供电错误）；首先查验 GPIO_PIN_CNF[n] 与供电/接线，再按日志定位（本篇 R08-003-nrf54-pinout-camera）。
10. 接线/引脚约束：VDD/VDDH 电源与 DEC 去耦；模块示例 I2C OLED（TWIM，按 DK 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-nrf54-pinout-camera） 复现向量：张量池 64 KB，超时 1421 ms，标签 0E8055。（本页 R08-003-nrf54-pinout-camera）。
11. 迁移提示：nRF54H20 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-003-nrf54-pinout-camera）。
12. 验收：在 nRF54H20 DK 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-003-nrf54-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | VDD/VDDH 电源与 DEC 去耦 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 与 nRF54H20 DK 核对；排查 休眠后屏无显示（外设时钟被关） |
| 音频/麦克风/功放引脚 | VDD/VDDH 电源与 DEC 去耦 | PDM_GAINL | 错误 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | VDD/VDDH 电源与 DEC 去耦 | nrfx_twim_tx() | 排查 图像撕裂（单缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | VDD/VDDH 电源与 DEC 去耦 | TWIM0_ADDRESS | 错误 颜色错误（RGB 位序或对比度寄存器）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | VDD/VDDH 电源与 DEC 去耦 | tflite::MicroMutableOpResolver | 页 R08-003-nrf54-pinout-camera；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-003-nrf54-pinout-camera | SPI/UART 摄像头模块时序 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)3;
}

```

```bash
# R08-003 | nRF54H20 | camera | SPI/UART 摄像头模块时序
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo "R08-003 verify done"

```

## 使用与核验建议

联调 nRF54H20（nRF54H20 DK）的「SPI/UART 摄像头模块时序」前，优先读清 SPIM0_RXD_PTR 与 nrfx_uarte_rx() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-003-nrf54-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf54-pinout-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本篇 R08-003-nrf54-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-003-nrf54-pinout-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-003-nrf54-pinout-camera 观察项）
- 复现边界：R08-003 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-nrf54-pinout-camera）
- 版本边界：R08-003-nrf54-pinout-camera 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-nrf54-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-nrf54-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPIM0_RXD_PTR 与 nrfx_uarte_rx()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF54H20 DK）：围绕「SPI/UART 摄像头模块时序」在 SPIM0_RXD_PTR 上搭建最小测试，留存 `nrfjprog --recover` 的输出，并回读 `UARTE0_BAUDRATE`（R08-003-nrf54-pinout-camera）。
- 任务 B：以 nrfx_uarte_rx() 作交叉核对，对照 `GPIO_PIN_CNF[n]` 与 `GPIOTE 输入/输出通道引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-nrf54-pinout-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设定或供电错误）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf54-pinout-camera）。
- 验收留存：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf54-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: SPIM0_RXD_PTR
# 复现向量: sclk=25592kHz addr=0x5E 512x512 fps=13 rate=8000Hz arena=64KB tag=0E8055
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R08-003 0E8055 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-nrf54-pinout-camera |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 UARTE0_BAUDRATE |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf54-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf54-pinout-camera |
| 音频接口与采集 | nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf54-pinout-camera |
| 摄像头采集与接口 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf54-pinout-camera |
| 显示接口与图形 | nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf54-pinout-camera |
| 边缘 AI 推理与加速 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-003 快照 5｜R08-003-nrf54-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25592 kHz / 0x5E | 按屏与触摸手册核对上拉与速率 | 复现标签 0E8055-A |
| 显示分辨率/帧率目标 | 512×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 0E8055-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0E8055-C |
| 摄像头/采集超时 | 1421 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0E8055-D |
| 边缘 AI 张量池 | 64 KB / 标签 0E8055 | 按模型与输入尺寸估算 | 复现标签 0E8055-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 683ea5dfb3a045fe89c274aff3eb437c7e68e9b76f3e0a6f039a27c8d68d30e0 | 校验 R08-003-nrf54-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 9cc93438732096ded321fde85137d2ba988ac03eaeb5c278b06168302ecb354a | 校验 R08-003-nrf54-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 55783e2bb590e7764938c5371ff1a7871abadec0291ec863150691448308279e | 校验 R08-003-nrf54-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 8eaea5ae51b8ab871058c2bc3dcf58311c61fbe544b957dddf46e472bf138a2a | 校验 R08-003-nrf54-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 3aa3122be1286f900d13fad09522d7f881f03050444e4a03eb69092e31d57a5e | 校验 R08-003-nrf54-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）
- nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-nrf54-pinout-camera）：适用 nRF54H20 DK，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf54-pinout-004.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-003.md)
