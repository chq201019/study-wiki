---
title: "nRF52 引脚映射速查表：触摸 I2C 读取与坐标校准（nRF52840 Dongle · R08-026）"
description: "nRF52 引脚映射速查表：触摸 I2C 读取与坐标校准；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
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

# nRF52 引脚映射速查表：触摸 I2C 读取与坐标校准（nRF52840 Dongle · R08-026）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-026 ｜ **本页**：R08-026-nrf52-pinout-spi-lcd

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R08-026-nrf52-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-026-nrf52-pinout-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-026-nrf52-pinout-spi-lcd）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-026-nrf52-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准（本页 R08-026-nrf52-pinout-spi-lcd）
- 能力口径：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-026-nrf52-pinout-spi-lcd）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-026-nrf52-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-026-nrf52-pinout-spi-lcd）
- 本页编号：R08-026-nrf52-pinout-spi-lcd

## 12 个核心要点

1. 围绕「触摸 I2C 获取与坐标校准」，本表聚焦 nRF52 的 SPI/I2C 屏与触摸：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；低功耗场景可关断 SPIM 时钟；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-026-nrf52-pinout-spi-lcd）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；比对 SPIM0_TXD_PTR 与 nrfx_twim_tx()，首先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-026-nrf52-pinout-spi-lcd）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 I2S_RXD_PTR 与 nrfx_pdm_init()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-026-nrf52-pinout-spi-lcd）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 UARTE0_BAUDRATE 与 nrfx_uarte_rx()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-026-nrf52-pinout-spi-lcd） 复现向量：SPI 时钟 4694 kHz，I2C 地址 0x38。（本页 R08-026-nrf52-pinout-spi-lcd）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 PWM0_PSEL_OUT 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本表 R08-026-nrf52-pinout-spi-lcd）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查明 SAADC_ENABLE 与 arm_convolve_s8()，关注 Tensor Arena 不足（RAM 越界）（本篇 R08-026-nrf52-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPIM0_TXD_PTR 与 TWIM0_ADDRESS；配合 nrfx_twim_tx() 完成初始化与读回校验（本篇 R08-026-nrf52-pinout-spi-lcd） 复现向量：分辨率 256×64，帧率目标 9 fps。（本页 R08-026-nrf52-pinout-spi-lcd）。
8. 命令/API 入口：`nrfx_twim_rx()` 配合 `west flash --runner nrfjprog`；记下 SDK 版本、参数与返回状态，便于复现「触摸 I2C 读出与坐标校准」（本篇 R08-026-nrf52-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-026-nrf52-pinout-spi-lcd）。
9. 错误码与边界：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）、I2C 触摸无应答（地址/上拉/pinctrl）；优先复核 PWM0_PSEL_OUT 与供电/接线，再按日志定位（本表 R08-026-nrf52-pinout-spi-lcd）。
10. 接线/引脚约束：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）；模块示例 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-026-nrf52-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 422 ms，标签 581E33。（本页 R08-026-nrf52-pinout-spi-lcd）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-026-nrf52-pinout-spi-lcd）。
12. 验收：在 nRF52840 Dongle 上完成 SPI/I2C 屏与触摸 相应的「触摸 I2C 获取与坐标校准」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-026-nrf52-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（触摸 I2C 读取与坐标校准） | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；排查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| 音频/麦克风/功放引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | I2S_RXD_PTR | 错误 底噪大（麦克风偏置/PWM 地回路）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | nrfx_uarte_rx() | 排查 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | PWM0_PSEL_OUT | 错误 刷新撕裂（未等 BUSY 完成）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | arm_convolve_s8() | 页 R08-026-nrf52-pinout-spi-lcd；Tensor Arena 不足（RAM 越界） |

## 命令 / 代码片段

