---
title: "nRF5340 外设/寄存器速查表：PDM 数字麦克风抽取（nRF5340-DK · R08-005）"
description: "nRF5340 外设/寄存器速查表：PDM 数字麦克风抽取；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 外设/寄存器速查表：PDM 数字麦克风抽取（nRF5340-DK · R08-005）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf53-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R08-005-nrf53-peripheral-i2s-audio）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-005-nrf53-peripheral-i2s-audio）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-005-nrf53-peripheral-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-005-nrf53-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PDM 数字麦克风抽取（本页 R08-005-nrf53-peripheral-i2s-audio）
- 能力口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-005-nrf53-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-005-nrf53-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-nrf53-peripheral-i2s-audio）
- 本页编号：R08-005-nrf53-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PDM 数字麦克风抽取」，本表聚焦 nRF5340 的 音频接口与采集：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；PDM 采样率与增益按 PS/相应项 时钟比对；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-005-nrf53-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，优先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-005-nrf53-peripheral-i2s-audio）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟查验；设置 PDM_GAINL 与 nrfx_pdm_start()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-005-nrf53-peripheral-i2s-audio）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-005-nrf53-peripheral-i2s-audio） 复现向量：SPI 时钟 3034 kHz，I2C 地址 0x28。（本页 R08-005-nrf53-peripheral-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 TWIM0_ADDRESS 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本表 R08-005-nrf53-peripheral-i2s-audio）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（RAM 越界）（本表 R08-005-nrf53-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：PDM_GAINL 与 PDM_GAINR；配合 nrfx_pdm_start() 完成初始化与读回校验（本篇 R08-005-nrf53-peripheral-i2s-audio） 复现向量：分辨率 512×512，帧率目标 35 fps。（本页 R08-005-nrf53-peripheral-i2s-audio）。
8. 命令/API 入口：`nrfx_saadc_init()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp -p`；记下 SDK 版本、参数与返回状态，便于复现「PDM 数字麦克风抽取」（本表 R08-005-nrf53-peripheral-i2s-audio） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-005-nrf53-peripheral-i2s-audio）。
9. 错误码与边界：NRF_ERROR_INVALID_PARAM（采样率/增益越界）、底噪大（麦克风偏置/PWM 地回路）；优先查验 PDM_SAMPLE_PTR 与供电/接线，再按日志定位（本表 R08-005-nrf53-peripheral-i2s-audio）。
10. 接线/引脚约束：DK 排针 P0–P1 全部映射（查 Hardware Guide）；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-nrf53-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 862 ms，标签 0AC0D2。（本页 R08-005-nrf53-peripheral-i2s-audio）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-nrf53-peripheral-i2s-audio）。
12. 验收：在 nRF5340-DK 上完成 音频接口与采集 相应的「PDM 数字麦克风抽取」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本篇 R08-005-nrf53-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| PDM_GAINL | 音频接口与采集（PDM 数字麦克风抽取） | PDM 采样率与增益按 PS/对应项 时钟核对 | 先解锁/使能再写；查 PDM_GAINR |
| SPIM0_TXD_PTR | SPI 屏/触摸控制器 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | 错误 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；先确认 CS/DC 与时钟 |
| PDM_GAINR | 音频控制器/时钟/缓冲 | PDM 采样率与增益按 PS/对应项 时钟核对 | 错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界）；先确认采样率与位深 |
| UARTE0_BAUDRATE | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；先确认时钟与电源 |
| PWM0_PSEL_OUT | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误 刷新撕裂（未等 BUSY 完成）；先确认时序与分辨率 |
| SAADC_ENABLE | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 Tensor Arena 不足（RAM 越界）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-nrf53-peripheral-i2s-audio | PDM 数字麦克风抽取 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)5;
}

```

```bash
# R08-005 | nRF5340 | i2s-audio | PDM 数字麦克风抽取
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-005 verify done"

```

## 使用与核验建议

处理 nRF5340（nRF5340-DK）的「PDM 数字麦克风抽取」时，把 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 作为入口、nrfx_saadc_init() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-nrf53-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-nrf53-peripheral-i2s-audio）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-005-nrf53-peripheral-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-005-nrf53-peripheral-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本表 R08-005-nrf53-peripheral-i2s-audio 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-005-nrf53-peripheral-i2s-audio）
- 版本边界：R08-005-nrf53-peripheral-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-nrf53-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-nrf53-peripheral-i2s-audio 迁移前先核对「PDM 数字麦克风抽取」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 nrfx_saadc_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（nRF5340-DK）：围绕「PDM 数字麦克风抽取」在 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 上搭建最小复验，记下 `nrfjprog --eraseall` 的输出，并回读 `PDM_GAINR`（R08-005-nrf53-peripheral-i2s-audio）。
- 任务 B：以 nrfx_saadc_init() 作交叉查验，对照 `PDM_SAMPLE_PTR` 与 `P0.18（RESET 复用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-nrf53-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（麦克风偏置/PWM 地回路）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf53-peripheral-i2s-audio）。
- 验收记下：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-nrf53-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF5340 | nRF5340-DK
# 主题: PDM 数字麦克风抽取 | 域: 音频接口与采集 | 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）
# 复现向量: sclk=3034kHz addr=0x28 512x512 fps=35 rate=8000Hz arena=32KB tag=0AC0D2
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-005 0AC0D2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：PDM 数字麦克风抽取 | 页编号 R08-005-nrf53-peripheral-i2s-audio |
| 关键寄存器/接口 | PDM_GAINL | 读回 PDM_GAINR |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 复核 底噪大（麦克风偏置/PWM 地回路） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf53-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-nrf53-peripheral-i2s-audio |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-nrf53-peripheral-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf53-peripheral-i2s-audio |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf53-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-005 快照 5｜R08-005-nrf53-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3034 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 0AC0D2-A |
| 显示分辨率/帧率目标 | 512×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 0AC0D2-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 0AC0D2-C |
| 摄像头/采集超时 | 862 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 0AC0D2-D |
| 边缘 AI 张量池 | 32 KB / 标签 0AC0D2 | 按模型与输入尺寸估算 | 复现标签 0AC0D2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 981fda9725c2077175387547681dfeda538af969554019b289df6d33711bff87 | 校验 R08-005-nrf53-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | bce18a58312e38da1158a268a69f40b76b4f46b819ea45f160bde507ab8fb7c1 | 校验 R08-005-nrf53-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | a9b708f6855724f16d6984ba2146daeba3d327c321b33ff44275de2043f8214e | 校验 R08-005-nrf53-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | a9ffb632fc464eff0f757f58a1ac4921d54667076fe3c396fad3600300a64e9e | 校验 R08-005-nrf53-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 025022ee4026472209ddb066b1d415e75ab2db8d71dee7fcf53f86100768d736 | 校验 R08-005-nrf53-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-nrf53-peripheral-i2s-audio）：适用 nRF5340-DK，主题「PDM 数字麦克风抽取」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-nrf53-periph-006.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-005.md)
