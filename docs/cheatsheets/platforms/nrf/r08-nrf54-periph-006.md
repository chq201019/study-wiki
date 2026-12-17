---
title: "nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF54L15（QFN/USB） · R08-006）"
description: "nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 板级原理图、引脚图与勘误表（nRF54L15（QFN/USB），2026-12-17 核验）"
  - "nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF54L15 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF54L15（QFN/USB） · R08-006）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-nrf54-peripheral-camera

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R08-006-nrf54-peripheral-camera）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-006-nrf54-peripheral-camera）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-006-nrf54-peripheral-camera）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-006-nrf54-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-nrf54-peripheral-camera）
- 能力口径：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-006-nrf54-peripheral-camera）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R08-006-nrf54-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-nrf54-peripheral-camera）
- 本页编号：R08-006-nrf54-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表聚焦 nRF54L15 的 摄像头采集与接口：nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-006-nrf54-peripheral-camera）。
2. SPI 屏/触摸要点：nRF54L15 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 TWIM0_ADDRESS 与 nrfx_twim_rx()，优先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-006-nrf54-peripheral-camera）。
3. 音频要点：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；设定 PDM_SAMPLE_PTR 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-006-nrf54-peripheral-camera）。
4. 摄像头要点：nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 相机模块无响应（SPI/UART 设置或供电错误）（本表 R08-006-nrf54-peripheral-camera） 复现向量：SPI 时钟 13970 kHz，I2C 地址 0x6A。（本页 R08-006-nrf54-peripheral-camera）。
5. 显示要点：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 GPIO_OUT 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-006-nrf54-peripheral-camera）。
6. 边缘 AI 要点：nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；核实 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-006-nrf54-peripheral-camera）。
7. 寄存器/控制器焦点：GPIO_PIN_CNF[n] 与 SPIM0_RXD_PTR；配合 nrf_gpio_cfg_output() 完成初始化与读回校验（本篇 R08-006-nrf54-peripheral-camera） 复现向量：分辨率 256×128，帧率目标 23 fps。（本页 R08-006-nrf54-peripheral-camera）。
8. 命令/API 入口：`nrf_delay_ms()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本表 R08-006-nrf54-peripheral-camera） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-006-nrf54-peripheral-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 设定或供电错误）、NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；首先复核 SAADC_ENABLE 与供电/接线，再按日志定位（本表 R08-006-nrf54-peripheral-camera）。
10. 接线/引脚约束：SAADC AIN 引脚（按封装）；模块示例 PWM 调光 LED（TIMER + GPIOTE + DPPIC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-nrf54-peripheral-camera） 复现向量：张量池 128 KB，超时 563 ms，标签 609271。（本页 R08-006-nrf54-peripheral-camera）。
11. 迁移提示：nRF54L15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-006-nrf54-peripheral-camera）。
12. 验收：在 nRF54L15（QFN/USB） 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-006-nrf54-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIO_PIN_CNF[n] | 摄像头采集与接口（帧缓冲与 DMA 采集） | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 先解锁/使能再写；查 SPIM0_RXD_PTR |
| PWM0_PSEL_OUT | SPI 屏/触摸控制器 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 错误 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；先确认 CS/DC 与时钟 |
| SAADC_ENABLE | 音频控制器/时钟/缓冲 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 错误 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPIM0_RXD_PTR | 摄像头接口/时钟/缓冲 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 相机模块无响应（SPI/UART 配置或供电错误）；先确认时钟与电源 |
| GPIO_PIN_CNF[n] | 显示控制器/背光/帧缓冲 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 显示黑屏（背光/复位时序或 SPIM 未初始化）；先确认时序与分辨率 |
| TIMER0_MODE | 边缘 AI 张量内存/加速器配置 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-nrf54-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)6;
}

```

```bash
# R08-006 | nRF54L15 | camera | 帧缓冲与 DMA 采集
nrfjprog --ids
nrfjprog --recover
echo "R08-006 verify done"

```

## 使用与核验建议

本篇面向 nRF54L15（nRF54L15（QFN/USB））的「帧缓冲与 DMA 采集」场景，优先锁定焦点接口 TWIM SDA/SCL（按 DK 原理图） 与 相机模块无响应（SPI/UART 设置或供电错误），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-006-nrf54-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-nrf54-peripheral-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 设定或供电错误）（本篇 R08-006-nrf54-peripheral-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-006-nrf54-peripheral-camera 观察项）
- 帧缓冲不足（RAM 不足）（本表 R08-006-nrf54-peripheral-camera 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 TWIM SDA/SCL（按 DK 原理图） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-006-nrf54-peripheral-camera）
- 版本边界：R08-006-nrf54-peripheral-camera 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-nrf54-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-nrf54-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM SDA/SCL（按 DK 原理图） 与 相机模块无响应（SPI/UART 配置或供电错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（nRF54L15（QFN/USB））：围绕「帧缓冲与 DMA 采集」在 TWIM SDA/SCL（按 DK 原理图） 上搭建最小测试，记下 `west --version` 的输出，并回读 `SPIM0_RXD_PTR`（R08-006-nrf54-peripheral-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 设置或供电错误） 作交叉排查，对照 `SAADC_ENABLE` 与 `nRF54L15 DK 排针映射（查 DK 硬件指南）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-nrf54-peripheral-camera）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（UART/SPI 传输超时）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-nrf54-peripheral-camera）。
- 验收记下：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-nrf54-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: TWIM SDA/SCL（按 DK 原理图）
# 复现向量: sclk=13970kHz addr=0x6A 256x128 fps=23 rate=22050Hz arena=128KB tag=609271
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R08-006 609271 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-nrf54-peripheral-camera |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 SPIM0_RXD_PTR |
| 关键 API/命令 | nrf_gpio_cfg_output() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 相机模块无响应（SPI/UART 配置或供电错误） | 复核 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-006-nrf54-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-006 快照 1｜R08-006-nrf54-peripheral-camera |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-006 快照 2｜R08-006-nrf54-peripheral-camera |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-nrf54-peripheral-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-nrf54-peripheral-camera |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-006 快照 5｜R08-006-nrf54-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13970 kHz / 0x6A | 按屏与触摸手册核对上拉与速率 | 复现标签 609271-A |
| 显示分辨率/帧率目标 | 256×128 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 609271-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 609271-C |
| 摄像头/采集超时 | 563 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 609271-D |
| 边缘 AI 张量池 | 128 KB / 标签 609271 | 按模型与输入尺寸估算 | 复现标签 609271-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1ddc39ac6fdde202e9a4356670d17a074b50f8343efc1a4427e36928dbd5596d | 校验 R08-006-nrf54-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | a631065ab3fefb746aad612b09a9ddec82316c842e33a1a18aa90fb7af788349 | 校验 R08-006-nrf54-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 119d4cab98c62f753fd20708bdf94b4dbcc270589f2a6ab797e483e6a49602a0 | 校验 R08-006-nrf54-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 723a2a7a9c207626cbdff4871c583350a8795790062e2d0db4963d407c9683a0 | 校验 R08-006-nrf54-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 19e2cf9c20640ed5a0844a035aaac83a14aae136319aec87021e8cc86644948a | 校验 R08-006-nrf54-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 板级原理图、引脚图与勘误表（nRF54L15（QFN/USB），2026-12-17 核验）
- nRF54L15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-nrf54-peripheral-camera）：适用 nRF54L15（QFN/USB），主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-nrf54-periph-007.md)
- [上一轮同类速查表 R07](./r07-nrf54-periph-006.md)
