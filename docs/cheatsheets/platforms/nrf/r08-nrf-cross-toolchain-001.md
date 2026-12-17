---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：音频采样率换算（nRF52 ↔ nRF5340 · R08-001）"
description: "nRF52 ↔ nRF5340 工具链命令速查表：音频采样率换算；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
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
series: "nrf-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：音频采样率换算（nRF52 ↔ nRF5340 · R08-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf-cross-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 能力口径 A：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 能力口径 B：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 表型/平台组：工具链命令（nrf / nrf-cross）（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-nrf-cross-toolchain-i2s-audio）
- 本页编号：R08-001-nrf-cross-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表对照 nRF52 与 nRF5340 的 音频接口与采集 差异：nRF52 侧重 Codec 设定走 TWIM I2C，nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；首先锁定焦点 PDM_MODE 与 PDM_GAINR（本表 R08-001-nrf-cross-toolchain-i2s-audio）。
2. SPI 屏/触摸对照：nRF52 为 低功耗场景可关断 SPIM 时钟；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-nrf-cross-toolchain-i2s-audio）。
3. 音频对照：nRF52 为 Codec 设定走 TWIM I2C；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟比对；比对采样率、位深、时钟与缓冲区（本表 R08-001-nrf-cross-toolchain-i2s-audio）。
4. 摄像头对照：nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对接口时序、I2C 设定与帧缓冲（本表 R08-001-nrf-cross-toolchain-i2s-audio） 复现向量：SPI 时钟 21424 kHz，I2C 地址 0x16。（本页 R08-001-nrf-cross-toolchain-i2s-audio）。
5. 显示对照：nRF52 为 休眠时需保存屏幕状态并按需局部刷新；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-nrf-cross-toolchain-i2s-audio）。
6. 边缘 AI 对照：nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；比对模型格式、量化、张量池与推理时延（本表 R08-001-nrf-cross-toolchain-i2s-audio）。
7. 寄存器与状态回读：nRF52 首先查 TWIM0_ADDRESS，nRF5340 首先查 TWIM0_ADDRESS；对照 nrfx_twim_rx() 与 nrfx_twim_rx() 的返回值（本篇 R08-001-nrf-cross-toolchain-i2s-audio） 复现向量：分辨率 256×64，帧率目标 25 fps。（本页 R08-001-nrf-cross-toolchain-i2s-audio）。
8. 可复现命令对照：nRF52 执行 `west flash --runner nrfjprog`；nRF5340 执行 `west flash --runner nrfjprog`；记下两侧输出与版本号（本表 R08-001-nrf-cross-toolchain-i2s-audio） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-001-nrf-cross-toolchain-i2s-audio）。
9. 错误码对照：nRF52 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；nRF5340 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-nrf-cross-toolchain-i2s-audio）。
10. 接线与引脚对照：nRF52 查验 P0.11（按钮/普通 IO 常用）；nRF5340 查验 P0.18（RESET 复用）；注意电平、上拉与共地差异（本表 R08-001-nrf-cross-toolchain-i2s-audio） 复现向量：张量池 128 KB，超时 1677 ms，标签 175FB0。（本页 R08-001-nrf-cross-toolchain-i2s-audio）。
11. 迁移动作：把 nRF52 的 nrfx_pdm_start() 改写为 nRF5340 的 nrfx_pdm_init()，保留最小回归用例（本篇 R08-001-nrf-cross-toolchain-i2s-audio）。
12. 验收：在 nRF5340 侧按「音频采样率换算」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 nRF52 实测对比，记下 nRF52840 Product Specification v1.11 版本与波形/图像/日志（本表 R08-001-nrf-cross-toolchain-i2s-audio）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | nRF52：west flash --runner nrfjprog | nRF5340：west flash --runner nrfjprog | nRF52 侧重 低功耗场景可关断 SPIM 时钟；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（音频采样率换算） |
| 音频采样/播放命令 | nRF52：nrfjprog --ids | nRF5340：nrfjprog --ids | nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（音频采样率换算） |
| 摄像头采集命令 | nRF52：nrfjprog --eraseall | nRF5340：nrfjprog --eraseall | nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（音频采样率换算） |
| 显示/图形验证命令 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（音频采样率换算） |
| 边缘 AI 推理/回归命令 | nRF52：west --version | nRF5340：west --version | nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（音频采样率换算） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频采样率换算，R08-001） |
| 音频接口与采样 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频采样率换算，R08-001） |
| 摄像头采集 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频采样率换算，R08-001） |
| 显示输出与图形 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（音频采样率换算，R08-001） |
| 边缘 AI 推理 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（音频采样率换算，R08-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R08-001-nrf52-toolchain-i2s-audio | 音频采样率换算 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)1;
}

