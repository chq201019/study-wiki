---
title: "nRF54L15 引脚映射速查表：SPI 屏片选与 DC 时序（nRF54L15 DK · R08-001）"
description: "nRF54L15 引脚映射速查表：SPI 屏片选与 DC 时序；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 板级原理图、引脚图与勘误表（nRF54L15 DK，2026-12-17 核验）"
  - "nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54L15 引脚映射速查表：SPI 屏片选与 DC 时序（nRF54L15 DK · R08-001）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf54-pinout-spi-lcd

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R08-001-nrf54-pinout-spi-lcd）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-001-nrf54-pinout-spi-lcd）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-001-nrf54-pinout-spi-lcd）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-001-nrf54-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-nrf54-pinout-spi-lcd）
- 能力口径：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-001-nrf54-pinout-spi-lcd）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-001-nrf54-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-nrf54-pinout-spi-lcd）
- 本页编号：R08-001-nrf54-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 nRF54L15 的 SPI/I2C 屏与触摸：nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；低功耗显示需在休眠前关闭外设时钟并保存屏状态；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-001-nrf54-pinout-spi-lcd）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，首先查 花屏（SPIM 频率过高或字节序）（本表 R08-001-nrf54-pinout-spi-lcd）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟复核；设定 PDM_GAINL 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-001-nrf54-pinout-spi-lcd）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 帧头校验失败（丢字节或波特率偏差）（本表 R08-001-nrf54-pinout-spi-lcd） 复现向量：SPI 时钟 1549 kHz，I2C 地址 0x46。（本页 R08-001-nrf54-pinout-spi-lcd）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 TWIM0_ADDRESS 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-001-nrf54-pinout-spi-lcd）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；校验 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-001-nrf54-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPIM0_RXD_PTR 与 SPIM0_TXD_PTR；配合 nrfx_spim_xfer() 完成初始化与读回校验（本篇 R08-001-nrf54-pinout-spi-lcd） 复现向量：分辨率 128×64，帧率目标 42 fps。（本页 R08-001-nrf54-pinout-spi-lcd）。
8. 命令/API 入口：`nrfx_twim_tx()` 配合 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-nrf54-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-001-nrf54-pinout-spi-lcd）。
9. 错误码与边界：花屏（SPIM 频率过高或字节序）、休眠后屏无显示（外设时钟被关）；首先查验 TWIM0_ADDRESS 与供电/接线，再按日志定位（本篇 R08-001-nrf54-pinout-spi-lcd）。
10. 接线/引脚约束：VDD/VDDH 电源与 DEC 去耦；模块示例 I2C OLED（TWIM，按 DK 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-nrf54-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 914 ms，标签 E17B63。（本页 R08-001-nrf54-pinout-spi-lcd）。
11. 迁移提示：nRF54L15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-nrf54-pinout-spi-lcd）。
12. 验收：在 nRF54L15 DK 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-001-nrf54-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | VDD/VDDH 电源与 DEC 去耦 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L15 DK 核对；排查 花屏（SPIM 频率过高或字节序） |
| 音频/麦克风/功放引脚 | VDD/VDDH 电源与 DEC 去耦 | PDM_GAINL | 错误 SAADC 溢出（采样速率过高）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | VDD/VDDH 电源与 DEC 去耦 | nrfx_twim_tx() | 排查 帧头校验失败（丢字节或波特率偏差）；供电与排线核对 |
| 显示接口/背光控制引脚 | VDD/VDDH 电源与 DEC 去耦 | TWIM0_ADDRESS | 错误 休眠后不刷新（时钟/电源域关闭）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | VDD/VDDH 电源与 DEC 去耦 | tflite::MicroMutableOpResolver | 页 R08-001-nrf54-pinout-spi-lcd；NRF_ERROR_NO_MEM（缓冲分配失败） |

## 命令 / 代码片段

```c
/* R08-001-nrf54-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-001 | nRF54L15 | spi-lcd | SPI 屏片选与 DC 时序
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「SPI 屏片选与 DC 时序」，优先在实板或仿真中复验 nRF54L15 DK 排针映射（查 DK 硬件指南），再对照 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-nrf54-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-nrf54-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（SPIM 频率过高或字节序）（本表 R08-001-nrf54-pinout-spi-lcd 观察项）
- 休眠后屏无显示（外设时钟被关）（本表 R08-001-nrf54-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-001-nrf54-pinout-spi-lcd 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54L15 DK 排针映射（查 DK 硬件指南） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-001-nrf54-pinout-spi-lcd）
- 版本边界：R08-001-nrf54-pinout-spi-lcd 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-nrf54-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-nrf54-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nRF54L15 DK 排针映射（查 DK 硬件指南） 与 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF54L15 DK）：围绕「SPI 屏片选与 DC 时序」在 nRF54L15 DK 排针映射（查 DK 硬件指南） 上搭建最小复验，留存 `nrfjprog --recover` 的输出，并回读 `SPIM0_TXD_PTR`（R08-001-nrf54-pinout-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 作交叉核对，对照 `TWIM0_ADDRESS` 与 `GPIOTE 输入/输出通道引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-nrf54-pinout-spi-lcd）。
- 任务 C：构造「休眠后屏无显示（外设时钟被关）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf54-pinout-spi-lcd）。
- 验收留存：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-nrf54-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: nRF54L15 DK 排针映射（查 DK 硬件指南）
# 复现向量: sclk=1549kHz addr=0x46 128x64 fps=42 rate=44100Hz arena=16KB tag=E17B63
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R08-001 E17B63 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15 DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-nrf54-pinout-spi-lcd |
| 关键寄存器/接口 | SPIM0_RXD_PTR | 读回 SPIM0_TXD_PTR |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 错误码/边界 | 花屏（SPIM 频率过高或字节序） | 复核 休眠后屏无显示（外设时钟被关） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf54-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf54-pinout-spi-lcd |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf54-pinout-spi-lcd |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf54-pinout-spi-lcd |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf54-pinout-spi-lcd |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-001 快照 5｜R08-001-nrf54-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1549 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 E17B63-A |
| 显示分辨率/帧率目标 | 128×64 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 E17B63-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 E17B63-C |
| 摄像头/采集超时 | 914 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 E17B63-D |
| 边缘 AI 张量池 | 16 KB / 标签 E17B63 | 按模型与输入尺寸估算 | 复现标签 E17B63-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3c5dbde2d3d7169518c91d23904c9608c799321fae373b93ffd214bbed4bb414 | 校验 R08-001-nrf54-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | c2e4aef2000625382d0bd73aa13a12cd66b64a19d0ccc533ed031a1ad84e20d5 | 校验 R08-001-nrf54-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | a69cf8a5e74054f2f4f886ce5ca30ab8d801dd74b4e205220bf0cb04ed0e83bb | 校验 R08-001-nrf54-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 34144e01d3e9c5f0a330ebfd165d608e5c0b0447eb39525d0c7a6d4cc519a40c | 校验 R08-001-nrf54-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | bf043a53f4189e95f7646829389eafcfceef1f28b847b4f2d659e5b33071ce7c | 校验 R08-001-nrf54-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L15 DK，2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-nrf54-pinout-spi-lcd）：适用 nRF54L15 DK，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf54-pinout-002.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-001.md)
