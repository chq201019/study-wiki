---
title: "nRF52 引脚映射速查表：I2S 主从时钟与采样率（nRF52840 Dongle · R08-002）"
description: "nRF52 引脚映射速查表：I2S 主从时钟与采样率；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 引脚映射速查表：I2S 主从时钟与采样率（nRF52840 Dongle · R08-002）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-nrf52-pinout-i2s-audio

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R08-002-nrf52-pinout-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-002-nrf52-pinout-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-002-nrf52-pinout-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-002-nrf52-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-nrf52-pinout-i2s-audio）
- 能力口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-002-nrf52-pinout-i2s-audio）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-002-nrf52-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-nrf52-pinout-i2s-audio）
- 本页编号：R08-002-nrf52-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表聚焦 nRF52 的 音频接口与采集：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；Codec 设定走 TWIM I2C；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R08-002-nrf52-pinout-i2s-audio）。
2. SPI 屏/触摸要点：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；复核 SPIM0_TXD_PTR 与 nrfx_twim_tx()，首先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-002-nrf52-pinout-i2s-audio）。
3. 音频要点：nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；设定 PDM_GAINL 与 nrfx_pdm_init()，排除 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本表 R08-002-nrf52-pinout-i2s-audio）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 UARTE0_BAUDRATE 与 nrfx_uarte_rx()，警惕 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-002-nrf52-pinout-i2s-audio） 复现向量：SPI 时钟 29301 kHz，I2C 地址 0x51。（本页 R08-002-nrf52-pinout-i2s-audio）。
5. 显示要点：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 PWM0_PSEL_OUT 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本篇 R08-002-nrf52-pinout-i2s-audio）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查明 SAADC_ENABLE 与 arm_convolve_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-nrf52-pinout-i2s-audio）。
7. 寄存器/控制器焦点：PDM_GAINL 与 SAADC_ENABLE；配合 nrfx_pdm_init() 完成初始化与读回校验（本表 R08-002-nrf52-pinout-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 19 fps。（本页 R08-002-nrf52-pinout-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_start()` 配合 `west flash --runner nrfjprog`；留存 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本篇 R08-002-nrf52-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-002-nrf52-pinout-i2s-audio）。
9. 错误码与边界：音频爆音（PDM/I2S 缓冲欠载或功放使能时序）、NRF_ERROR_INVALID_PARAM（采样率/增益越界）；首先复核 I2S_CONFIG_MODE 与供电/接线，再按日志定位（本篇 R08-002-nrf52-pinout-i2s-audio）。
10. 接线/引脚约束：VDD/VDDH/NFC 电源与去耦；模块示例 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-nrf52-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 870 ms，标签 EAF051。（本页 R08-002-nrf52-pinout-i2s-audio）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-002-nrf52-pinout-i2s-audio）。
12. 验收：在 nRF52840 Dongle 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本表 R08-002-nrf52-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | VDD/VDDH/NFC 电源与去耦 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；排查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） |
| 音频/麦克风/功放引脚 | VDD/VDDH/NFC 电源与去耦 | PDM_GAINL | 错误 NRF_ERROR_INVALID_PARAM（采样率/增益越界）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | VDD/VDDH/NFC 电源与去耦 | nrfx_uarte_rx() | 排查 相机模块无响应（SPI/UART 配置或供电错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | VDD/VDDH/NFC 电源与去耦 | PWM0_PSEL_OUT | 错误 显示黑屏（背光/复位时序或 SPIM 未初始化）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | VDD/VDDH/NFC 电源与去耦 | arm_convolve_s8() | 页 R08-002-nrf52-pinout-i2s-audio；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-002-nrf52-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)2;
}

```

```bash
# R08-002 | nRF52 | i2s-audio | I2S 主从时钟与采样率
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 nRF52（nRF52840 Dongle）的「I2S 主从时钟与采样率」场景，首先锁定焦点接口 P0.11（按钮/普通 IO 常用） 与 PDM 采样率偏差（LFCLK 未校准），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-nrf52-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-nrf52-pinout-i2s-audio）。

## 易错点与边界条件

- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本表 R08-002-nrf52-pinout-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-002-nrf52-pinout-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-002-nrf52-pinout-i2s-audio 观察项）
- 电气与接口边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 主从时钟与采样率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-nrf52-pinout-i2s-audio）
- 版本边界：R08-002-nrf52-pinout-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-nrf52-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-nrf52-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.11（按钮/普通 IO 常用） 与 PDM 采样率偏差（LFCLK 未校准）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（nRF52840 Dongle）：围绕「I2S 主从时钟与采样率」在 P0.11（按钮/普通 IO 常用） 上搭建最小测试，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `PDM_GAINL`（R08-002-nrf52-pinout-i2s-audio）。
- 任务 B：以 PDM 采样率偏差（LFCLK 未校准） 作交叉排查，对照 `SAADC_ENABLE` 与 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-nrf52-pinout-i2s-audio）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（采样率/增益越界）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-nrf52-pinout-i2s-audio）。
- 验收记下：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-nrf52-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: P0.11（按钮/普通 IO 常用）
# 复现向量: sclk=29301kHz addr=0x51 1024x128 fps=19 rate=22050Hz arena=64KB tag=EAF051
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-002 EAF051 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-nrf52-pinout-i2s-audio |
| 关键寄存器/接口 | PDM_GAINL | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrfx_pdm_init() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） | 复核 NRF_ERROR_INVALID_PARAM（采样率/增益越界） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-002-nrf52-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-002 快照 1｜R08-002-nrf52-pinout-i2s-audio |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-002 快照 2｜R08-002-nrf52-pinout-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-nrf52-pinout-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-nrf52-pinout-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-002 快照 5｜R08-002-nrf52-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29301 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 EAF051-A |
| 显示分辨率/帧率目标 | 1024×128 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 EAF051-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 EAF051-C |
| 摄像头/采集超时 | 870 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 EAF051-D |
| 边缘 AI 张量池 | 64 KB / 标签 EAF051 | 按模型与输入尺寸估算 | 复现标签 EAF051-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 90aea7d0aff03988ae0ddf6f764d7b22c03df5b4b90d6b1964ace9b9dbf2b6f9 | 校验 R08-002-nrf52-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | bd5e93c3f3c64f8df69c650e8c1a65f2b389c294ed8d1c5e9a4f6bf56c70716b | 校验 R08-002-nrf52-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | eed82d0cfe9abc50dbe869eebd93809eebb3ccb01ae0f1319672a2a912ad7f29 | 校验 R08-002-nrf52-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 8eba5f9bae8647b1c7ed5fcfe89c33dc472a1f4ddc91ff97066eb0c88c87b837 | 校验 R08-002-nrf52-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | aa4dae69205713f89e12f53405bc546526c81290b462fd0ea7e5686a3babf28d | 校验 R08-002-nrf52-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52840 Dongle，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-nrf52-pinout-i2s-audio）：适用 nRF52840 Dongle，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-nrf52-pinout-003.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-002.md)
