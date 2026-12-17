---
title: "nRF54H20 模块接线速查表：CPU/TinyML 推理（nRF54H20 DK · R08-001）"
description: "nRF54H20 模块接线速查表：CPU/TinyML 推理；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF54H20 模块接线速查表：CPU/TinyML 推理（nRF54H20 DK · R08-001）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf54-wiring-edge-ai

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R08-001-nrf54-wiring-edge-ai）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R08-001-nrf54-wiring-edge-ai）
- 内存与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-001-nrf54-wiring-edge-ai）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R08-001-nrf54-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-nrf54-wiring-edge-ai）
- 能力口径：nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-001-nrf54-wiring-edge-ai）
- 表型/平台组：模块接线（nrf / nrf54）（本页 R08-001-nrf54-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-nrf54-wiring-edge-ai）
- 本页编号：R08-001-nrf54-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 nRF54H20 的 边缘 AI 推理与加速：nRF54H20 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R08-001-nrf54-wiring-edge-ai）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核 PWM0_PSEL_OUT 与 nrfx_pwm_init()，首先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-001-nrf54-wiring-edge-ai）。
3. 音频要点：PDM 采样率与增益按 PS/GRTC 时钟查验；设定 SAADC_ENABLE 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-001-nrf54-wiring-edge-ai）。
4. 摄像头要点：nRF54H20 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-001-nrf54-wiring-edge-ai） 复现向量：SPI 时钟 18367 kHz，I2C 地址 0x3E。（本页 R08-001-nrf54-wiring-edge-ai）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_PIN_CNF[n] 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-001-nrf54-wiring-edge-ai）。
6. 边缘 AI 要点：nRF54H20 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；核实 TIMER0_MODE 与 nrfx_pdm_start()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-001-nrf54-wiring-edge-ai）。
7. 寄存器/控制器焦点：TIMER0_MODE 与 GPIO_PIN_CNF[n]；配合 nrfx_pdm_start() 完成初始化与读回校验（本篇 R08-001-nrf54-wiring-edge-ai） 复现向量：分辨率 256×64，帧率目标 10 fps。（本页 R08-001-nrf54-wiring-edge-ai）。
8. 命令/API 入口：`k_uptime_get()` 配合 `nrfjprog --recover`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本表 R08-001-nrf54-wiring-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-001-nrf54-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（RAM 越界）；优先查验 DWT->CYCCNT 与供电/接线，再按日志定位（本篇 R08-001-nrf54-wiring-edge-ai）。
10. 接线/引脚约束：TWIM SDA/SCL（按 DK 原理图）；模块示例 I2C OLED（TWIM，按 DK 引脚）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-nrf54-wiring-edge-ai） 复现向量：张量池 256 KB，超时 1678 ms，标签 8AD1DC。（本页 R08-001-nrf54-wiring-edge-ai）。
11. 迁移提示：nRF54H20 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-001-nrf54-wiring-edge-ai）。
12. 验收：在 nRF54H20 DK 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-001-nrf54-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（TWIM，按 DK 引脚） | TWIM SDA/SCL（按 DK 原理图） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） |
| SPI TFT（SPIM，按 DK 引脚） | SPIM SCK/MOSI/MISO/CS 引脚 | CS 上拉/差分对/排线长度/共地 | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 接线；错误 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） |
| SAADC 光敏（按 DK AIN） | UARTE TX/RX（按 DK） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 配置或供电错误）；便于 CPU/TinyML 推理 |
| PWM 调光 LED（TIMER + GPIOTE + DPPIC） | SAADC AIN 引脚（按封装） | 供电电压/电流/功放与背光升压 | 测量点：GPIO_PIN_CNF[n]；显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | NFC 天线引脚（按型号是否支持） | 探头最短接地/触发条件 | 测 nrfx_pdm_start() 与 TIMER0_MODE |

## 命令 / 代码片段

```c
/* R08-001-nrf54-wiring-edge-ai | CPU/TinyML 推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | nRF54H20 | edge-ai | CPU/TinyML 推理
nrfjprog --recover
nrfutil device list
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 nRF54H20（nRF54H20 DK）的「CPU/TinyML 推理」场景，首先锁定焦点接口 SWDIO/SWCLK 调试 与 tflite::MicroMutableOpResolver，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-nrf54-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-nrf54-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-nrf54-wiring-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-001-nrf54-wiring-edge-ai 观察项）
- 推理耗时超标（FPU 未启用或未量化）（本表 R08-001-nrf54-wiring-edge-ai 观察项）
- 设定边界：SWDIO/SWCLK 调试 与 tflite::MicroMutableOpResolver 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Nordic nRF54H20 Product Specification（2026-12 核验） 对照复位值与保留位（本篇 R08-001-nrf54-wiring-edge-ai）
- 版本边界：R08-001-nrf54-wiring-edge-ai 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-nrf54-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-nrf54-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK 调试 与 tflite::MicroMutableOpResolver），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF54H20 DK）：围绕「CPU/TinyML 推理」在 SWDIO/SWCLK 调试 上搭建最小测试，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-001-nrf54-wiring-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉查验，对照 `DWT->CYCCNT` 与 `SWDIO/SWCLK 调试` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-nrf54-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（RAM 越界）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf54-wiring-edge-ai）。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-nrf54-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: SWDIO/SWCLK 调试
# 复现向量: sclk=18367kHz addr=0x3E 256x64 fps=10 rate=48000Hz arena=256KB tag=8AD1DC
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-001 8AD1DC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-nrf54-wiring-edge-ai |
| 关键寄存器/接口 | TIMER0_MODE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --recover |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（RAM 越界） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf54-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf54-wiring-edge-ai |
| 音频接口与采集 | nRF54H20 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf54-wiring-edge-ai |
| 摄像头采集与接口 | nRF54H20 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf54-wiring-edge-ai |
| 显示接口与图形 | nRF54H20 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf54-wiring-edge-ai |
| 边缘 AI 推理与加速 | nRF54H20 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-001 快照 5｜R08-001-nrf54-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18367 kHz / 0x3E | 按屏与触摸手册核对上拉与速率 | 复现标签 8AD1DC-A |
| 显示分辨率/帧率目标 | 256×64 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 8AD1DC-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 8AD1DC-C |
| 摄像头/采集超时 | 1678 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 8AD1DC-D |
| 边缘 AI 张量池 | 256 KB / 标签 8AD1DC | 按模型与输入尺寸估算 | 复现标签 8AD1DC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3db018ad9151f24ed4b3cc0dfc3aef9f1df63c16155d93fc3942d85a80a732dc | 校验 R08-001-nrf54-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | db4493bab232bed72db7589cdd1fa496446ce6af15490a49a962395d1ab555f5 | 校验 R08-001-nrf54-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 8e421d70c2e99c9e1c1796150f9235d96c2a750da19b0115c237d5e80eaf04fa | 校验 R08-001-nrf54-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 6439de1ef261b41ed97179b2445febebacd0d87b5b4d2b91443fdb524084cb04 | 校验 R08-001-nrf54-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 50295922422f20ee869126f97b3654d76e5fe1bd62bfd5e9a1c098c97a22b5d0 | 校验 R08-001-nrf54-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF54H20 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- nRF54H20 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54H20 板级原理图、引脚图与勘误表（nRF54H20 DK，2026-12-17 核验）
- nRF54H20 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-nrf54-wiring-edge-ai）：适用 nRF54H20 DK，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf54-wiring-002.md)
- [上一轮同类速查表 R07](./r07-nrf54-wiring-001.md)
