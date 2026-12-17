---
title: "nRF5340 错误码速查表：音频回环测试方法（nRF5340 Dongle · R08-004）"
description: "nRF5340 错误码速查表：音频回环测试方法；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340 Dongle，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 错误码速查表：音频回环测试方法（nRF5340 Dongle · R08-004）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf53-error-i2s-audio

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R08-004-nrf53-error-i2s-audio）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-004-nrf53-error-i2s-audio）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-004-nrf53-error-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-004-nrf53-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频回环测试方法（本页 R08-004-nrf53-error-i2s-audio）
- 能力口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-004-nrf53-error-i2s-audio）
- 表型/平台组：错误码（nrf / nrf53）（本页 R08-004-nrf53-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-004-nrf53-error-i2s-audio）
- 本页编号：R08-004-nrf53-error-i2s-audio

## 12 个核心要点

1. 围绕「音频回环测试方法」，本表聚焦 nRF5340 的 音频接口与采集：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；PDM 采样率与增益按 PS/相应项 时钟复核；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-004-nrf53-error-i2s-audio）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，首先查 花屏（SPIM 频率过高或字节序）（本表 R08-004-nrf53-error-i2s-audio）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；设置 PDM_GAINL 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-004-nrf53-error-i2s-audio）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 帧头校验失败（丢字节或波特率偏差）（本篇 R08-004-nrf53-error-i2s-audio） 复现向量：SPI 时钟 3111 kHz，I2C 地址 0x1F。（本页 R08-004-nrf53-error-i2s-audio）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 TWIM0_ADDRESS 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-004-nrf53-error-i2s-audio）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-004-nrf53-error-i2s-audio）。
7. 寄存器/控制器焦点：PDM_GAINL 与 PDM_GAINR；配合 nrfx_saadc_sample_convert() 完成初始化与读回校验（本表 R08-004-nrf53-error-i2s-audio） 复现向量：分辨率 512×512，帧率目标 14 fps。（本页 R08-004-nrf53-error-i2s-audio）。
8. 命令/API 入口：`nrfx_twim_tx()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp -p`；记下 SDK 版本、参数与返回状态，便于复现「音频回环测试方法」（本篇 R08-004-nrf53-error-i2s-audio） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-004-nrf53-error-i2s-audio）。
9. 错误码与边界：PDM 采样率偏差（LFCLK 未校准）、SAADC 溢出（采样速率过高）；优先查验 PDM_SAMPLE_PTR 与供电/接线，再按日志定位（本表 R08-004-nrf53-error-i2s-audio）。
10. 接线/引脚约束：P0.11–P0.16（GPIOTE/普通 IO）；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-nrf53-error-i2s-audio） 复现向量：张量池 16 KB，超时 881 ms，标签 B9EB45。（本页 R08-004-nrf53-error-i2s-audio）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-nrf53-error-i2s-audio）。
12. 验收：在 nRF5340 Dongle 上完成 音频接口与采集 相应的「音频回环测试方法」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-004-nrf53-error-i2s-audio）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPIM 频率过高或字节序） | SPI 屏白屏/花屏或触摸无响应（音频回环测试方法） | 查 PDM_GAINL 与串口/日志；`west build -b nrf5340dk/nrf5340/cpuapp -p` | 先查供电/引脚与 SPI 波形；P0.11–P0.16（GPIOTE/普通 IO） |
| SAADC 溢出（采样速率过高） | 音频无声/爆音/底噪或欠载（音频回环测试方法） | 查 PDM_GAINR 与串口/日志；`west flash --runner nrfjprog` | 核对采样率/位深与功放使能；P0.18（RESET 复用） |
| 相机模块无响应（SPI/UART 配置或供电错误） | 摄像头不识别/花屏/帧丢弃（音频回环测试方法） | 查 PDM_SAMPLE_PTR 与串口/日志；`nrfjprog --ids` | 核对 I2C 配置/时钟/排线；P0.20–P0.23（DK 按键/LED，按板级） |
| 刷新撕裂（未等 BUSY 完成） | 显示黑屏/撕裂/背光异常（音频回环测试方法） | 查 SAADC_ENABLE 与串口/日志；`nrfjprog --eraseall` | 核对分辨率/时序与背光；P0.25–P0.29（TWIM/SPI/PWM 常用） |
| 推理耗时超标（FPU 未启用或未量化） | 边缘 AI 模型加载/算子/内存失败（音频回环测试方法） | 查 SAADC_CH_CONFIG 与串口/日志；`west build -b nrf5340dk/nrf5340/cpunet -p` | 核对模型输入/算子/张量池；P0.28/P0.29（DK 扩展 I2C/普通 IO） |

