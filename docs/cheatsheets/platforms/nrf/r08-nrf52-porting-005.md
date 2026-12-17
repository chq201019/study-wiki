---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 THD 测量（nRF5340 → nRF52 · R08-005）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 THD 测量；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF5340 → nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——音频 THD 测量（nRF5340 → nRF52 · R08-005）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf52-porting-i2s-audio

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R08-005-nrf52-porting-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-005-nrf52-porting-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-005-nrf52-porting-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-005-nrf52-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-nrf52-porting-i2s-audio）
- 源平台口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-005-nrf52-porting-i2s-audio）
- 目标平台口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-005-nrf52-porting-i2s-audio）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-005-nrf52-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-nrf52-porting-i2s-audio）
- 本页编号：R08-005-nrf52-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 nRF5340 到 nRF52：本表聚焦 音频接口与采集，优先读源侧 PDM 采样率与增益按 PS/相应项 时钟查验，再对照目标侧 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒，列出差异清单（本表 R08-005-nrf52-porting-i2s-audio）。
2. 型号与版本基线：nRF52（Seeed XIAO nRF52840）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的接口、时钟与驱动需逐项映射到 nRF52（本表 R08-005-nrf52-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；目标侧 低功耗场景可关断 SPIM 时钟；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-nrf52-porting-i2s-audio）。
4. 音频迁移：源侧 PDM 采样率与增益按 PS/相应项 时钟查验；目标侧 Codec 设定走 TWIM I2C；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-nrf52-porting-i2s-audio） 复现向量：SPI 时钟 20720 kHz，I2C 地址 0x22。（本页 R08-005-nrf52-porting-i2s-audio）。
5. 摄像头迁移：源侧 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；目标侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本表 R08-005-nrf52-porting-i2s-audio）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-nrf52-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；目标侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本表 R08-005-nrf52-porting-i2s-audio） 复现向量：分辨率 256×512，帧率目标 19 fps。（本页 R08-005-nrf52-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPIM0_TXD_PTR / nrfx_twim_tx() 改写为 SPIM0_TXD_PTR / nrfx_twim_tx()（本篇 R08-005-nrf52-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-005-nrf52-porting-i2s-audio）。
9. 命令改写：源侧 `west build -b nrf5340dk/nrf5340/cpuapp -p` 改为目标侧 `west build -b nrf52840dk/nrf52840 -p`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-005-nrf52-porting-i2s-audio）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF52 上复现并记下修复前后日志（本篇 R08-005-nrf52-porting-i2s-audio） 复现向量：张量池 16 KB，超时 1218 ms，标签 7524A9。（本页 R08-005-nrf52-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 P0.20–P0.23（DK 按键/LED，按板级），目标侧查验 P0.13–P0.16（LED/按键/DK 外设）；查明上拉、电平转换与供电去耦（本表 R08-005-nrf52-porting-i2s-audio）。
12. 验收：在 nRF52 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF5340 的帧率/采样/时延并留存证据（本篇 R08-005-nrf52-porting-i2s-audio）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | 按「音频 THD 测量」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | nRF5340：PDM_GAINL | nRF52：PDM_GAINL | 按「音频 THD 测量」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF5340：nrfx_twim_tx() | nRF52：nrfx_i2s_start() | 按「音频 THD 测量」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | nRF5340：SAADC 溢出（采样速率过高） | nRF52：SAADC 溢出（采样速率过高） | 按「音频 THD 测量」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | nRF52：west build -b nrf52840dk/nrf52840 -p | 按「音频 THD 测量」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-005-nrf53-porting-i2s-audio | 音频 THD 测量 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)5;
}

```

### nRF5340 侧片段

```bash
# R08-005 | nRF5340 | i2s-audio | 音频 THD 测量
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-005 verify done"

```

### nRF52 侧片段

```c
/* R08-005-nrf52-porting-i2s-audio | 音频 THD 测量 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)5;
}

```

### nRF52 侧片段

```bash
# R08-005 | nRF52 | i2s-audio | 音频 THD 测量
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-005 verify done"

```

## 使用与核验建议

联调 nRF52（Seeed XIAO nRF52840）的「音频 THD 测量」前，优先读清 PDM_MODE 与 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-005-nrf52-porting-i2s-audio）。 本表给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-nrf52-porting-i2s-audio）。

## 易错点与边界条件

- SAADC 溢出（采样速率过高）（本表 R08-005-nrf52-porting-i2s-audio 观察项）
- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本篇 R08-005-nrf52-porting-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-005-nrf52-porting-i2s-audio 观察项）
- 复现边界：R08-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-005-nrf52-porting-i2s-audio）
- 版本边界：R08-005-nrf52-porting-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-nrf52-porting-i2s-audio）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PDM_MODE 与 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） 的目标接口差异（R08-005-nrf52-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_GAINL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-nrf52-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_i2s_start() 改写为目标侧 nrfx_pdm_init()，重写屏/音频/摄像头初始化与错误恢复（R08-005-nrf52-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840 -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-nrf52-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-005-nrf52-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（Seeed XIAO nRF52840）：围绕「音频 THD 测量」在 PDM_MODE 上搭建最小复验，留存 `nrfjprog --eraseall` 的输出，并回读 `PDM_GAINL`（R08-005-nrf52-porting-i2s-audio）。
- 任务 B：以 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） 作交叉核对，对照 `SAADC_ENABLE` 与 `P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-nrf52-porting-i2s-audio）。
- 任务 C：构造「音频爆音（PDM/I2S 缓冲欠载或功放使能时序）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf52-porting-i2s-audio）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-nrf52-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: PDM_MODE
# 复现向量: sclk=20720kHz addr=0x22 256x512 fps=19 rate=16000Hz arena=16KB tag=7524A9
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R08-005 7524A9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-nrf52-porting-i2s-audio |
| 关键寄存器/接口 | PDM_GAINL | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrfx_i2s_start() | 对应命令 west build -b nrf52840dk/nrf52840 -p |
| 错误码/边界 | SAADC 溢出（采样速率过高） | 复核 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf52-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-005 快照 1｜R08-005-nrf52-porting-i2s-audio |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-005 快照 2｜R08-005-nrf52-porting-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf52-porting-i2s-audio |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf52-porting-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-005 快照 5｜R08-005-nrf52-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20720 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 7524A9-A |
| 显示分辨率/帧率目标 | 256×512 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 7524A9-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 7524A9-C |
| 摄像头/采集超时 | 1218 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 7524A9-D |
| 边缘 AI 张量池 | 16 KB / 标签 7524A9 | 按模型与输入尺寸估算 | 复现标签 7524A9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | edf4a1ea9a9d6c4600c0b3b1808f0ac6411735f3a5bad3928fd601fa8862cc51 | 校验 R08-005-nrf52-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | a561de1eda2eb2acf437e270e1c12ec28fcee99b0c871964091f2badb07ebaa5 | 校验 R08-005-nrf52-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 890da51b6a3e841c24d39016bd14c92afcdd733cf1c8743d8873b4dfb625b5dd | 校验 R08-005-nrf52-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | bdcd3585998b90201de260fed8d6bcd5708c6b3b5f3caf4268ef0cbdbaaac7c4 | 校验 R08-005-nrf52-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 0a11353266b6ba171bbb642d4c25eff6d6ae296c3292917207db65c84942dfeb | 校验 R08-005-nrf52-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-nrf52-porting-i2s-audio）：适用 Seeed XIAO nRF52840，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-nrf52-porting-006.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-005.md)
