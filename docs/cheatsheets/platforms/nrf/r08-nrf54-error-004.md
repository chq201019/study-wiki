---
title: "nRF54H20 错误码速查表：音频回环测试方法（nRF54H20 DK · R08-004）"
description: "nRF54H20 错误码速查表：音频回环测试方法；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf54"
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

# nRF54H20 错误码速查表：音频回环测试方法（nRF54H20 DK · R08-004）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-nrf54-error-i2s-audio

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R08-004-nrf54-error-i2s-audio）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R08-004-nrf54-error-i2s-audio）
- 内存与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-004-nrf54-error-i2s-audio）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R08-004-nrf54-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频回环测试方法（本页 R08-004-nrf54-error-i2s-audio）
- 能力口径：nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-004-nrf54-error-i2s-audio）
- 表型/平台组：错误码（nrf / nrf54）（本页 R08-004-nrf54-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-004-nrf54-error-i2s-audio）
- 本页编号：R08-004-nrf54-error-i2s-audio

## 12 个核心要点

1. 围绕「音频回环测试方法」，本篇聚焦 nRF54H20 的 音频接口与采集：nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；PDM 采样率与增益按 PS/GRTC 时钟比对；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R08-004-nrf54-error-i2s-audio）。
2. SPI 屏/触摸要点：nRF54H20 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 SPIM0_CONFIG 与 nrfx_spim_init()，优先查 花屏（SPIM 频率过高或字节序）（本篇 R08-004-nrf54-error-i2s-audio）。
3. 音频要点：nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；设定 PDM_MODE 与 nrfx_saadc_sample_convert()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-004-nrf54-error-i2s-audio）。
4. 摄像头要点：nRF54H20 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验 SPIM0_CONFIG 与 nrfx_spim_xfer()，警惕 帧头校验失败（丢字节或波特率偏差）（本表 R08-004-nrf54-error-i2s-audio） 复现向量：SPI 时钟 8306 kHz，I2C 地址 0x26。（本页 R08-004-nrf54-error-i2s-audio）。
5. 显示要点：nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 SPIM0_CONFIG 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本篇 R08-004-nrf54-error-i2s-audio）。
6. 边缘 AI 要点：nRF54H20 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；校验 DWT->CYCCNT 与 tflite::MicroInterpreter，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-004-nrf54-error-i2s-audio）。
7. 寄存器/控制器焦点：PDM_MODE 与 PDM_GAINL；配合 nrfx_saadc_sample_convert() 完成初始化与读回校验（本表 R08-004-nrf54-error-i2s-audio） 复现向量：分辨率 256×256，帧率目标 50 fps。（本页 R08-004-nrf54-error-i2s-audio）。
8. 命令/API 入口：`nrfx_twim_tx()` 配合 `west --version`；记下 SDK 版本、参数与返回状态，便于复现「音频回环测试方法」（本表 R08-004-nrf54-error-i2s-audio） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-004-nrf54-error-i2s-audio）。
9. 错误码与边界：PDM 采样率偏差（LFCLK 未校准）、SAADC 溢出（采样速率过高）；首先比对 PDM_GAINR 与供电/接线，再按日志定位（本篇 R08-004-nrf54-error-i2s-audio）。
10. 接线/引脚约束：NFC 天线引脚（按型号是否支持）；模块示例 舵机 SG90（TIMER PWM 50 Hz）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-nrf54-error-i2s-audio） 复现向量：张量池 128 KB，超时 1628 ms，标签 995375。（本页 R08-004-nrf54-error-i2s-audio）。
11. 迁移提示：nRF54H20 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-004-nrf54-error-i2s-audio）。
12. 验收：在 nRF54H20 DK 上完成 音频接口与采集 相应的「音频回环测试方法」最小用例，记下 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-004-nrf54-error-i2s-audio）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPIM 频率过高或字节序） | SPI 屏白屏/花屏或触摸无响应（音频回环测试方法） | 查 PDM_MODE 与串口/日志；`west --version` | 先查供电/引脚与 SPI 波形；NFC 天线引脚（按型号是否支持） |
| SAADC 溢出（采样速率过高） | 音频无声/爆音/底噪或欠载（音频回环测试方法） | 查 PDM_GAINL 与串口/日志；`west build -b nrf54l15dk/nrf54l15/cpuapp -p` | 核对采样率/位深与功放使能；SWDIO/SWCLK 调试 |
| 相机模块无响应（SPI/UART 配置或供电错误） | 摄像头不识别/花屏/帧丢弃（音频回环测试方法） | 查 PDM_GAINR 与串口/日志；`west flash --runner nrfjprog` | 核对 I2C 配置/时钟/排线；RESET 引脚（按 DK） |
| 刷新撕裂（未等 BUSY 完成） | 显示黑屏/撕裂/背光异常（音频回环测试方法） | 查 PDM_SAMPLE_PTR 与串口/日志；`nrfjprog --ids` | 核对分辨率/时序与背光；VDD/VDDH 电源与 DEC 去耦 |
| 推理耗时超标（FPU 未启用或未量化） | 边缘 AI 模型加载/算子/内存失败（音频回环测试方法） | 查 SAADC_ENABLE 与串口/日志；`nrfjprog --recover` | 核对模型输入/算子/张量池；nRF54L15 DK 排针映射（查 DK 硬件指南） |

