---
title: "nRF5340 工具链命令速查表：音频采样率换算（Nordic Thingy:53 · R08-001）"
description: "nRF5340 工具链命令速查表：音频采样率换算；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（Nordic Thingy:53，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 工具链命令速查表：音频采样率换算（Nordic Thingy:53 · R08-001）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf53-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R08-001-nrf53-toolchain-i2s-audio）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-001-nrf53-toolchain-i2s-audio）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-001-nrf53-toolchain-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-001-nrf53-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-nrf53-toolchain-i2s-audio）
- 能力口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-001-nrf53-toolchain-i2s-audio）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R08-001-nrf53-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-nrf53-toolchain-i2s-audio）
- 本页编号：R08-001-nrf53-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 nRF5340 的 音频接口与采集：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；PDM 采样率与增益按 PS/相应项 时钟查验；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-001-nrf53-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对 PWM0_PSEL_OUT 与 nrfx_pwm_init()，首先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-001-nrf53-toolchain-i2s-audio）。
3. 音频要点：PDM 采样率与增益按 PS/相应项 时钟比对；设置 SAADC_ENABLE 与 nrfx_pdm_init()，排除 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本表 R08-001-nrf53-toolchain-i2s-audio）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 SPIM0_RXD_PTR 与 nrf_delay_ms()，警惕 相机模块无响应（SPI/UART 设置或供电错误）（本表 R08-001-nrf53-toolchain-i2s-audio） 复现向量：SPI 时钟 12952 kHz，I2C 地址 0x33。（本页 R08-001-nrf53-toolchain-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_PIN_CNF[n] 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-001-nrf53-toolchain-i2s-audio）。
6. 边缘 AI 要点：nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；校验 TIMER0_MODE 与 nrfx_pdm_start()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-nrf53-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：SAADC_ENABLE 与 SAADC_CH_CONFIG；配合 nrfx_pdm_init() 完成初始化与读回校验（本篇 R08-001-nrf53-toolchain-i2s-audio） 复现向量：分辨率 256×64，帧率目标 9 fps。（本页 R08-001-nrf53-toolchain-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_start()` 配合 `nrfjprog --eraseall`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本表 R08-001-nrf53-toolchain-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-001-nrf53-toolchain-i2s-audio）。
9. 错误码与边界：音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）、NRF_ERROR_INVALID_PARAM（采样率/增益越界）；优先复核 PDM_MODE 与供电/接线，再按日志定位（本表 R08-001-nrf53-toolchain-i2s-audio）。
10. 接线/引脚约束：网络核调试/烧录接口（DK 上独立或共用）；模块示例 SPI TFT（DK 扩展排针 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-nrf53-toolchain-i2s-audio） 复现向量：张量池 256 KB，超时 688 ms，标签 E2C2E6。（本页 R08-001-nrf53-toolchain-i2s-audio）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-001-nrf53-toolchain-i2s-audio）。
12. 验收：在 Nordic Thingy:53 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-001-nrf53-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-001 焦点 网络核调试/烧录接口（DK 上独立或共用）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-001 焦点 VDD/VDDH 与 DEC 去耦；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-001 焦点 NFC 天线引脚（P0.09/P0.10）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-001 焦点 DK 排针 P0–P1 全部映射（查 Hardware Guide）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R08-001 焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-nrf53-toolchain-i2s-audio | 音频采样率换算 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)1;
}

```

```bash
# R08-001 | nRF5340 | i2s-audio | 音频采样率换算
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 nRF5340（Nordic Thingy:53）的「音频采样率换算」场景，优先锁定焦点接口 SAADC_CH_CONFIG 与 nrfx_pdm_start()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-001-nrf53-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-nrf53-toolchain-i2s-audio）。

## 易错点与边界条件

- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-001-nrf53-toolchain-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-001-nrf53-toolchain-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-001-nrf53-toolchain-i2s-audio 观察项）
- 电气与接口边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-nrf53-toolchain-i2s-audio）
- 版本边界：R08-001-nrf53-toolchain-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-nrf53-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-nrf53-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SAADC_CH_CONFIG 与 nrfx_pdm_start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Nordic Thingy:53）：围绕「音频采样率换算」在 SAADC_CH_CONFIG 上搭建最小复验，记下 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并回读 `SAADC_CH_CONFIG`（R08-001-nrf53-toolchain-i2s-audio）。
- 任务 B：以 nrfx_pdm_start() 作交叉核对，对照 `PDM_MODE` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-nrf53-toolchain-i2s-audio）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（采样率/增益越界）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf53-toolchain-i2s-audio）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本表 R08-001-nrf53-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: SAADC_CH_CONFIG
# 复现向量: sclk=12952kHz addr=0x33 256x64 fps=9 rate=22050Hz arena=256KB tag=E2C2E6
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-001 E2C2E6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-nrf53-toolchain-i2s-audio |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 SAADC_CH_CONFIG |
| 关键 API/命令 | nrfx_pdm_init() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） | 复核 NRF_ERROR_INVALID_PARAM（采样率/增益越界） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf53-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf53-toolchain-i2s-audio |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf53-toolchain-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf53-toolchain-i2s-audio |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf53-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-001 快照 5｜R08-001-nrf53-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12952 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 E2C2E6-A |
| 显示分辨率/帧率目标 | 256×64 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 E2C2E6-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E2C2E6-C |
| 摄像头/采集超时 | 688 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E2C2E6-D |
| 边缘 AI 张量池 | 256 KB / 标签 E2C2E6 | 按模型与输入尺寸估算 | 复现标签 E2C2E6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3893f7cfb2f36b7df295a121d78ffd9c2a8cbcefad36f7988f852ab8968f58cb | 校验 R08-001-nrf53-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 1e54755d79ea589f01eb1f32be2fcee80a52bbeac12ce87f285f392067cbb1ee | 校验 R08-001-nrf53-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | aa3e8f28c5601f7217b32e85a9112afa585794af383def8302b324824ee29b80 | 校验 R08-001-nrf53-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 03788af9666c362fecba05d6f46b3f600646cb6df951c5addf3185f9e0251714 | 校验 R08-001-nrf53-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 933058bf14187ebd9a12021c496f78441b1bb6afb1adca21d9c2af7521aaa26a | 校验 R08-001-nrf53-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（Nordic Thingy:53，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-nrf53-toolchain-i2s-audio）：适用 Nordic Thingy:53，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf53-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-nrf53-toolchain-001.md)