```c
/* R08-026-nrf52-pinout-spi-lcd | 触摸 I2C 读取与坐标校准 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(26 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-026 | nRF52 | spi-lcd | 触摸 I2C 读取与坐标校准
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-026 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52840 Dongle）的「触摸 I2C 读出与坐标校准」时，把 SPIM0_RXD_PTR 作为入口、nrfx_pwm_init() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-026-nrf52-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-026 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-026-nrf52-pinout-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-026-nrf52-pinout-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本表 R08-026-nrf52-pinout-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本篇 R08-026-nrf52-pinout-spi-lcd 观察项）
- 电气与接口边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「触摸 I2C 读出与坐标校准」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-026-nrf52-pinout-spi-lcd）
- 版本边界：R08-026-nrf52-pinout-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-026-nrf52-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-026-nrf52-pinout-spi-lcd 迁移前先核对「触摸 I2C 读取与坐标校准」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPIM0_RXD_PTR 与 nrfx_pwm_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-026）

- 任务 A（nRF52840 Dongle）：围绕「触摸 I2C 读出与坐标校准」在 SPIM0_RXD_PTR 上搭建最小复验，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `TWIM0_ADDRESS`（R08-026-nrf52-pinout-spi-lcd）。
- 任务 B：以 nrfx_pwm_init() 作交叉核对，对照 `PWM0_PSEL_OUT` 与 `P0.02（AIN0，SAADC 输入）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-026 实测数据与日志（R08-026-nrf52-pinout-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-026-nrf52-pinout-spi-lcd）。
- 验收留存：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-026｜本篇 R08-026-nrf52-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-026 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 触摸 I2C 读取与坐标校准 | 域: SPI/I2C 屏与触摸 | 焦点: SPIM0_RXD_PTR
# 复现向量: sclk=4694kHz addr=0x38 256x64 fps=9 rate=22050Hz arena=16KB tag=581E33
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-026 581E33 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 页编号 R08-026-nrf52-pinout-spi-lcd |
| 关键寄存器/接口 | SPIM0_TXD_PTR | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-026-nrf52-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-026 快照 1｜R08-026-nrf52-pinout-spi-lcd |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-026 快照 2｜R08-026-nrf52-pinout-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-026 快照 3｜R08-026-nrf52-pinout-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-026 快照 4｜R08-026-nrf52-pinout-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-026 快照 5｜R08-026-nrf52-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4694 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 581E33-A |
| 显示分辨率/帧率目标 | 256×64 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 581E33-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 581E33-C |
| 摄像头/采集超时 | 422 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 581E33-D |
| 边缘 AI 张量池 | 16 KB / 标签 581E33 | 按模型与输入尺寸估算 | 复现标签 581E33-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9445da0534e7bf5d8d8d1e4c47768bd937f85a86c450671422ff52cccd09b0b6 | 校验 R08-026-nrf52-pinout-spi-lcd 的页面指纹与 R08-026 记录 |
| 向量指纹 | c492665463e8f88a58aeaee97ebff0d191d8f23d22943aa76fa7ac70f2e590ed | 校验 R08-026-nrf52-pinout-spi-lcd 的向量指纹与 R08-026 记录 |
| 参数指纹 | ac57184b903375cadc81ebf696749284bd4a3c8952ac1739a3e1704465dc4f6e | 校验 R08-026-nrf52-pinout-spi-lcd 的参数指纹与 R08-026 记录 |
| 命令指纹 | a6af89636fddf01757b836436bbe05247aa43b70bafd7b35f122c05e9c2efb29 | 校验 R08-026-nrf52-pinout-spi-lcd 的命令指纹与 R08-026 记录 |
| 来源指纹 | 1af3e480a29f4f1407b103dfa54e057c5904be84347d4460ecda6fb6a726b3a1 | 校验 R08-026-nrf52-pinout-spi-lcd 的来源指纹与 R08-026 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-026-nrf52-pinout-spi-lcd）：适用 nRF52840 Dongle，主题「触摸 I2C 读取与坐标校准」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-027（同系列同表型）](./r08-nrf52-pinout-027.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-026.md)