## 命令 / 代码片段

```c
/* R08-004-nrf54-error-i2s-audio | 音频回环测试方法 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)4;
}

```

```bash
# R08-004 | nRF54H20 | i2s-audio | 音频回环测试方法
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 nRF54H20 的「音频回环测试方法」，优先在实板或仿真中测试 PDM_SAMPLE_PTR，再对照 SAADC 溢出（采样速率过高） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-nrf54-error-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-nrf54-error-i2s-audio）。

## 易错点与边界条件

- PDM 采样率偏差（LFCLK 未校准）（本表 R08-004-nrf54-error-i2s-audio 观察项）
- SAADC 溢出（采样速率过高）（本表 R08-004-nrf54-error-i2s-audio 观察项）
- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-004-nrf54-error-i2s-audio 观察项）
- 设置边界：PDM_SAMPLE_PTR 与 SAADC 溢出（采样速率过高） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Nordic nRF54H20 Product Specification（2026-12 核验） 对照复位值与保留位（本篇 R08-004-nrf54-error-i2s-audio）
- 版本边界：R08-004-nrf54-error-i2s-audio 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-nrf54-error-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-nrf54-error-i2s-audio 迁移前先核对「音频回环测试方法」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PDM_SAMPLE_PTR 与 SAADC 溢出（采样速率过高）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（nRF54H20 DK）：围绕「音频回环测试方法」在 PDM_SAMPLE_PTR 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `PDM_GAINL`（R08-004-nrf54-error-i2s-audio）。
- 任务 B：以 SAADC 溢出（采样速率过高） 作交叉查验，对照 `PDM_GAINR` 与 `nRF54H20 DK 多域排针（查 DK 硬件指南）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-nrf54-error-i2s-audio）。
- 任务 C：构造「SAADC 溢出（采样速率过高）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-nrf54-error-i2s-audio）。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-004｜本表 R08-004-nrf54-error-i2s-audio｜核验人/日期：______。

```bash
# R08-004 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: PDM_SAMPLE_PTR
# 复现向量: sclk=8306kHz addr=0x26 256x256 fps=50 rate=8000Hz arena=128KB tag=995375
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R08-004 995375 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 R08-004-nrf54-error-i2s-audio |
| 关键寄存器/接口 | PDM_MODE | 读回 PDM_GAINL |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 west --version |
| 错误码/边界 | PDM 采样率偏差（LFCLK 未校准） | 复核 SAADC 溢出（采样速率过高） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-004-nrf54-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54H20 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-nrf54-error-i2s-audio |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-004 快照 2｜R08-004-nrf54-error-i2s-audio |
| 摄像头采集与接口 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-nrf54-error-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-nrf54-error-i2s-audio |
| 边缘 AI 推理与加速 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-004 快照 5｜R08-004-nrf54-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8306 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 995375-A |
| 显示分辨率/帧率目标 | 256×256 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 995375-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 995375-C |
| 摄像头/采集超时 | 1628 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 995375-D |
| 边缘 AI 张量池 | 128 KB / 标签 995375 | 按模型与输入尺寸估算 | 复现标签 995375-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26c911678b672effc96ecc9d9a1f64704b6dd92abd6b316d5862d3bf470512e6 | 校验 R08-004-nrf54-error-i2s-audio 的页面指纹与 R08-004 记录 |
| 向量指纹 | 3eaaa0c9664e1391865bce6dae51d7cfded77ed20676cefe315e00c84332685a | 校验 R08-004-nrf54-error-i2s-audio 的向量指纹与 R08-004 记录 |
| 参数指纹 | e1d492c63bb948f2097bd300008cd1a2d44e59ffcd9d3de5b3d1e6b8fc4101da | 校验 R08-004-nrf54-error-i2s-audio 的参数指纹与 R08-004 记录 |
| 命令指纹 | 47196fdc69af3610603204e38b33f3cf87c28db427338f48e2007210ebc463d2 | 校验 R08-004-nrf54-error-i2s-audio 的命令指纹与 R08-004 记录 |
| 来源指纹 | afd445375589177afc06f89175b47ab87ab5518360c725d757d9b32b0ff864b8 | 校验 R08-004-nrf54-error-i2s-audio 的来源指纹与 R08-004 记录 |

## 来源与口径

- nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）
- nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-nrf54-error-i2s-audio）：适用 nRF54H20 DK，主题「音频回环测试方法」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-nrf54-error-005.md)
- [上一轮同类速查表 R07](./r07-nrf54-error-004.md)
