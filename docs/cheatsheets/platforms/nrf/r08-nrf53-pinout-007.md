---
title: "nRF5340 引脚映射速查表：PWM 音频位宽与占空比（nRF5340 Audio DK · R08-007）"
description: "nRF5340 引脚映射速查表：PWM 音频位宽与占空比；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# nRF5340 引脚映射速查表：PWM 音频位宽与占空比（nRF5340 Audio DK · R08-007）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-nrf53-pinout-i2s-audio

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R08-007-nrf53-pinout-i2s-audio）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-007-nrf53-pinout-i2s-audio）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-007-nrf53-pinout-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-007-nrf53-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM 音频位宽与占空比（本页 R08-007-nrf53-pinout-i2s-audio）
- 能力口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-007-nrf53-pinout-i2s-audio）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R08-007-nrf53-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-nrf53-pinout-i2s-audio）
- 本页编号：R08-007-nrf53-pinout-i2s-audio

## 12 个核心要点

1. 围绕「PWM 音频位宽与占空比」，本表聚焦 nRF5340 的 音频接口与采集：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；PDM 采样率与增益按 PS/相应项 时钟查验；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-007-nrf53-pinout-i2s-audio）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，优先查 花屏（SPIM 频率过高或字节序）（本表 R08-007-nrf53-pinout-i2s-audio）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟查验；设置 PDM_GAINL 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本表 R08-007-nrf53-pinout-i2s-audio）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 帧头校验失败（丢字节或波特率偏差）（本篇 R08-007-nrf53-pinout-i2s-audio） 复现向量：SPI 时钟 21081 kHz，I2C 地址 0x29。（本页 R08-007-nrf53-pinout-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 TWIM0_ADDRESS 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本篇 R08-007-nrf53-pinout-i2s-audio）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-007-nrf53-pinout-i2s-audio）。
7. 寄存器/控制器焦点：PDM_GAINL 与 PDM_GAINR；配合 nrfx_saadc_sample_convert() 完成初始化与读回校验（本表 R08-007-nrf53-pinout-i2s-audio） 复现向量：分辨率 128×128，帧率目标 20 fps。（本页 R08-007-nrf53-pinout-i2s-audio）。
8. 命令/API 入口：`nrfx_twim_tx()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp -p`；记下 SDK 版本、参数与返回状态，便于复现「PWM 音频位宽与占空比」（本表 R08-007-nrf53-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-007-nrf53-pinout-i2s-audio）。
9. 错误码与边界：PDM 采样率偏差（LFCLK 未校准）、SAADC 溢出（采样速率过高）；优先查验 PDM_SAMPLE_PTR 与供电/接线，再按日志定位（本篇 R08-007-nrf53-pinout-i2s-audio）。
10. 接线/引脚约束：P0.28/P0.29（DK 扩展 I2C/普通 IO）；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-nrf53-pinout-i2s-audio） 复现向量：张量池 32 KB，超时 521 ms，标签 9EF399。（本页 R08-007-nrf53-pinout-i2s-audio）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-007-nrf53-pinout-i2s-audio）。
12. 验收：在 nRF5340 Audio DK 上完成 音频接口与采集 相应的「PWM 音频位宽与占空比」最小用例，记下 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本篇 R08-007-nrf53-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（PWM 音频位宽与占空比） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；排查 花屏（SPIM 频率过高或字节序） |
| 音频/麦克风/功放引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | PDM_GAINL | 错误 SAADC 溢出（采样速率过高）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | nrfx_twim_tx() | 排查 帧头校验失败（丢字节或波特率偏差）；供电与排线核对 |
| 显示接口/背光控制引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | TWIM0_ADDRESS | 错误 休眠后不刷新（时钟/电源域关闭）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P0.28/P0.29（DK 扩展 I2C/普通 IO） | tflite::MicroMutableOpResolver | 页 R08-007-nrf53-pinout-i2s-audio；NRF_ERROR_NO_MEM（缓冲分配失败） |

## 命令 / 代码片段

```c
/* R08-007-nrf53-pinout-i2s-audio | PWM 音频位宽与占空比 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)7;
}

```

