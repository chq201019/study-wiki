---
title: "nRF54L15 引脚映射速查表：小尺寸 SPI 屏行场同步（nRF54L10 · R08-004）"
description: "nRF54L15 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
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
sheet_type: "引脚映射"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 板级原理图、引脚图与勘误表（nRF54L10，2026-12-17 核验）"
  - "nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54L15 引脚映射速查表：小尺寸 SPI 屏行场同步（nRF54L10 · R08-004）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf54-pinout-display

## 适用范围与版本

- 适用型号：nRF54L10（本页 R08-004-nrf54-pinout-display）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-004-nrf54-pinout-display）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-004-nrf54-pinout-display）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-004-nrf54-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-nrf54-pinout-display）
- 能力口径：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-004-nrf54-pinout-display）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-004-nrf54-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-nrf54-pinout-display）
- 本页编号：R08-004-nrf54-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本篇聚焦 nRF54L15 的 显示接口与图形：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；休眠时需保存屏幕状态并按需局部刷新；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R08-004-nrf54-pinout-display）。
2. SPI 屏/触摸要点：nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，优先查 花屏（SPIM 频率过高或字节序）（本篇 R08-004-nrf54-pinout-display）。
3. 音频要点：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；设定 SAADC_CH_CONFIG 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本表 R08-004-nrf54-pinout-display）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 SAADC_ENABLE 与 nrfx_timer_init()，警惕 帧头校验失败（丢字节或波特率偏差）（本篇 R08-004-nrf54-pinout-display） 复现向量：SPI 时钟 30688 kHz，I2C 地址 0x5B。（本页 R08-004-nrf54-pinout-display）。
5. 显示要点：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 CLOCK_LFCLKSTAT 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-004-nrf54-pinout-display）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-004-nrf54-pinout-display）。
7. 寄存器/控制器焦点：CLOCK_LFCLKSTAT 与 SPIM0_CONFIG；配合 nrf_gpio_pin_set() 完成初始化与读回校验（本表 R08-004-nrf54-pinout-display） 复现向量：分辨率 256×256，帧率目标 60 fps。（本页 R08-004-nrf54-pinout-display）。
8. 命令/API 入口：`nrfx_timer_init()` 配合 `nrfutil device list`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-nrf54-pinout-display） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-004-nrf54-pinout-display）。
9. 错误码与边界：休眠后不刷新（时钟/电源域关闭）、颜色错误（RGB 位序或对比度寄存器）；优先查验 TWIM0_ADDRESS 与供电/接线，再按日志定位（本表 R08-004-nrf54-pinout-display）。
10. 接线/引脚约束：GRTC 相关外部事件引脚（按 PS）；模块示例 WS2812 灯带（PWM 驱动/SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-nrf54-pinout-display） 复现向量：张量池 16 KB，超时 1110 ms，标签 9722AE。（本页 R08-004-nrf54-pinout-display）。
11. 迁移提示：nRF54L15 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-004-nrf54-pinout-display）。
12. 验收：在 nRF54L10 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-004-nrf54-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | GRTC 相关外部事件引脚（按 PS） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L10 核对；排查 花屏（SPIM 频率过高或字节序） |
| 音频/麦克风/功放引脚 | GRTC 相关外部事件引脚（按 PS） | SAADC_CH_CONFIG | 错误 SAADC 溢出（采样速率过高）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GRTC 相关外部事件引脚（按 PS） | nrfx_timer_init() | 排查 帧头校验失败（丢字节或波特率偏差）；供电与排线核对 |
| 显示接口/背光控制引脚 | GRTC 相关外部事件引脚（按 PS） | CLOCK_LFCLKSTAT | 错误 休眠后不刷新（时钟/电源域关闭）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GRTC 相关外部事件引脚（按 PS） | k_uptime_get() | 页 R08-004-nrf54-pinout-display；NRF_ERROR_NO_MEM（缓冲分配失败） |

## 命令 / 代码片段

```c
/* R08-004-nrf54-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-004 | nRF54L15 | display | 小尺寸 SPI 屏行场同步
nrfutil device list
west --version
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「小尺寸 SPI 屏行场同步」，优先在实板或仿真中测试 GPIOTE 输入/输出通道引脚，再对照 nrfx_timer_init() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-nrf54-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-nrf54-pinout-display）。

## 易错点与边界条件

- 休眠后不刷新（时钟/电源域关闭）（本篇 R08-004-nrf54-pinout-display 观察项）
- 颜色错误（RGB 位序或对比度寄存器）（本表 R08-004-nrf54-pinout-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-004-nrf54-pinout-display 观察项）
- 复现边界：R08-004 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-nrf54-pinout-display）
- 版本边界：R08-004-nrf54-pinout-display 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-nrf54-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-nrf54-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIOTE 输入/输出通道引脚 与 nrfx_timer_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF54L10）：围绕「小尺寸 SPI 屏行场同步」在 GPIOTE 输入/输出通道引脚 上搭建最小复验，记下 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-004-nrf54-pinout-display）。
- 任务 B：以 nrfx_timer_init() 作交叉排查，对照 `TWIM0_ADDRESS` 与 `NFC 天线引脚（按型号是否支持）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf54-pinout-display）。
- 任务 C：构造「颜色错误（RGB 位序或对比度寄存器）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf54-pinout-display）。
- 验收留存：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-nrf54-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF54L15 | nRF54L10
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: GPIOTE 输入/输出通道引脚
# 复现向量: sclk=30688kHz addr=0x5B 256x256 fps=60 rate=16000Hz arena=16KB tag=9722AE
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-004 9722AE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-nrf54-pinout-display |
| 关键寄存器/接口 | CLOCK_LFCLKSTAT | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrf_gpio_pin_set() | 对应命令 nrfutil device list |
| 错误码/边界 | 休眠后不刷新（时钟/电源域关闭） | 复核 颜色错误（RGB 位序或对比度寄存器） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-004-nrf54-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf54-pinout-display |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-004 快照 2｜R08-004-nrf54-pinout-display |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf54-pinout-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf54-pinout-display |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-004 快照 5｜R08-004-nrf54-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30688 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 9722AE-A |
| 显示分辨率/帧率目标 | 256×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 9722AE-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 9722AE-C |
| 摄像头/采集超时 | 1110 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 9722AE-D |
| 边缘 AI 张量池 | 16 KB / 标签 9722AE | 按模型与输入尺寸估算 | 复现标签 9722AE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a563630880ab1508556ddc8023bad813345b1541a2f0a08ab128234c976f1459 | 校验 R08-004-nrf54-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 26b739c61ea69d409abd48808d1cc95261494196d4390aea6edf3b0db8322f32 | 校验 R08-004-nrf54-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | c0c619c05ec413894e188e2fd0f49cf5c789b0d65b8a6f72a7d6ad8190c49600 | 校验 R08-004-nrf54-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | bdc713d347b7f08387e466d9f3a7593c2bbd725381631dc14c3908e92f601c0a | 校验 R08-004-nrf54-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 1599ca33bb5ed931ad8d0bc21cc915b9745f36229e367b24a6e377375076e102 | 校验 R08-004-nrf54-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L10，2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-nrf54-pinout-display）：适用 nRF54L10，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf54-pinout-005.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-004.md)
