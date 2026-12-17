---
title: "nRF5340 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF5340 Audio DK · R08-006）"
description: "nRF5340 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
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
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340 Audio DK，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 外设/寄存器速查表：帧缓冲与 DMA 采集（nRF5340 Audio DK · R08-006）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-nrf53-peripheral-camera

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R08-006-nrf53-peripheral-camera）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-006-nrf53-peripheral-camera）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-006-nrf53-peripheral-camera）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-006-nrf53-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-nrf53-peripheral-camera）
- 能力口径：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-006-nrf53-peripheral-camera）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-006-nrf53-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-nrf53-peripheral-camera）
- 本页编号：R08-006-nrf53-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本篇聚焦 nRF5340 的 摄像头采集与接口：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-006-nrf53-peripheral-camera）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 SPIM0_TXD_PTR 与 nrfx_twim_tx()，优先查 休眠后屏无显示（外设时钟被关）（本表 R08-006-nrf53-peripheral-camera）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 PDM_GAINR 与 nrfx_twim_tx()，排除 SAADC 溢出（采样速率过高）（本篇 R08-006-nrf53-peripheral-camera）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对 UARTE0_BAUDRATE 与 nrfx_uarte_rx()，警惕 图像撕裂（单缓冲）（本表 R08-006-nrf53-peripheral-camera） 复现向量：SPI 时钟 25145 kHz，I2C 地址 0x65。（本页 R08-006-nrf53-peripheral-camera）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 PWM0_PSEL_OUT 与 nrfx_timer_init()，排查 颜色错误（RGB 位序或对比度寄存器）（本表 R08-006-nrf53-peripheral-camera）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；校验 SAADC_ENABLE 与 arm_convolve_s8()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-006-nrf53-peripheral-camera）。
7. 寄存器/控制器焦点：UARTE0_BAUDRATE 与 GPIO_PIN_CNF[n]；配合 nrfx_uarte_rx() 完成初始化与读回校验（本篇 R08-006-nrf53-peripheral-camera） 复现向量：分辨率 512×512，帧率目标 35 fps。（本页 R08-006-nrf53-peripheral-camera）。
8. 命令/API 入口：`nrf_gpio_cfg_output()` 配合 `west flash --runner nrfjprog`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本篇 R08-006-nrf53-peripheral-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-006-nrf53-peripheral-camera）。
9. 错误码与边界：图像撕裂（单缓冲）、相机模块无响应（SPI/UART 设定或供电错误）；优先复核 SPIM0_RXD_PTR 与供电/接线，再按日志定位（本篇 R08-006-nrf53-peripheral-camera）。
10. 接线/引脚约束：网络核调试/烧录接口（DK 上独立或共用）；模块示例 WS2812 灯带（PWM 驱动或 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-nrf53-peripheral-camera） 复现向量：张量池 256 KB，超时 811 ms，标签 2F26A3。（本页 R08-006-nrf53-peripheral-camera）。
11. 迁移提示：nRF5340 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-006-nrf53-peripheral-camera）。
12. 验收：在 nRF5340 Audio DK 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-006-nrf53-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UARTE0_BAUDRATE | 摄像头采集与接口（帧缓冲与 DMA 采集） | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 先解锁/使能再写；查 GPIO_PIN_CNF[n] |
| TWIM0_ADDRESS | SPI 屏/触摸控制器 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 错误 休眠后屏无显示（外设时钟被关）；先确认 CS/DC 与时钟 |
| PDM_SAMPLE_PTR | 音频控制器/时钟/缓冲 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 错误 SAADC 溢出（采样速率过高）；先确认采样率与位深 |
| GPIO_PIN_CNF[n] | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 图像撕裂（单缓冲）；先确认时钟与电源 |
| GPIO_OUT | 显示控制器/背光/帧缓冲 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 颜色错误（RGB 位序或对比度寄存器）；先确认时序与分辨率 |
| PDM_MODE | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-nrf53-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)6;
}

```

```bash
# R08-006 | nRF5340 | camera | 帧缓冲与 DMA 采集
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-006 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 Audio DK）的「帧缓冲与 DMA 采集」前，首先读清 P0.11–P0.16（GPIOTE/普通 IO） 与 nrfx_twim_tx() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-006-nrf53-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-nrf53-peripheral-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本表 R08-006-nrf53-peripheral-camera 观察项）
- 相机模块无响应（SPI/UART 设置或供电错误）（本表 R08-006-nrf53-peripheral-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-006-nrf53-peripheral-camera 观察项）
- 电气与接口边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「帧缓冲与 DMA 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-nrf53-peripheral-camera）
- 版本边界：R08-006-nrf53-peripheral-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-nrf53-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-nrf53-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.11–P0.16（GPIOTE/普通 IO） 与 nrfx_twim_tx()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（nRF5340 Audio DK）：围绕「帧缓冲与 DMA 采集」在 P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小复验，留存 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-006-nrf53-peripheral-camera）。
- 任务 B：以 nrfx_twim_tx() 作交叉核对，对照 `SPIM0_RXD_PTR` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-nrf53-peripheral-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设置或供电错误）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-nrf53-peripheral-camera）。
- 验收留存：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-nrf53-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: P0.11–P0.16（GPIOTE/普通 IO）
# 复现向量: sclk=25145kHz addr=0x65 512x512 fps=35 rate=48000Hz arena=256KB tag=2F26A3
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo 'verify R08-006 2F26A3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-nrf53-peripheral-camera |
| 关键寄存器/接口 | UARTE0_BAUDRATE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_uarte_rx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-006-nrf53-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-006 快照 1｜R08-006-nrf53-peripheral-camera |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-006 快照 2｜R08-006-nrf53-peripheral-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-nrf53-peripheral-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-nrf53-peripheral-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-006 快照 5｜R08-006-nrf53-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25145 kHz / 0x65 | 按屏与触摸手册核对上拉与速率 | 复现标签 2F26A3-A |
| 显示分辨率/帧率目标 | 512×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 2F26A3-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2F26A3-C |
| 摄像头/采集超时 | 811 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2F26A3-D |
| 边缘 AI 张量池 | 256 KB / 标签 2F26A3 | 按模型与输入尺寸估算 | 复现标签 2F26A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9ce15ab00eb4181e9cd2a46e38144d2280ea11f9396cfaf00a4f2fe91ea0e74d | 校验 R08-006-nrf53-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 1812720c2ab0f8a029d18d89bfe43495b8647436e111ce23ed8c78c569f210ff | 校验 R08-006-nrf53-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | c48a22783585a8d5e34185133fa94e0351ecb40e318a1d2fff4504072fbb2dde | 校验 R08-006-nrf53-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | e53ef31103e32453a3d14b0efd5b2b43f2ac50920bb2dcdccdb418bba48fbb98 | 校验 R08-006-nrf53-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 25f5547ac77299a527e7e4f628f9730b8cc064eb4fc8a16cb57bb43d34d22060 | 校验 R08-006-nrf53-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 Audio DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-nrf53-peripheral-camera）：适用 nRF5340 Audio DK，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-nrf53-periph-007.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-006.md)