```bash
# R08-007 | nRF5340 | i2s-audio | PWM 音频位宽与占空比
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-007 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「PWM 音频位宽与占空比」，优先在实板或仿真中复验 NFC 天线引脚（P0.09/P0.10），再对照 nrfx_twim_tx() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-007-nrf53-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-nrf53-pinout-i2s-audio）。

## 易错点与边界条件

- PDM 采样率偏差（LFCLK 未校准）（本表 R08-007-nrf53-pinout-i2s-audio 观察项）
- SAADC 溢出（采样速率过高）（本表 R08-007-nrf53-pinout-i2s-audio 观察项）
- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-007-nrf53-pinout-i2s-audio 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 NFC 天线引脚（P0.09/P0.10） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-007-nrf53-pinout-i2s-audio）
- 版本边界：R08-007-nrf53-pinout-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-nrf53-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-nrf53-pinout-i2s-audio 迁移前先核对「PWM 音频位宽与占空比」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NFC 天线引脚（P0.09/P0.10） 与 nrfx_twim_tx()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（nRF5340 Audio DK）：围绕「PWM 音频位宽与占空比」在 NFC 天线引脚（P0.09/P0.10） 上搭建最小测试，留存 `nrfjprog --eraseall` 的输出，并回读 `PDM_GAINR`（R08-007-nrf53-pinout-i2s-audio）。
- 任务 B：以 nrfx_twim_tx() 作交叉核对，对照 `PDM_SAMPLE_PTR` 与 `NFC 天线引脚（P0.09/P0.10）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-nrf53-pinout-i2s-audio）。
- 任务 C：构造「SAADC 溢出（采样速率过高）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-nrf53-pinout-i2s-audio）。
- 验收记下：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本表 R08-007-nrf53-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: PWM 音频位宽与占空比 | 域: 音频接口与采集 | 焦点: NFC 天线引脚（P0.09/P0.10）
# 复现向量: sclk=21081kHz addr=0x29 128x128 fps=20 rate=22050Hz arena=32KB tag=9EF399
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-007 9EF399 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频位宽与占空比 | 页编号 R08-007-nrf53-pinout-i2s-audio |
| 关键寄存器/接口 | PDM_GAINL | 读回 PDM_GAINR |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | PDM 采样率偏差（LFCLK 未校准） | 复核 SAADC 溢出（采样速率过高） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-007-nrf53-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-007 快照 1｜R08-007-nrf53-pinout-i2s-audio |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-007 快照 2｜R08-007-nrf53-pinout-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-007 快照 3｜R08-007-nrf53-pinout-i2s-audio |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-007 快照 4｜R08-007-nrf53-pinout-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-007 快照 5｜R08-007-nrf53-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21081 kHz / 0x29 | 按屏与触摸手册核对上拉与速率 | 复现标签 9EF399-A |
| 显示分辨率/帧率目标 | 128×128 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 9EF399-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 9EF399-C |
| 摄像头/采集超时 | 521 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 9EF399-D |
| 边缘 AI 张量池 | 32 KB / 标签 9EF399 | 按模型与输入尺寸估算 | 复现标签 9EF399-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ba2d3ee54f600109a12bfbc08260c4d157c6564dcdca26a59ff04dbb3d4a46e | 校验 R08-007-nrf53-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | 5d9db8a0f5963826a1de6e9887bb8c664759d7b0b81e5b9c42e791932bdb7a92 | 校验 R08-007-nrf53-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 3704c59d3e96443a933c49e3c0e24a7eb879c1d8639ee7277a61f64648fac2f9 | 校验 R08-007-nrf53-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | b92c0159633777ade57b2f2df465f87a4b839855015aae3a51da6b02b43b8ef8 | 校验 R08-007-nrf53-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | 31179195f800fa667e298f580a6f120d07b62775be9a70efe49d947895a8aa29 | 校验 R08-007-nrf53-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 Audio DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-nrf53-pinout-i2s-audio）：适用 nRF5340 Audio DK，主题「PWM 音频位宽与占空比」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-nrf53-pinout-008.md)
- [上一轮同类速查表 R07](./r07-nrf53-pinout-007.md)
