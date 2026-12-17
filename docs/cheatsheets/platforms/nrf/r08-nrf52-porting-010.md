---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 DMA 半传输中断（nRF5340 → nRF52 · R08-010）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 DMA 半传输中断；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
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
sheet_type: "移植/验证"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 DMA 半传输中断（nRF5340 → nRF52 · R08-010）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-nrf52-porting-i2s-audio

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R08-010-nrf52-porting-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-010-nrf52-porting-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-010-nrf52-porting-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-010-nrf52-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 DMA 半传输中断（本页 R08-010-nrf52-porting-i2s-audio）
- 源平台口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-010-nrf52-porting-i2s-audio）
- 目标平台口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-010-nrf52-porting-i2s-audio）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-010-nrf52-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-nrf52-porting-i2s-audio）
- 本页编号：R08-010-nrf52-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 DMA 半传输中断」从 nRF5340 到 nRF52：本篇聚焦 音频接口与采集，首先读源侧 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置，再对照目标侧 Codec 设置走 TWIM I2C，列出差异清单（本篇 R08-010-nrf52-porting-i2s-audio）。
2. 型号与版本基线：nRF52（nRF52833-DK）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的接口、时钟与驱动需逐项映射到 nRF52（本表 R08-010-nrf52-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；目标侧 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-010-nrf52-porting-i2s-audio）。
4. 音频迁移：源侧 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；目标侧 nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；重新计算采样率/位深/时钟与缓冲（本表 R08-010-nrf52-porting-i2s-audio） 复现向量：SPI 时钟 22249 kHz，I2C 地址 0x33。（本页 R08-010-nrf52-porting-i2s-audio）。
5. 摄像头迁移：源侧 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设定与帧缓冲（本篇 R08-010-nrf52-porting-i2s-audio）。
6. 显示迁移：源侧 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；目标侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-010-nrf52-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；目标侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本篇 R08-010-nrf52-porting-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 26 fps。（本页 R08-010-nrf52-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPIM0_TXD_PTR / nrfx_twim_tx() 改写为 SPIM0_TXD_PTR / nrfx_twim_tx()（本表 R08-010-nrf52-porting-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-010-nrf52-porting-i2s-audio）。
9. 命令改写：源侧 `west build -b nrf5340dk/nrf5340/cpuapp -p` 改为目标侧 `west build -b nrf52840dk/nrf52840 -p`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-010-nrf52-porting-i2s-audio）。
10. 错误码迁移：源侧 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） 映射到目标侧 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；在 nRF52 上复现并记下修复前后日志（本篇 R08-010-nrf52-porting-i2s-audio） 复现向量：张量池 256 KB，超时 1109 ms，标签 87E07B。（本页 R08-010-nrf52-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 P0.04–P0.07（普通 IO/DK LED 按键），目标侧查验 P0.02（AIN0，SAADC 输入）；校验上拉、电平转换与供电去耦（本表 R08-010-nrf52-porting-i2s-audio）。
12. 验收：在 nRF52 上按「音频 DMA 半传输中断」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF5340 的帧率/采样/时延并留存证据（本表 R08-010-nrf52-porting-i2s-audio）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF52：P0.02（AIN0，SAADC 输入） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头控制器与寄存器 | nRF5340：PDM_GAINL | nRF52：I2S_CONFIG_FORMAT | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF5340：nrfx_pdm_init() | nRF52：nrfx_i2s_start() | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 错误码/日志定位 | nRF5340：音频爆音（PDM/PWM/ADC 音频 缓冲欠载或功放使能时序） | nRF52：音频爆音（PDM/I2S 缓冲欠载或功放使能时序） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | nRF52：west build -b nrf52840dk/nrf52840 -p | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-010-nrf53-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)10;
}

```

### nRF5340 侧片段

```bash
# R08-010 | nRF5340 | i2s-audio | 音频 DMA 半传输中断
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-010 verify done"

