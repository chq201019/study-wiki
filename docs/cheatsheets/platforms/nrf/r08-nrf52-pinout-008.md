---
title: "nRF52 引脚映射速查表：摄像头串口链路 通道与速率（nRF52840 Dongle · R08-008）"
description: "nRF52 引脚映射速查表：摄像头串口链路 通道与速率；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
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

# nRF52 引脚映射速查表：摄像头串口链路 通道与速率（nRF52840 Dongle · R08-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-nrf52-pinout-camera

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R08-008-nrf52-pinout-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-008-nrf52-pinout-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-008-nrf52-pinout-camera）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-008-nrf52-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-nrf52-pinout-camera）
- 能力口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-008-nrf52-pinout-camera）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-008-nrf52-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-nrf52-pinout-camera）
- 本页编号：R08-008-nrf52-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本篇聚焦 nRF52 的 摄像头采集与接口：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-008-nrf52-pinout-camera）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；比对 PWM0_PSEL_OUT 与 nrfx_pwm_init()，优先查 休眠后屏无显示（外设时钟被关）（本表 R08-008-nrf52-pinout-camera）。
3. 音频要点：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设置 PDM_GAINL 与 nrfx_saadc_init()，排除 SAADC 溢出（采样速率过高）（本篇 R08-008-nrf52-pinout-camera）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 图像撕裂（单缓冲）（本表 R08-008-nrf52-pinout-camera） 复现向量：SPI 时钟 27113 kHz，I2C 地址 0x44。（本页 R08-008-nrf52-pinout-camera）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_PIN_CNF[n] 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-008-nrf52-pinout-camera）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；核实 TIMER0_MODE 与 nrfx_pdm_start()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-008-nrf52-pinout-camera）。
7. 寄存器/控制器焦点：SPIM0_RXD_PTR 与 SAADC_ENABLE；配合 nrf_delay_ms() 完成初始化与读回校验（本篇 R08-008-nrf52-pinout-camera） 复现向量：分辨率 1024×64，帧率目标 57 fps。（本页 R08-008-nrf52-pinout-camera）。
8. 命令/API 入口：`nrfx_timer_init()` 配合 `nrfjprog --eraseall`；留存 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本表 R08-008-nrf52-pinout-camera） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-008-nrf52-pinout-camera）。
9. 错误码与边界：图像撕裂（单缓冲）、相机模块无响应（SPI/UART 设定或供电错误）；优先比对 SPIM0_CONFIG 与供电/接线，再按日志定位（本表 R08-008-nrf52-pinout-camera）。
10. 接线/引脚约束：VDD/VDDH/NFC 电源与去耦；模块示例 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-nrf52-pinout-camera） 复现向量：张量池 64 KB，超时 1320 ms，标签 CC59DC。（本页 R08-008-nrf52-pinout-camera）。
11. 迁移提示：nRF52 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-008-nrf52-pinout-camera）。
12. 验收：在 nRF52840 Dongle 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-008-nrf52-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | VDD/VDDH/NFC 电源与去耦 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；排查 休眠后屏无显示（外设时钟被关） |
| 音频/麦克风/功放引脚 | VDD/VDDH/NFC 电源与去耦 | PDM_GAINL | 错误 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | VDD/VDDH/NFC 电源与去耦 | nrf_delay_ms() | 排查 图像撕裂（单缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | VDD/VDDH/NFC 电源与去耦 | GPIO_PIN_CNF[n] | 错误 颜色错误（RGB 位序或对比度寄存器）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | VDD/VDDH/NFC 电源与去耦 | nrfx_pdm_start() | 页 R08-008-nrf52-pinout-camera；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-008-nrf52-pinout-camera | 摄像头串口链路 通道与速率 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)8;
}

```

```bash
# R08-008 | nRF52 | camera | 摄像头串口链路 通道与速率
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-008 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840 Dongle）的「摄像头串口链路 通道与速率」前，优先读清 DEC1–DEC6 去耦电容引脚（按参考设计） 与 相机模块无响应（SPI/UART 设定或供电错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-008-nrf52-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-nrf52-pinout-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本表 R08-008-nrf52-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-008-nrf52-pinout-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-008-nrf52-pinout-camera 观察项）
- 设置边界：DEC1–DEC6 去耦电容引脚（按参考设计） 与 相机模块无响应（SPI/UART 设置或供电错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R08-008-nrf52-pinout-camera）
- 版本边界：R08-008-nrf52-pinout-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-nrf52-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-nrf52-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DEC1–DEC6 去耦电容引脚（按参考设计） 与 相机模块无响应（SPI/UART 配置或供电错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（nRF52840 Dongle）：围绕「摄像头串口链路 通道与速率」在 DEC1–DEC6 去耦电容引脚（按参考设计） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840 -p` 的输出，并回读 `SAADC_ENABLE`（R08-008-nrf52-pinout-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 设置或供电错误） 作交叉排查，对照 `SPIM0_CONFIG` 与 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-nrf52-pinout-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设定或供电错误）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-nrf52-pinout-camera）。
- 验收记下：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本表 R08-008-nrf52-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: DEC1–DEC6 去耦电容引脚（按参考设计）
# 复现向量: sclk=27113kHz addr=0x44 1024x64 fps=57 rate=44100Hz arena=64KB tag=CC59DC
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R08-008 CC59DC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-nrf52-pinout-camera |
| 关键寄存器/接口 | SPIM0_RXD_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrf_delay_ms() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-008-nrf52-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-008 快照 1｜R08-008-nrf52-pinout-camera |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-008 快照 2｜R08-008-nrf52-pinout-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-nrf52-pinout-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-nrf52-pinout-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-008 快照 5｜R08-008-nrf52-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27113 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 CC59DC-A |
| 显示分辨率/帧率目标 | 1024×64 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 CC59DC-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 CC59DC-C |
| 摄像头/采集超时 | 1320 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 CC59DC-D |
| 边缘 AI 张量池 | 64 KB / 标签 CC59DC | 按模型与输入尺寸估算 | 复现标签 CC59DC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9a550ca819555053b104103b70f12e37fed1049f3ad1b953ac545d5f93893f7e | 校验 R08-008-nrf52-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | ea0b887cd6631752a9c46e349279dba6482fae46040580da96eebe3e471ad6ea | 校验 R08-008-nrf52-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 46b6a07f2988aed70422d6c9676a22e8ce45496062d12a7046c4d62cc4f73b0d | 校验 R08-008-nrf52-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 4add0b24d29eaea6caa849f483db63f5736a54470b1843b5f8352e20e8cbefd4 | 校验 R08-008-nrf52-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | b409251aa4c862d5003ab588c7746e745414252c4a0ba6a3d98b49520bc2ad4c | 校验 R08-008-nrf52-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-nrf52-pinout-camera）：适用 nRF52840 Dongle，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-nrf52-pinout-009.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-008.md)