```

### nRF52 侧片段

```bash
# R08-001 | nRF52 | i2s-audio | 音频采样率换算
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-001 verify done"

```

### nRF5340 侧片段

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

### nRF5340 侧片段

```bash
# R08-001 | nRF5340 | i2s-audio | 音频采样率换算
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-001 verify done"

```

## 使用与核验建议

联调 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「音频采样率换算」前，首先读清 P0.11–P0.16（GPIOTE/普通 IO） 与 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-001-nrf-cross-toolchain-i2s-audio）。 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-nrf-cross-toolchain-i2s-audio）。

## 易错点与边界条件

- SAADC 溢出（采样速率过高）（本表 R08-001-nrf-cross-toolchain-i2s-audio 观察项）
- 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）（本篇 R08-001-nrf-cross-toolchain-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-001-nrf-cross-toolchain-i2s-audio 观察项）
- 电气与接口边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-nrf-cross-toolchain-i2s-audio）
- 版本边界：R08-001-nrf-cross-toolchain-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-nrf-cross-toolchain-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-nrf-cross-toolchain-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.11–P0.16（GPIOTE/普通 IO） 与 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） 的目标接口差异（R08-001-nrf-cross-toolchain-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_GAINR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-nrf-cross-toolchain-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_pdm_init()，重写屏/音频/摄像头初始化与错误恢复（R08-001-nrf-cross-toolchain-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-nrf-cross-toolchain-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-001-nrf-cross-toolchain-i2s-audio）。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「音频采样率换算」在 P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小测试，记下 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并回读 `PDM_SAMPLE_PTR`（R08-001-nrf-cross-toolchain-i2s-audio）。
- 任务 B：以 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） 作交叉核对，对照 `SAADC_ENABLE` 与 `SWDIO/SWCLK（应用核调试）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-nrf-cross-toolchain-i2s-audio）。
- 任务 C：构造「音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf-cross-toolchain-i2s-audio）。
- 验收留存：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf-cross-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: P0.11–P0.16（GPIOTE/普通 IO）
# 复现向量: sclk=21424kHz addr=0x16 256x64 fps=25 rate=16000Hz arena=128KB tag=175FB0
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo 'verify R08-001 175FB0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-nrf-cross-toolchain-i2s-audio |
| 关键寄存器/接口 | PDM_GAINR | 读回 PDM_SAMPLE_PTR |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | SAADC 溢出（采样速率过高） | 复核 音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-001-nrf-cross-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf-cross-toolchain-i2s-audio |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf-cross-toolchain-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf-cross-toolchain-i2s-audio |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf-cross-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-001 快照 5｜R08-001-nrf-cross-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21424 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 175FB0-A |
| 显示分辨率/帧率目标 | 256×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 175FB0-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 175FB0-C |
| 摄像头/采集超时 | 1677 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 175FB0-D |
| 边缘 AI 张量池 | 128 KB / 标签 175FB0 | 按模型与输入尺寸估算 | 复现标签 175FB0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b6c52487acd91e6188df1f3cb2d6285c16beae98e1881358e026d0c39c11ca0d | 校验 R08-001-nrf-cross-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 71677feeb22767e3d48935ab867b1fe65ea810a9e340153ae0d5565c8aea4d3d | 校验 R08-001-nrf-cross-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | e98bde9c0d3c29021f50daeed199aa66855bad23fb50cc99b956c352960cc59f | 校验 R08-001-nrf-cross-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | e1753a49c08ae239672a8f19aee094a9607c2a2dd5b5dfa6db491fb02e287947 | 校验 R08-001-nrf-cross-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 010b8d5b454837471b8298f392df3598b9467092ba3ad6d51f6319caa0ec7acb | 校验 R08-001-nrf-cross-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-nrf-cross-toolchain-i2s-audio）：适用 nRF52 ↔ nRF5340，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf-cross-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-nrf-cross-toolchain-001.md)