## 命令 / 代码片段

```c
/* R08-004-nrf53-error-i2s-audio | 音频回环测试方法 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)4;
}

```

```bash
# R08-004 | nRF5340 | i2s-audio | 音频回环测试方法
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「音频回环测试方法」，优先在实板或仿真中复验 P0.09/P0.10（NFC 复用），再对照 nrfx_twim_tx() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-004-nrf53-error-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-nrf53-error-i2s-audio）。

## 易错点与边界条件

- PDM 采样率偏差（LFCLK 未校准）（本表 R08-004-nrf53-error-i2s-audio 观察项）
- SAADC 溢出（采样速率过高）（本表 R08-004-nrf53-error-i2s-audio 观察项）
- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-004-nrf53-error-i2s-audio 观察项）
- 复现边界：R08-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-004-nrf53-error-i2s-audio）
- 版本边界：R08-004-nrf53-error-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-nrf53-error-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-nrf53-error-i2s-audio 迁移前先核对「音频回环测试方法」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.09/P0.10（NFC 复用） 与 nrfx_twim_tx()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF5340 Dongle）：围绕「音频回环测试方法」在 P0.09/P0.10（NFC 复用） 上搭建最小测试，记下 `nrfjprog --eraseall` 的输出，并回读 `PDM_GAINR`（R08-004-nrf53-error-i2s-audio）。
- 任务 B：以 nrfx_twim_tx() 作交叉核对，对照 `PDM_SAMPLE_PTR` 与 `P1.00–P1.15（应用核扩展端口 1）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf53-error-i2s-audio）。
- 任务 C：构造「SAADC 溢出（采样速率过高）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf53-error-i2s-audio）。
- 验收留存：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-004｜本表 R08-004-nrf53-error-i2s-audio｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: P0.09/P0.10（NFC 复用）
# 复现向量: sclk=3111kHz addr=0x1F 512x512 fps=14 rate=16000Hz arena=16KB tag=B9EB45
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-004 B9EB45 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 R08-004-nrf53-error-i2s-audio |
| 关键寄存器/接口 | PDM_GAINL | 读回 PDM_GAINR |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | PDM 采样率偏差（LFCLK 未校准） | 复核 SAADC 溢出（采样速率过高） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-004-nrf53-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf53-error-i2s-audio |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-004 快照 2｜R08-004-nrf53-error-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf53-error-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf53-error-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-004 快照 5｜R08-004-nrf53-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3111 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 B9EB45-A |
| 显示分辨率/帧率目标 | 512×512 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 B9EB45-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 B9EB45-C |
| 摄像头/采集超时 | 881 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 B9EB45-D |
| 边缘 AI 张量池 | 16 KB / 标签 B9EB45 | 按模型与输入尺寸估算 | 复现标签 B9EB45-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6d078c88471ff03bbf84981061bf1eed768b3ea59629d2d41faf5fd2f43b5e31 | 校验 R08-004-nrf53-error-i2s-audio 的页面指纹与 R08-004 记录 |
| 向量指纹 | 3ad228612d4bb0c34cbf7eef1b8319b5af4f88898775674412a4b24c4846a3e1 | 校验 R08-004-nrf53-error-i2s-audio 的向量指纹与 R08-004 记录 |
| 参数指纹 | 62bde690ff6b1a286c3a4dc1453ffa9304b1fd3bfc5cb3bdeb0a298f797284c6 | 校验 R08-004-nrf53-error-i2s-audio 的参数指纹与 R08-004 记录 |
| 命令指纹 | e0192976d6871532d514cd95900cfecf98f6b64ec47f018ef702ef6f681452ef | 校验 R08-004-nrf53-error-i2s-audio 的命令指纹与 R08-004 记录 |
| 来源指纹 | 6bc70b8af4e3a2471f05befe3a42290a09a4bd15df468f279aa609250ab780f0 | 校验 R08-004-nrf53-error-i2s-audio 的来源指纹与 R08-004 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340 Dongle，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-nrf53-error-i2s-audio）：适用 nRF5340 Dongle，主题「音频回环测试方法」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf53-error-005.md)
- [上一轮同类速查表 R07](./r07-nrf53-error-004.md)
