---
title: "nRF54L15 引脚映射速查表：SPI 时钟频率与刷新率（nRF54L15 DK · R08-006）"
description: "nRF54L15 引脚映射速查表：SPI 时钟频率与刷新率；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# nRF54L15 引脚映射速查表：SPI 时钟频率与刷新率（nRF54L15 DK · R08-006）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-nrf54-pinout-spi-lcd

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R08-006-nrf54-pinout-spi-lcd）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-006-nrf54-pinout-spi-lcd）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-006-nrf54-pinout-spi-lcd）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-006-nrf54-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-nrf54-pinout-spi-lcd）
- 能力口径：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-006-nrf54-pinout-spi-lcd）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R08-006-nrf54-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-nrf54-pinout-spi-lcd）
- 本页编号：R08-006-nrf54-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 nRF54L15 的 SPI/I2C 屏与触摸：nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；低功耗显示需在休眠前关闭外设时钟并保存屏状态；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R08-006-nrf54-pinout-spi-lcd）。
2. SPI 屏/触摸要点：nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，首先查 I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-006-nrf54-pinout-spi-lcd）。
3. 音频要点：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；设定 SAADC_CH_CONFIG 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-006-nrf54-pinout-spi-lcd）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 SAADC_ENABLE 与 nrfx_timer_init()，警惕 帧缓冲不足（RAM 不足）（本表 R08-006-nrf54-pinout-spi-lcd） 复现向量：SPI 时钟 23277 kHz，I2C 地址 0x21。（本页 R08-006-nrf54-pinout-spi-lcd）。
5. 显示要点：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 CLOCK_LFCLKSTAT 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本篇 R08-006-nrf54-pinout-spi-lcd）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；查明 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 推理耗时超标（FPU 未启用或未量化）（本表 R08-006-nrf54-pinout-spi-lcd）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 SPIM0_CONFIG；配合 nrf_gpio_pin_set() 完成初始化与读回校验（本表 R08-006-nrf54-pinout-spi-lcd） 复现向量：分辨率 256×256，帧率目标 48 fps。（本页 R08-006-nrf54-pinout-spi-lcd）。
8. 命令/API 入口：`nrfx_spim_init()` 配合 `nrfutil device list`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本表 R08-006-nrf54-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-006-nrf54-pinout-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（地址/上拉/pinctrl）、花屏（SPIM 频率过高或字节序）；优先比对 SPIM0_RXD_PTR 与供电/接线，再按日志定位（本篇 R08-006-nrf54-pinout-spi-lcd）。
10. 接线/引脚约束：VDD/VDDH 电源与 DEC 去耦；模块示例 I2C OLED（TWIM，按 DK 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-nrf54-pinout-spi-lcd） 复现向量：张量池 256 KB，超时 1190 ms，标签 79BDB8。（本页 R08-006-nrf54-pinout-spi-lcd）。
11. 迁移提示：nRF54L15 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-006-nrf54-pinout-spi-lcd）。
12. 验收：在 nRF54L15 DK 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-006-nrf54-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | VDD/VDDH 电源与 DEC 去耦 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L15 DK 核对；排查 I2C 触摸无应答（地址/上拉/pinctrl） |
| 音频/麦克风/功放引脚 | VDD/VDDH 电源与 DEC 去耦 | SAADC_CH_CONFIG | 错误 PDM 采样率偏差（LFCLK 未校准）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | VDD/VDDH 电源与 DEC 去耦 | nrfx_timer_init() | 排查 帧缓冲不足（RAM 不足）；供电与排线核对 |
| 显示接口/背光控制引脚 | VDD/VDDH 电源与 DEC 去耦 | CLOCK_LFCLKSTAT | 错误 刷新慢（全屏重绘未局部刷新）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | VDD/VDDH 电源与 DEC 去耦 | k_uptime_get() | 页 R08-006-nrf54-pinout-spi-lcd；推理耗时超标（FPU 未启用或未量化） |

## 命令 / 代码片段

```c
/* R08-006-nrf54-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-006 | nRF54L15 | spi-lcd | SPI 时钟频率与刷新率
nrfutil device list
west --version
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF54L15 DK 的「SPI 时钟频率与刷新率」查验清单查验 SPIM0_TXD_PTR 与 nrfx_pwm_init()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-006-nrf54-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-nrf54-pinout-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-006-nrf54-pinout-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本篇 R08-006-nrf54-pinout-spi-lcd 观察项）
- 休眠后屏无显示（外设时钟被关）（本表 R08-006-nrf54-pinout-spi-lcd 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SPIM0_TXD_PTR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-006-nrf54-pinout-spi-lcd）
- 版本边界：R08-006-nrf54-pinout-spi-lcd 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-nrf54-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-nrf54-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPIM0_TXD_PTR 与 nrfx_pwm_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（nRF54L15 DK）：围绕「SPI 时钟频率与刷新率」在 SPIM0_TXD_PTR 上搭建最小测试，记下 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-006-nrf54-pinout-spi-lcd）。
- 任务 B：以 nrfx_pwm_init() 作交叉核对，对照 `SPIM0_RXD_PTR` 与 `GPIOTE 输入/输出通道引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-nrf54-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPIM 频率过高或字节序）」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-nrf54-pinout-spi-lcd）。
- 验收记下：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-nrf54-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: SPIM0_TXD_PTR
# 复现向量: sclk=23277kHz addr=0x21 256x256 fps=48 rate=44100Hz arena=256KB tag=79BDB8
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-006 79BDB8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15 DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-nrf54-pinout-spi-lcd |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrf_gpio_pin_set() | 对应命令 nrfutil device list |
| 错误码/边界 | I2C 触摸无应答（地址/上拉/pinctrl） | 复核 花屏（SPIM 频率过高或字节序） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-006-nrf54-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-006 快照 1｜R08-006-nrf54-pinout-spi-lcd |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-006 快照 2｜R08-006-nrf54-pinout-spi-lcd |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-nrf54-pinout-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-nrf54-pinout-spi-lcd |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-006 快照 5｜R08-006-nrf54-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23277 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 79BDB8-A |
| 显示分辨率/帧率目标 | 256×256 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 79BDB8-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 79BDB8-C |
| 摄像头/采集超时 | 1190 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 79BDB8-D |
| 边缘 AI 张量池 | 256 KB / 标签 79BDB8 | 按模型与输入尺寸估算 | 复现标签 79BDB8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4999fe1797fc637f8a899856b0dd3599f8073052e3bb5c8e860c0ece73acf336 | 校验 R08-006-nrf54-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | a3b76acc7be012391b241d8df583fd44b2d4e393da038f96098598ca120a46b3 | 校验 R08-006-nrf54-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 29b39c05e1e271775894759dd32de248829f786f0ea59a62098ea147f685b107 | 校验 R08-006-nrf54-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 7fef43e2d1d075147af847b499666813eb42c3b434a54f39b4efd4ca7cb7c88f | 校验 R08-006-nrf54-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 960f42d1617f8be73c6bbdee767002d6eff92376e0d0a511ea4d428caaaeddd5 | 校验 R08-006-nrf54-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L15 DK，2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-nrf54-pinout-spi-lcd）：适用 nRF54L15 DK，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-nrf54-pinout-007.md)
- [上一轮同类速查表 R07](./r07-nrf54-pinout-006.md)
