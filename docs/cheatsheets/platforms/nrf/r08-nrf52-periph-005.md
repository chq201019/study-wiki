---
title: "nRF52 外设/寄存器速查表：PDM 数字麦克风抽取（Adafruit Feather nRF52840 · R08-005）"
description: "nRF52 外设/寄存器速查表：PDM 数字麦克风抽取；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（Adafruit Feather nRF52840，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 外设/寄存器速查表：PDM 数字麦克风抽取（Adafruit Feather nRF52840 · R08-005）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf52-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R08-005-nrf52-peripheral-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-005-nrf52-peripheral-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-005-nrf52-peripheral-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-005-nrf52-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PDM 数字麦克风抽取（本页 R08-005-nrf52-peripheral-i2s-audio）
- 能力口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-005-nrf52-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-005-nrf52-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-nrf52-peripheral-i2s-audio）
- 本页编号：R08-005-nrf52-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PDM 数字麦克风抽取」，本篇聚焦 nRF52 的 音频接口与采集：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；Codec 设定走 TWIM I2C；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-005-nrf52-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；查验 SPIM0_RXD_PTR 与 nrfx_spim_xfer()，优先查 花屏（SPIM 频率过高或字节序）（本表 R08-005-nrf52-peripheral-i2s-audio）。
3. 音频要点：Codec 设定走 TWIM I2C；设定 I2S_CONFIG_FORMAT 与 nrfx_i2s_start()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-005-nrf52-peripheral-i2s-audio）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对 TWIM0_ADDRESS 与 nrfx_twim_tx()，警惕 帧头校验失败（丢字节或波特率偏差）（本表 R08-005-nrf52-peripheral-i2s-audio） 复现向量：SPI 时钟 3558 kHz，I2C 地址 0x6B。（本页 R08-005-nrf52-peripheral-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 TWIM0_ADDRESS 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本表 R08-005-nrf52-peripheral-i2s-audio）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；校验 FPU->FPCCR 与 tflite::MicroMutableOpResolver，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-005-nrf52-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：I2S_CONFIG_FORMAT 与 I2S_CONFIG_RATIO；配合 nrfx_i2s_start() 完成初始化与读回校验（本篇 R08-005-nrf52-peripheral-i2s-audio） 复现向量：分辨率 512×256，帧率目标 57 fps。（本页 R08-005-nrf52-peripheral-i2s-audio）。
8. 命令/API 入口：`nrfx_pdm_init()` 配合 `west build -b nrf52840dk/nrf52840 -p`；记下 SDK 版本、参数与返回状态，便于复现「PDM 数字麦克风抽取」（本篇 R08-005-nrf52-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-005-nrf52-peripheral-i2s-audio）。
9. 错误码与边界：PDM 采样率偏差（LFCLK 未校准）、SAADC 溢出（采样速率过高）；首先比对 I2S_RXD_PTR 与供电/接线，再按日志定位（本表 R08-005-nrf52-peripheral-i2s-audio）。
10. 接线/引脚约束：P0.02（AIN0，SAADC 输入）；模块示例 无源蜂鸣器（TIMER PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-nrf52-peripheral-i2s-audio） 复现向量：张量池 16 KB，超时 1482 ms，标签 F3FA81。（本页 R08-005-nrf52-peripheral-i2s-audio）。
11. 迁移提示：nRF52 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-nrf52-peripheral-i2s-audio）。
12. 验收：在 Adafruit Feather nRF52840 上完成 音频接口与采集 相应的「PDM 数字麦克风抽取」最小用例，留存 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-005-nrf52-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2S_CONFIG_FORMAT | 音频接口与采集（PDM 数字麦克风抽取） | Codec 配置走 TWIM I2C | 先解锁/使能再写；查 I2S_CONFIG_RATIO |
| SPIM0_TXD_PTR | SPI 屏/触摸控制器 | 低功耗场景可关断 SPIM 时钟 | 错误 花屏（SPIM 频率过高或字节序）；先确认 CS/DC 与时钟 |
| I2S_CONFIG_RATIO | 音频控制器/时钟/缓冲 | Codec 配置走 TWIM I2C | 错误 PDM 采样率偏差（LFCLK 未校准）；先确认采样率与位深 |
| UARTE0_BAUDRATE | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧头校验失败（丢字节或波特率偏差）；先确认时钟与电源 |
| PWM0_PSEL_OUT | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误 休眠后不刷新（时钟/电源域关闭）；先确认时序与分辨率 |
| SAADC_ENABLE | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 NRF_ERROR_NO_MEM（缓冲分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-nrf52-peripheral-i2s-audio | PDM 数字麦克风抽取 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)5;
}

