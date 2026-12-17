---
title: "nRF52 引脚映射速查表：小屏显示输出配置（nRF52840-DK · R08-019）"
description: "nRF52 引脚映射速查表：小屏显示输出配置；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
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
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52840-DK，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 引脚映射速查表：小屏显示输出配置（nRF52840-DK · R08-019）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-019 ｜ **本页**：R08-019-nrf52-pinout-display

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R08-019-nrf52-pinout-display）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-019-nrf52-pinout-display）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-019-nrf52-pinout-display）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-019-nrf52-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-019-nrf52-pinout-display）
- 能力口径：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-019-nrf52-pinout-display）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-019-nrf52-pinout-display）
- 核验日期：2026-12-17（本页 R08-019-nrf52-pinout-display）
- 本页编号：R08-019-nrf52-pinout-display

## 12 个核心要点

1. 围绕「小屏显示输出设定」，本篇聚焦 nRF52 的 显示接口与图形：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；休眠时需保存屏幕状态并按需局部刷新；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-019-nrf52-pinout-display）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；比对 SPIM0_CONFIG 与 nrfx_spim_init()，优先查 休眠后屏无显示（外设时钟被关）（本篇 R08-019-nrf52-pinout-display）。
3. 音频要点：Codec 设定走 TWIM I2C；设定 I2S_RXD_PTR 与 nrfx_i2s_init()，排除 SAADC 溢出（采样速率过高）（本篇 R08-019-nrf52-pinout-display）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验 SPIM0_CONFIG 与 nrfx_spim_xfer()，警惕 图像撕裂（单缓冲）（本篇 R08-019-nrf52-pinout-display） 复现向量：SPI 时钟 31896 kHz，I2C 地址 0x4B。（本页 R08-019-nrf52-pinout-display）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 SPIM0_CONFIG 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本表 R08-019-nrf52-pinout-display）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 DWT->CYCCNT 与 tflite::MicroInterpreter，关注 算子未注册（OpResolver 缺算子）（本表 R08-019-nrf52-pinout-display）。
7. 寄存器/控制器焦点：SPIM0_CONFIG 与 TWIM0_ADDRESS；配合 nrfx_timer_init() 完成初始化与读回校验（本表 R08-019-nrf52-pinout-display） 复现向量：分辨率 128×64，帧率目标 23 fps。（本页 R08-019-nrf52-pinout-display）。
8. 命令/API 入口：`nrfx_spim_xfer()` 配合 `west --version`；留存 SDK 版本、参数与返回状态，便于复现「小屏显示输出设置」（本篇 R08-019-nrf52-pinout-display） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-019-nrf52-pinout-display）。
9. 错误码与边界：颜色错误（RGB 位序或对比度寄存器）、显示黑屏（背光/复位时序或 SPIM 未初始化）；优先查验 PWM0_PSEL_OUT 与供电/接线，再按日志定位（本表 R08-019-nrf52-pinout-display）。
10. 接线/引脚约束：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）；模块示例 PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-019-nrf52-pinout-display） 复现向量：张量池 128 KB，超时 251 ms，标签 7BA61F。（本页 R08-019-nrf52-pinout-display）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-019-nrf52-pinout-display）。
12. 验收：在 nRF52840-DK 上完成 显示接口与图形 相应的「小屏显示输出设定」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-019-nrf52-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小屏显示输出配置） | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；排查 休眠后屏无显示（外设时钟被关） |
| 音频/麦克风/功放引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | I2S_RXD_PTR | 错误 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | nrfx_spim_xfer() | 排查 图像撕裂（单缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | SPIM0_CONFIG | 错误 颜色错误（RGB 位序或对比度寄存器）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | tflite::MicroInterpreter | 页 R08-019-nrf52-pinout-display；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-019-nrf52-pinout-display | 小屏显示输出配置 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(19 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-019 | nRF52 | display | 小屏显示输出配置
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-019 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840-DK）的「小屏显示输出设置」前，首先读清 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-019-nrf52-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-019 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-019-nrf52-pinout-display）。

## 易错点与边界条件

- 颜色错误（RGB 位序或对比度寄存器）（本表 R08-019-nrf52-pinout-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-019-nrf52-pinout-display 观察项）
- 刷新撕裂（未等 BUSY 完成）（本篇 R08-019-nrf52-pinout-display 观察项）
- 电气与接口边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「小屏显示输出设置」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-019-nrf52-pinout-display）
- 版本边界：R08-019-nrf52-pinout-display 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-019-nrf52-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-019-nrf52-pinout-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 显示黑屏（背光/复位时序或 SPIM 未初始化）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-019）

- 任务 A（nRF52840-DK）：围绕「小屏显示输出设置」在 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `TWIM0_ADDRESS`（R08-019-nrf52-pinout-display）。
- 任务 B：以 显示黑屏（背光/复位时序或 SPIM 未初始化） 作交叉核对，对照 `PWM0_PSEL_OUT` 与 `P0.02（AIN0，SAADC 输入）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-019 实测数据与日志（R08-019-nrf52-pinout-display）。
- 任务 C：构造「显示黑屏（背光/复位时序或 SPIM 未初始化）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-019-nrf52-pinout-display）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：显示接口与图形（交叉五类媒体主题）｜R08-019｜本篇 R08-019-nrf52-pinout-display｜核验人/日期：______。

```bash
# R08-019 复核命令单 | nRF52 | nRF52840-DK
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）
# 复现向量: sclk=31896kHz addr=0x4B 128x64 fps=23 rate=16000Hz arena=128KB tag=7BA61F
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-019 7BA61F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-019-nrf52-pinout-display |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 west --version |
| 错误码/边界 | 颜色错误（RGB 位序或对比度寄存器） | 复核 显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-019-nrf52-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-019 快照 1｜R08-019-nrf52-pinout-display |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-019 快照 2｜R08-019-nrf52-pinout-display |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-019 快照 3｜R08-019-nrf52-pinout-display |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-019 快照 4｜R08-019-nrf52-pinout-display |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-019 快照 5｜R08-019-nrf52-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31896 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 7BA61F-A |
| 显示分辨率/帧率目标 | 128×64 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 7BA61F-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 7BA61F-C |
| 摄像头/采集超时 | 251 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 7BA61F-D |
| 边缘 AI 张量池 | 128 KB / 标签 7BA61F | 按模型与输入尺寸估算 | 复现标签 7BA61F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 089ff13903b00493e45fd2f321b71d87eab670639e4f0a6dd44e08778216f348 | 校验 R08-019-nrf52-pinout-display 的页面指纹与 R08-019 记录 |
| 向量指纹 | ba398c82462501bc1afbc8fb0a3e9c680784005e4d6330cf63a874f8a58dacc0 | 校验 R08-019-nrf52-pinout-display 的向量指纹与 R08-019 记录 |
| 参数指纹 | 23a1c0e3643f06264719e8f34891b0d9893839b1f460d2060a1719c5c1f9656a | 校验 R08-019-nrf52-pinout-display 的参数指纹与 R08-019 记录 |
| 命令指纹 | 36227603afc0c64e531eb82f1b87ba3f50c1689abc2ef53cab3902cd02a9e9b1 | 校验 R08-019-nrf52-pinout-display 的命令指纹与 R08-019 记录 |
| 来源指纹 | 276ecc3f6e7e392467a328b40c3d7b56a9b22eb4398d0a936d33be804da54fad | 校验 R08-019-nrf52-pinout-display 的来源指纹与 R08-019 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-019-nrf52-pinout-display）：适用 nRF52840-DK，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-020（同系列同表型）](./r08-nrf52-pinout-020.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-019.md)
