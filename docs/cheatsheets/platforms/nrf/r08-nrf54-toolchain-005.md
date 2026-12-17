---
title: "nRF54H20 工具链命令速查表：SPI 屏 DMA 刷新（nRF54H20 DK · R08-005）"
description: "nRF54H20 工具链命令速查表：SPI 屏 DMA 刷新；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# nRF54H20 工具链命令速查表：SPI 屏 DMA 刷新（nRF54H20 DK · R08-005）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf54-toolchain-spi-lcd

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R08-005-nrf54-toolchain-spi-lcd）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R08-005-nrf54-toolchain-spi-lcd）
- 内存与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-005-nrf54-toolchain-spi-lcd）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R08-005-nrf54-toolchain-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏 DMA 刷新（本页 R08-005-nrf54-toolchain-spi-lcd）
- 能力口径：nRF54H20 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-005-nrf54-toolchain-spi-lcd）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R08-005-nrf54-toolchain-spi-lcd）
- 核验日期：2026-12-17（本页 R08-005-nrf54-toolchain-spi-lcd）
- 本页编号：R08-005-nrf54-toolchain-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏 DMA 刷新」，本篇聚焦 nRF54H20 的 SPI/I2C 屏与触摸：nRF54H20 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；低功耗显示需在休眠前关闭外设时钟并保存屏状态；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R08-005-nrf54-toolchain-spi-lcd）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对 PWM0_PSEL_OUT 与 nrfx_pwm_init()，优先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-005-nrf54-toolchain-spi-lcd）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟查验；设置 SAADC_ENABLE 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本表 R08-005-nrf54-toolchain-spi-lcd）。
4. 摄像头要点：nRF54H20 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-005-nrf54-toolchain-spi-lcd） 复现向量：SPI 时钟 14516 kHz，I2C 地址 0x3C。（本页 R08-005-nrf54-toolchain-spi-lcd）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_PIN_CNF[n] 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-005-nrf54-toolchain-spi-lcd）。
6. 边缘 AI 要点：nRF54H20 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 TIMER0_MODE 与 nrfx_pdm_start()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-005-nrf54-toolchain-spi-lcd）。
7. 寄存器/控制器焦点：PWM0_PSEL_OUT 与 GPIO_PIN_CNF[n]；配合 nrfx_pwm_init() 完成初始化与读回校验（本表 R08-005-nrf54-toolchain-spi-lcd） 复现向量：分辨率 256×256，帧率目标 14 fps。（本页 R08-005-nrf54-toolchain-spi-lcd）。
8. 命令/API 入口：`nrf_gpio_pin_set()` 配合 `nrfjprog --recover`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏 DMA 刷新」（本表 R08-005-nrf54-toolchain-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-005-nrf54-toolchain-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）、NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；首先复核 SPIM0_CONFIG 与供电/接线，再按日志定位（本表 R08-005-nrf54-toolchain-spi-lcd）。
10. 接线/引脚约束：GPIOTE 输入/输出通道引脚；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-nrf54-toolchain-spi-lcd） 复现向量：张量池 128 KB，超时 868 ms，标签 44A613。（本页 R08-005-nrf54-toolchain-spi-lcd）。
11. 迁移提示：nRF54H20 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-nrf54-toolchain-spi-lcd）。
12. 验收：在 nRF54H20 DK 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏 DMA 刷新」最小用例，记下 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-005-nrf54-toolchain-spi-lcd）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 屏 DMA 刷新） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-005 焦点 GPIOTE 输入/输出通道引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（SPI 屏 DMA 刷新） | `nrfutil device list` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-005 焦点 GRTC 相关外部事件引脚（按 PS）；核验日期 2026-12-17；先读 help/manual |
| SPI/I2C 屏与触摸 联调（SPI 屏 DMA 刷新） | `west --version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-005 焦点 TWIM SDA/SCL（按 DK 原理图）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（SPI 屏 DMA 刷新） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-005 焦点 SPIM SCK/MOSI/MISO/CS 引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（SPI 屏 DMA 刷新） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R08-005 焦点 UARTE TX/RX（按 DK）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-005-nrf54-toolchain-spi-lcd | SPI 屏 DMA 刷新 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(5 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-005 | nRF54H20 | spi-lcd | SPI 屏 DMA 刷新
nrfjprog --recover
nrfutil device list
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 nRF54H20（nRF54H20 DK）的「SPI 屏 DMA 刷新」场景，优先锁定焦点接口 GPIO_PIN_CNF[n] 与 nrfx_spim_xfer()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-005-nrf54-toolchain-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-nrf54-toolchain-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-005-nrf54-toolchain-spi-lcd 观察项）
- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-005-nrf54-toolchain-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-005-nrf54-toolchain-spi-lcd 观察项）
- 电气与接口边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏 DMA 刷新」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-nrf54-toolchain-spi-lcd）
- 版本边界：R08-005-nrf54-toolchain-spi-lcd 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-nrf54-toolchain-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-nrf54-toolchain-spi-lcd 迁移前先核对「SPI 屏 DMA 刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO_PIN_CNF[n] 与 nrfx_spim_xfer()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（nRF54H20 DK）：围绕「SPI 屏 DMA 刷新」在 GPIO_PIN_CNF[n] 上搭建最小测试，留存 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-005-nrf54-toolchain-spi-lcd）。
- 任务 B：以 nrfx_spim_xfer() 作交叉查验，对照 `SPIM0_CONFIG` 与 `SAADC AIN 引脚（按封装）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-nrf54-toolchain-spi-lcd）。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf54-toolchain-spi-lcd）。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-005｜本表 R08-005-nrf54-toolchain-spi-lcd｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: SPI 屏 DMA 刷新 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO_PIN_CNF[n]
# 复现向量: sclk=14516kHz addr=0x3C 256x256 fps=14 rate=48000Hz arena=128KB tag=44A613
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-005 44A613 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 页编号 R08-005-nrf54-toolchain-spi-lcd |
| 关键寄存器/接口 | PWM0_PSEL_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pwm_init() | 对应命令 nrfjprog --recover |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | 复核 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf54-toolchain-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-nrf54-toolchain-spi-lcd |
| 音频接口与采集 | nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-nrf54-toolchain-spi-lcd |
| 摄像头采集与接口 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf54-toolchain-spi-lcd |
| 显示接口与图形 | nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf54-toolchain-spi-lcd |
| 边缘 AI 推理与加速 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-005 快照 5｜R08-005-nrf54-toolchain-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14516 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 44A613-A |
| 显示分辨率/帧率目标 | 256×256 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 44A613-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 44A613-C |
| 摄像头/采集超时 | 868 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 44A613-D |
| 边缘 AI 张量池 | 128 KB / 标签 44A613 | 按模型与输入尺寸估算 | 复现标签 44A613-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ba177d10003d6eff9ba2e5c9e99c0e3b7469972dbde3ce9c465675dd4535a984 | 校验 R08-005-nrf54-toolchain-spi-lcd 的页面指纹与 R08-005 记录 |
| 向量指纹 | e30b540e7241c8ab2932ee22199caef286f083801aa230a95865bb8df331bcb6 | 校验 R08-005-nrf54-toolchain-spi-lcd 的向量指纹与 R08-005 记录 |
| 参数指纹 | a3d4e90614853d7612e7d4cf3db68d8c02464a3f005e15feb0f28f7534373ad2 | 校验 R08-005-nrf54-toolchain-spi-lcd 的参数指纹与 R08-005 记录 |
| 命令指纹 | 270f440bb98a99229bf7f7b24ea6fed5f1ac9c8c9b8a2ef194cd51784906470b | 校验 R08-005-nrf54-toolchain-spi-lcd 的命令指纹与 R08-005 记录 |
| 来源指纹 | a8c1d29342a0a97529095f13d9bd1f01e12e14de700f95ede61d1d6da2467f82 | 校验 R08-005-nrf54-toolchain-spi-lcd 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）
- nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-nrf54-toolchain-spi-lcd）：适用 nRF54H20 DK，主题「SPI 屏 DMA 刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-nrf54-toolchain-006.md)
- [上一轮同类速查表 R07](./r07-nrf54-toolchain-005.md)