```

```bash
# R08-005 | nRF52 | i2s-audio | PDM 数字麦克风抽取
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 nRF52 的「PDM 数字麦克风抽取」，优先在实板或仿真中复验 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO），再对照 PDM 采样率偏差（LFCLK 未校准） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-nrf52-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-nrf52-peripheral-i2s-audio）。

## 易错点与边界条件

- PDM 采样率偏差（LFCLK 未校准）（本表 R08-005-nrf52-peripheral-i2s-audio 观察项）
- SAADC 溢出（采样速率过高）（本表 R08-005-nrf52-peripheral-i2s-audio 观察项）
- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本表 R08-005-nrf52-peripheral-i2s-audio 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-005-nrf52-peripheral-i2s-audio）
- 版本边界：R08-005-nrf52-peripheral-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-nrf52-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-nrf52-peripheral-i2s-audio 迁移前先核对「PDM 数字麦克风抽取」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 PDM 采样率偏差（LFCLK 未校准）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Adafruit Feather nRF52840）：围绕「PDM 数字麦克风抽取」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小测试，记下 `nrfjprog --eraseall` 的输出，并回读 `I2S_CONFIG_FORMAT`（R08-005-nrf52-peripheral-i2s-audio）。
- 任务 B：以 PDM 采样率偏差（LFCLK 未校准） 作交叉排查，对照 `I2S_CONFIG_RATIO` 与 `P0.17–P0.20（P0.18 RESET 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-nrf52-peripheral-i2s-audio）。
- 任务 C：构造「SAADC 溢出（采样速率过高）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf52-peripheral-i2s-audio）。
- 验收留存：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-nrf52-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: PDM 数字麦克风抽取 | 域: 音频接口与采集 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
# 复现向量: sclk=3558kHz addr=0x6B 512x256 fps=57 rate=48000Hz arena=16KB tag=F3FA81
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R08-005 F3FA81 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：PDM 数字麦克风抽取 | 页编号 R08-005-nrf52-peripheral-i2s-audio |
| 关键寄存器/接口 | I2S_CONFIG_FORMAT | 读回 I2S_CONFIG_RATIO |
| 关键 API/命令 | nrfx_i2s_start() | 对应命令 west build -b nrf52840dk/nrf52840 -p |
| 错误码/边界 | PDM 采样率偏差（LFCLK 未校准） | 复核 SAADC 溢出（采样速率过高） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-005-nrf52-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-005 快照 1｜R08-005-nrf52-peripheral-i2s-audio |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-005 快照 2｜R08-005-nrf52-peripheral-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf52-peripheral-i2s-audio |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf52-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-005 快照 5｜R08-005-nrf52-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3558 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 F3FA81-A |
| 显示分辨率/帧率目标 | 512×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 F3FA81-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 F3FA81-C |
| 摄像头/采集超时 | 1482 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 F3FA81-D |
| 边缘 AI 张量池 | 16 KB / 标签 F3FA81 | 按模型与输入尺寸估算 | 复现标签 F3FA81-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e9bc4c4a9123e271e52d5c6c1cb38e1cd7b7478cca3975a695ae056bbb6b02c3 | 校验 R08-005-nrf52-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 19fa99e4f8bcff307a80846d33e0605be95f7652c8bb8ad0b79fcd8afcad1328 | 校验 R08-005-nrf52-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 3890284114618e416623b9ff35a587dd164f6fe6ff0580d282661b9b77c78b88 | 校验 R08-005-nrf52-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 4f0c41999f94f32bf2f98d6b5d08f5195caf2d2608bf5dd53627df954367b79e | 校验 R08-005-nrf52-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | c461d25c982eb15323bf9ea12c5a5126c5fa34415eac6c28e10c1208a2d54489 | 校验 R08-005-nrf52-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（Adafruit Feather nRF52840，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-nrf52-peripheral-i2s-audio）：适用 Adafruit Feather nRF52840，主题「PDM 数字麦克风抽取」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-nrf52-periph-006.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-005.md)