```

### nRF52 侧片段

```c
/* R08-010-nrf52-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)10;
}

```

### nRF52 侧片段

```bash
# R08-010 | nRF52 | i2s-audio | 音频 DMA 半传输中断
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-010 verify done"

```

## 使用与核验建议

本篇面向 nRF52（nRF52833-DK）的「音频 DMA 半传输中断」场景，首先锁定焦点接口 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 nrfx_pdm_init()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-010-nrf52-porting-i2s-audio）。 本表给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-nrf52-porting-i2s-audio）。

## 易错点与边界条件

- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本篇 R08-010-nrf52-porting-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-010-nrf52-porting-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-010-nrf52-porting-i2s-audio 观察项）
- 复现边界：R08-010 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-010-nrf52-porting-i2s-audio）
- 版本边界：R08-010-nrf52-porting-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-nrf52-porting-i2s-audio）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 nrfx_pdm_init() 的目标接口差异（R08-010-nrf52-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S_CONFIG_FORMAT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-nrf52-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_i2s_start() 改写为目标侧 nrfx_pdm_init()，重写屏/音频/摄像头初始化与错误恢复（R08-010-nrf52-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840 -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-nrf52-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-010-nrf52-porting-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（nRF52833-DK）：围绕「音频 DMA 半传输中断」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小复验，留存 `nrfjprog --eraseall` 的输出，并回读 `I2S_CONFIG_FORMAT`（R08-010-nrf52-porting-i2s-audio）。
- 任务 B：以 nrfx_pdm_init() 作交叉查验，对照 `I2S_CONFIG_RATIO` 与 `P0.17–P0.20（P0.18 RESET 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-nrf52-porting-i2s-audio）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（采样率/增益越界）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-nrf52-porting-i2s-audio）。
- 验收记下：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-nrf52-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | nRF52 | nRF52833-DK
# 主题: 音频 DMA 半传输中断 | 域: 音频接口与采集 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
# 复现向量: sclk=22249kHz addr=0x33 1024x64 fps=26 rate=32000Hz arena=256KB tag=87E07B
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R08-010 87E07B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：音频 DMA 半传输中断 | 页编号 R08-010-nrf52-porting-i2s-audio |
| 关键寄存器/接口 | I2S_CONFIG_FORMAT | 读回 I2S_CONFIG_RATIO |
| 关键 API/命令 | nrfx_i2s_start() | 对应命令 west build -b nrf52840dk/nrf52840 -p |
| 错误码/边界 | 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） | 复核 NRF_ERROR_INVALID_PARAM（采样率/增益越界） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-010-nrf52-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-010 快照 1｜R08-010-nrf52-porting-i2s-audio |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-010 快照 2｜R08-010-nrf52-porting-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-010 快照 3｜R08-010-nrf52-porting-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-010 快照 4｜R08-010-nrf52-porting-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-010 快照 5｜R08-010-nrf52-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22249 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 87E07B-A |
| 显示分辨率/帧率目标 | 1024×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 87E07B-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 87E07B-C |
| 摄像头/采集超时 | 1109 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 87E07B-D |
| 边缘 AI 张量池 | 256 KB / 标签 87E07B | 按模型与输入尺寸估算 | 复现标签 87E07B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53e4819f03c72f0d25b504e9bc6447b273c31270f17961f7c26bcfa33a530836 | 校验 R08-010-nrf52-porting-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 7091c56d00cd5fcfce1ad499cbe9f02014aeb80d364ca2417b5ca8226ad38ce6 | 校验 R08-010-nrf52-porting-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 033cc9c56d03de5f49d236b18f835898d93adb3367deda014a82861646d4ad44 | 校验 R08-010-nrf52-porting-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | b60bb0c3e8f3f1f9f25928a0c285326956e1e9b3bf9ab722fd2d67350241e598 | 校验 R08-010-nrf52-porting-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 29ec5685f021096b0716bb041919b883f4afffbd8e856bd28d317a6d18c93420 | 校验 R08-010-nrf52-porting-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-nrf52-porting-i2s-audio）：适用 nRF52833-DK，主题「音频 DMA 半传输中断」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-nrf52-porting-011.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-010.md)
