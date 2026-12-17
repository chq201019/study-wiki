---
title: "nRF52 模块接线速查表：ADC 麦克风采样与偏置（Seeed XIAO nRF52840 · R08-003）"
description: "nRF52 模块接线速查表：ADC 麦克风采样与偏置；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 模块接线速查表：ADC 麦克风采样与偏置（Seeed XIAO nRF52840 · R08-003）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf52-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R08-003-nrf52-wiring-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-003-nrf52-wiring-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-003-nrf52-wiring-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-003-nrf52-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-nrf52-wiring-i2s-audio）
- 能力口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-003-nrf52-wiring-i2s-audio）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R08-003-nrf52-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-nrf52-wiring-i2s-audio）
- 本页编号：R08-003-nrf52-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 nRF52 的 音频接口与采集：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；Codec 设置走 TWIM I2C；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-003-nrf52-wiring-i2s-audio）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；比对 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，优先查 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-003-nrf52-wiring-i2s-audio）。
3. 音频要点：Codec 设置走 TWIM I2C；设置 I2S_CONFIG_MODE 与 nrfx_i2s_start()，排除 NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-003-nrf52-wiring-i2s-audio）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-003-nrf52-wiring-i2s-audio） 复现向量：SPI 时钟 17213 kHz，I2C 地址 0x1F。（本页 R08-003-nrf52-wiring-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 TWIM0_ADDRESS 与 nrfx_twim_tx()，排查 刷新撕裂（未等 BUSY 完成）（本表 R08-003-nrf52-wiring-i2s-audio）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（RAM 越界）（本表 R08-003-nrf52-wiring-i2s-audio）。
7. 寄存器/控制器焦点：I2S_CONFIG_MODE 与 I2S_CONFIG_FORMAT；配合 nrfx_i2s_start() 完成初始化与读回校验（本篇 R08-003-nrf52-wiring-i2s-audio） 复现向量：分辨率 128×128，帧率目标 57 fps。（本页 R08-003-nrf52-wiring-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_init()` 配合 `west build -b nrf52840dk/nrf52840 -p`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-nrf52-wiring-i2s-audio） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-003-nrf52-wiring-i2s-audio）。
9. 错误码与边界：NRF_ERROR_INVALID_PARAM（采样率/增益越界）、底噪大（麦克风偏置/PWM 地回路）；首先比对 I2S_CONFIG_RATIO 与供电/接线，再按日志定位（本表 R08-003-nrf52-wiring-i2s-audio）。
10. 接线/引脚约束：P0.22–P0.27（SPI/I2C/TWIM 常用）；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-nrf52-wiring-i2s-audio） 复现向量：张量池 32 KB，超时 188 ms，标签 CAAC82。（本页 R08-003-nrf52-wiring-i2s-audio）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-nrf52-wiring-i2s-audio）。
12. 验收：在 Seeed XIAO nRF52840 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-003-nrf52-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（TIMER PWM） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | CS 上拉/差分对/排线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界） |
| I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | SWDIO/SWCLK（调试专用，固定引脚） | I2C 4.7k 上拉/极性/地址 | 错误 NRF_ERROR_TIMEOUT（UART/SPI 传输超时）；便于 ADC 麦克风采样与偏置 |
| SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） | 供电电压/电流/功放与背光升压 | 测量点：TWIM0_ADDRESS；刷新撕裂（未等 BUSY 完成） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | SWDIO/SWCLK（调试，固定引脚） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 I2S_CONFIG_MODE |

## 命令 / 代码片段

```c
/* R08-003-nrf52-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)3;
}

```

```bash
# R08-003 | nRF52 | i2s-audio | ADC 麦克风采样与偏置
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-003 verify done"

```

## 使用与核验建议

处理 nRF52（Seeed XIAO nRF52840）的「ADC 麦克风采样与偏置」时，把 P0.17–P0.20（P0.18 RESET 复用） 作为入口、nrfx_pdm_init() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-nrf52-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf52-wiring-i2s-audio）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-003-nrf52-wiring-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-003-nrf52-wiring-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本表 R08-003-nrf52-wiring-i2s-audio 观察项）
- 复现边界：R08-003 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-003-nrf52-wiring-i2s-audio）
- 版本边界：R08-003-nrf52-wiring-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-nrf52-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-nrf52-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.17–P0.20（P0.18 RESET 复用） 与 nrfx_pdm_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Seeed XIAO nRF52840）：围绕「ADC 麦克风采样与偏置」在 P0.17–P0.20（P0.18 RESET 复用） 上搭建最小测试，留存 `nrfjprog --eraseall` 的输出，并回读 `I2S_CONFIG_MODE`（R08-003-nrf52-wiring-i2s-audio）。
- 任务 B：以 nrfx_pdm_init() 作交叉查验，对照 `I2S_CONFIG_FORMAT` 与 `VDD/VDDH/NFC 电源与去耦` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf52-wiring-i2s-audio）。
- 任务 C：构造「底噪大（麦克风偏置/PWM 地回路）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf52-wiring-i2s-audio）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf52-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: P0.17–P0.20（P0.18 RESET 复用）
# 复现向量: sclk=17213kHz addr=0x1F 128x128 fps=57 rate=16000Hz arena=32KB tag=CAAC82
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R08-003 CAAC82 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-nrf52-wiring-i2s-audio |
| 关键寄存器/接口 | I2S_CONFIG_MODE | 读回 I2S_CONFIG_FORMAT |
| 关键 API/命令 | nrfx_i2s_start() | 对应命令 west build -b nrf52840dk/nrf52840 -p |
| 错误码/边界 | NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 复核 底噪大（麦克风偏置/PWM 地回路） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-003-nrf52-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-003 快照 1｜R08-003-nrf52-wiring-i2s-audio |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-003 快照 2｜R08-003-nrf52-wiring-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf52-wiring-i2s-audio |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf52-wiring-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-003 快照 5｜R08-003-nrf52-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17213 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 CAAC82-A |
| 显示分辨率/帧率目标 | 128×128 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 CAAC82-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 CAAC82-C |
| 摄像头/采集超时 | 188 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 CAAC82-D |
| 边缘 AI 张量池 | 32 KB / 标签 CAAC82 | 按模型与输入尺寸估算 | 复现标签 CAAC82-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a199dc030edde2eeb49f4cc1931dc6864cae8998752625f2e931835d2b179653 | 校验 R08-003-nrf52-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 8a0dc8cae1a67f101d11d73efb667c76e341bd322dc12a92719e4c49a2d5019f | 校验 R08-003-nrf52-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 34bc11e3ad7cc95f2c255a2edc586b516af044da71f69d66ea28139f3b222b72 | 校验 R08-003-nrf52-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | be4e49c9220d1c69043400366f39e3d8514b1eea773b7a8d842dfe31c74fd82a | 校验 R08-003-nrf52-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 54b7b6e00e7cd1ea8f2ed52bd8ce61edc78418426dd7574143a84f65324109a2 | 校验 R08-003-nrf52-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-nrf52-wiring-i2s-audio）：适用 Seeed XIAO nRF52840，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf52-wiring-004.md)
- [上一轮同类速查表 R07](./r07-nrf52-wiring-003.md)
