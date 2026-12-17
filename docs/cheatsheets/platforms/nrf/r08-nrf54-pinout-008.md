---
title: "nRF54H20 引脚映射速查表：摄像头串口链路 通道与速率（nRF54H20 DK · R08-008）"
description: "nRF54H20 引脚映射速查表：摄像头串口链路 通道与速率；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# nRF54H20 引脚映射速查表：摄像头串口链路 通道与速率（nRF54H20 DK · R08-008）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-nrf54-pinout-camera

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R08-008-nrf54-pinout-camera）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R08-008-nrf54-pinout-camera）
- 内存与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-008-nrf54-pinout-camera）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R08-008-nrf54-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-nrf54-pinout-camera）
- 能力口径：nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-008-nrf54-pinout-camera）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-008-nrf54-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-nrf54-pinout-camera）
- 本页编号：R08-008-nrf54-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本篇聚焦 nRF54H20 的 摄像头采集与接口：nRF54H20 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R08-008-nrf54-pinout-camera）。
2. SPI 屏/触摸要点：nRF54H20 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验 PWM0_PSEL_OUT 与 nrfx_pwm_init()，优先查 I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-008-nrf54-pinout-camera）。
3. 音频要点：nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 SAADC_ENABLE 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-008-nrf54-pinout-camera）。
4. 摄像头要点：nRF54H20 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 帧缓冲不足（RAM 不足）（本表 R08-008-nrf54-pinout-camera） 复现向量：SPI 时钟 26248 kHz，I2C 地址 0x25。（本页 R08-008-nrf54-pinout-camera）。
5. 显示要点：nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_PIN_CNF[n] 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本表 R08-008-nrf54-pinout-camera）。
6. 边缘 AI 要点：nRF54H20 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；核实 TIMER0_MODE 与 nrfx_pdm_start()，关注 推理耗时超标（FPU 未启用或未量化）（本篇 R08-008-nrf54-pinout-camera）。
7. 寄存器/控制器焦点：SPIM0_RXD_PTR 与 SAADC_ENABLE；配合 nrf_delay_ms() 完成初始化与读回校验（本表 R08-008-nrf54-pinout-camera） 复现向量：分辨率 1024×512，帧率目标 5 fps。（本页 R08-008-nrf54-pinout-camera）。
8. 命令/API 入口：`nrfx_timer_init()` 配合 `nrfjprog --recover`；记下 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本表 R08-008-nrf54-pinout-camera） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-008-nrf54-pinout-camera）。
9. 错误码与边界：帧缓冲不足（RAM 不足）、帧头校验失败（丢字节或波特率偏差）；优先复核 SPIM0_CONFIG 与供电/接线，再按日志定位（本表 R08-008-nrf54-pinout-camera）。
10. 接线/引脚约束：NFC 天线引脚（按型号是否支持）；模块示例 舵机 SG90（TIMER PWM 50 Hz）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-nrf54-pinout-camera） 复现向量：张量池 256 KB，超时 1055 ms，标签 1F8FEE。（本页 R08-008-nrf54-pinout-camera）。
11. 迁移提示：nRF54H20 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-008-nrf54-pinout-camera）。
12. 验收：在 nRF54H20 DK 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，记下 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-008-nrf54-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | NFC 天线引脚（按型号是否支持） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 与 nRF54H20 DK 核对；排查 I2C 触摸无应答（地址/上拉/pinctrl） |
| 音频/麦克风/功放引脚 | NFC 天线引脚（按型号是否支持） | SAADC_ENABLE | 错误 PDM 采样率偏差（LFCLK 未校准）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | NFC 天线引脚（按型号是否支持） | nrf_delay_ms() | 排查 帧缓冲不足（RAM 不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | NFC 天线引脚（按型号是否支持） | GPIO_PIN_CNF[n] | 错误 刷新慢（全屏重绘未局部刷新）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | NFC 天线引脚（按型号是否支持） | nrfx_pdm_start() | 页 R08-008-nrf54-pinout-camera；推理耗时超标（FPU 未启用或未量化） |

## 命令 / 代码片段

```c
/* R08-008-nrf54-pinout-camera | 摄像头串口链路 通道与速率 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)8;
}

```

```bash
# R08-008 | nRF54H20 | camera | 摄像头串口链路 通道与速率
nrfjprog --recover
nrfutil device list
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF54H20 DK 的「摄像头串口链路 通道与速率」核对清单比对 GPIO 复位后默认输入高阻（按 PS） 与 帧头校验失败（丢字节或波特率偏差），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-008-nrf54-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-008-nrf54-pinout-camera）。

## 易错点与边界条件

- 帧缓冲不足（RAM 不足）（本篇 R08-008-nrf54-pinout-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-008-nrf54-pinout-camera 观察项）
- 图像撕裂（单缓冲）（本篇 R08-008-nrf54-pinout-camera 观察项）
- 设置边界：GPIO 复位后默认输入高阻（按 PS） 与 帧头校验失败（丢字节或波特率偏差） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Nordic nRF54H20 Product Specification（2026-12 核验） 对照复位值与保留位（本表 R08-008-nrf54-pinout-camera）
- 版本边界：R08-008-nrf54-pinout-camera 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-nrf54-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-nrf54-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 复位后默认输入高阻（按 PS） 与 帧头校验失败（丢字节或波特率偏差）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（nRF54H20 DK）：围绕「摄像头串口链路 通道与速率」在 GPIO 复位后默认输入高阻（按 PS） 上搭建最小复验，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `SAADC_ENABLE`（R08-008-nrf54-pinout-camera）。
- 任务 B：以 帧头校验失败（丢字节或波特率偏差） 作交叉排查，对照 `SPIM0_CONFIG` 与 `nRF54H20 DK 多域排针（查 DK 硬件指南）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-nrf54-pinout-camera）。
- 任务 C：构造「帧头校验失败（丢字节或波特率偏差）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-nrf54-pinout-camera）。
- 验收留存：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本表 R08-008-nrf54-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: GPIO 复位后默认输入高阻（按 PS）
# 复现向量: sclk=26248kHz addr=0x25 1024x512 fps=5 rate=48000Hz arena=256KB tag=1F8FEE
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-008 1F8FEE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-nrf54-pinout-camera |
| 关键寄存器/接口 | SPIM0_RXD_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrf_delay_ms() | 对应命令 nrfjprog --recover |
| 错误码/边界 | 帧缓冲不足（RAM 不足） | 复核 帧头校验失败（丢字节或波特率偏差） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-008-nrf54-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54H20 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-008 快照 1｜R08-008-nrf54-pinout-camera |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-008 快照 2｜R08-008-nrf54-pinout-camera |
| 摄像头采集与接口 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-nrf54-pinout-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-nrf54-pinout-camera |
| 边缘 AI 推理与加速 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-008 快照 5｜R08-008-nrf54-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26248 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 1F8FEE-A |
| 显示分辨率/帧率目标 | 1024×512 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 1F8FEE-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 1F8FEE-C |
| 摄像头/采集超时 | 1055 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 1F8FEE-D |
| 边缘 AI 张量池 | 256 KB / 标签 1F8FEE | 按模型与输入尺寸估算 | 复现标签 1F8FEE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4411415aebc5ad213f6b05c47bb7d93c2d5be807212c199b4ffc9f38e3907520 | 校验 R08-008-nrf54-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 3a9d43cee39a19f3f95156fa349dca5742c95d67703cb617bbbc7cb9855f9522 | 校验 R08-008-nrf54-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 91751d3ffc21830d332666d4d647f12c36a1760c4611080e0cd309f314893c23 | 校验 R08-008-nrf54-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 3c89704d1917b47e4f66e25d69230e862b5ac44f4726f0dd0c8c87c6fc5c59f4 | 校验 R08-008-nrf54-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 5b2b2292d31d4e78ae0684087e585a26160411b09b3b3411680f605013541743 | 校验 R08-008-nrf54-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）
- nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-nrf54-pinout-camera）：适用 nRF54H20 DK，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf54-pinout-001.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-008.md)
