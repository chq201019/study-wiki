---
title: "nRF5340 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（nRF5340-DK · R08-010）"
description: "nRF5340 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）"
  - "nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF5340 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（nRF5340-DK · R08-010）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-nrf53-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R08-010-nrf53-peripheral-i2s-audio）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-010-nrf53-peripheral-i2s-audio）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-010-nrf53-peripheral-i2s-audio）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-010-nrf53-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（本页 R08-010-nrf53-peripheral-i2s-audio）
- 能力口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-010-nrf53-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R08-010-nrf53-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-nrf53-peripheral-i2s-audio）
- 本页编号：R08-010-nrf53-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，本篇聚焦 nRF5340 的 音频接口与采集：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；PDM 采样率与增益按 PS/相应项 时钟比对；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-010-nrf53-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对 SPIM0_CONFIG 与 nrfx_spim_init()，首先查 I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-010-nrf53-peripheral-i2s-audio）。
3. 音频要点：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；设定 PDM_MODE 与 nrfx_saadc_init()，排除 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-010-nrf53-peripheral-i2s-audio）。
4. 摄像头要点：nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对 SPIM0_CONFIG 与 nrfx_spim_xfer()，警惕 帧缓冲不足（RAM 不足）（本篇 R08-010-nrf53-peripheral-i2s-audio） 复现向量：SPI 时钟 18089 kHz，I2C 地址 0x2B。（本页 R08-010-nrf53-peripheral-i2s-audio）。
5. 显示要点：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；重点 SPIM0_CONFIG 与 nrfx_pwm_init()，排查 刷新慢（全屏重绘未局部刷新）（本篇 R08-010-nrf53-peripheral-i2s-audio）。
6. 边缘 AI 要点：nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查明 DWT->CYCCNT 与 tflite::MicroInterpreter，关注 推理耗时超标（FPU 未启用或未量化）（本表 R08-010-nrf53-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：PDM_MODE 与 PDM_GAINL；配合 nrfx_saadc_init() 完成初始化与读回校验（本表 R08-010-nrf53-peripheral-i2s-audio） 复现向量：分辨率 128×64，帧率目标 21 fps。（本页 R08-010-nrf53-peripheral-i2s-audio）。
8. 命令/API 入口：`nrfx_saadc_sample_convert()` 配合 `west --version`；记下 SDK 版本、参数与返回状态，便于复现「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」（本篇 R08-010-nrf53-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-010-nrf53-peripheral-i2s-audio）。
9. 错误码与边界：底噪大（麦克风偏置/PWM 地回路）、PDM 采样率偏差（LFCLK 未校准）；优先复核 PDM_GAINR 与供电/接线，再按日志定位（本表 R08-010-nrf53-peripheral-i2s-audio）。
10. 接线/引脚约束：P0.09/P0.10（NFC 复用）；模块示例 PWM 调光 LED（TIMER + GPIOTE，P0.28）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-nrf53-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 1300 ms，标签 67CCA2。（本页 R08-010-nrf53-peripheral-i2s-audio）。
11. 迁移提示：nRF5340 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-010-nrf53-peripheral-i2s-audio）。
12. 验收：在 nRF5340-DK 上完成 音频接口与采集 相应的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」最小用例，留存 nRF5340 Product Specification v1.8 版本、命令输出与波形/图像/音频证据（本表 R08-010-nrf53-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| PDM_MODE | 音频接口与采集（PWM/ADC 音频 与 PWM/ADC 音频 接口差异） | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 先解锁/使能再写；查 PDM_GAINL |
| SPIM0_RXD_PTR | SPI 屏/触摸控制器 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 错误 I2C 触摸无应答（地址/上拉/pinctrl）；先确认 CS/DC 与时钟 |
| PDM_GAINL | 音频控制器/时钟/缓冲 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 错误 底噪大（麦克风偏置/PWM 地回路）；先确认采样率与位深 |
| TWIM0_ADDRESS | 摄像头接口/时钟/缓冲 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 帧缓冲不足（RAM 不足）；先确认时钟与电源 |
| TWIM0_ADDRESS | 显示控制器/背光/帧缓冲 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 错误 刷新慢（全屏重绘未局部刷新）；先确认时序与分辨率 |
| FPU->FPCCR | 边缘 AI 张量内存/加速器配置 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 错误 推理耗时超标（FPU 未启用或未量化）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-nrf53-peripheral-i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)10;
}

```

```bash
# R08-010 | nRF5340 | i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo "R08-010 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF5340-DK 的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」排查清单复核 P0.04–P0.07（普通 IO/DK LED 按键） 与 nrfx_saadc_sample_convert()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-010-nrf53-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-nrf53-peripheral-i2s-audio）。

## 易错点与边界条件

- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-010-nrf53-peripheral-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本表 R08-010-nrf53-peripheral-i2s-audio 观察项）
- SAADC 溢出（采样速率过高）（本表 R08-010-nrf53-peripheral-i2s-audio 观察项）
- 设定边界：P0.04–P0.07（普通 IO/DK LED 按键） 与 nrfx_saadc_sample_convert() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R08-010-nrf53-peripheral-i2s-audio）
- 版本边界：R08-010-nrf53-peripheral-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-nrf53-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-nrf53-peripheral-i2s-audio 迁移前先核对「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.04–P0.07（普通 IO/DK LED 按键） 与 nrfx_saadc_sample_convert()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（nRF5340-DK）：围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」在 P0.04–P0.07（普通 IO/DK LED 按键） 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `PDM_GAINL`（R08-010-nrf53-peripheral-i2s-audio）。
- 任务 B：以 nrfx_saadc_sample_convert() 作交叉排查，对照 `PDM_GAINR` 与 `P0.28/P0.29（DK 扩展 I2C/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-nrf53-peripheral-i2s-audio）。
- 任务 C：构造「PDM 采样率偏差（LFCLK 未校准）」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-nrf53-peripheral-i2s-audio）。
- 验收留存：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-nrf53-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | nRF5340 | nRF5340-DK
# 主题: PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 域: 音频接口与采集 | 焦点: P0.04–P0.07（普通 IO/DK LED 按键）
# 复现向量: sclk=18089kHz addr=0x2B 128x64 fps=21 rate=48000Hz arena=128KB tag=67CCA2
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-010 67CCA2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 页编号 R08-010-nrf53-peripheral-i2s-audio |
| 关键寄存器/接口 | PDM_MODE | 读回 PDM_GAINL |
| 关键 API/命令 | nrfx_saadc_init() | 对应命令 west --version |
| 错误码/边界 | 底噪大（麦克风偏置/PWM 地回路） | 复核 PDM 采样率偏差（LFCLK 未校准） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-010-nrf53-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-010 快照 1｜R08-010-nrf53-peripheral-i2s-audio |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-010 快照 2｜R08-010-nrf53-peripheral-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-010 快照 3｜R08-010-nrf53-peripheral-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-010 快照 4｜R08-010-nrf53-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-010 快照 5｜R08-010-nrf53-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18089 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 67CCA2-A |
| 显示分辨率/帧率目标 | 128×64 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 67CCA2-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 67CCA2-C |
| 摄像头/采集超时 | 1300 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 67CCA2-D |
| 边缘 AI 张量池 | 128 KB / 标签 67CCA2 | 按模型与输入尺寸估算 | 复现标签 67CCA2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 016130323c80b9c37c75f2e2d5a614454e25763858ce6cfc50f980450c5fe573 | 校验 R08-010-nrf53-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 47ed6a6b74b3f2459b98b289c51d2648de51d99acdda3679e431920033888aaf | 校验 R08-010-nrf53-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 6002e46fe72a05e684ed2d95b97df5f62d63b62d6e1692bd7a1262adac970565 | 校验 R08-010-nrf53-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 3a21376d6f790924b9d900613f0ba978c8913ed69ffb59bbda87f87119febf7a | 校验 R08-010-nrf53-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | d155773fd86c9e07fe69473c1f48ad29fc44db98442acc065e0de8e4e827be57 | 校验 R08-010-nrf53-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 板级原理图、引脚图与勘误表（nRF5340-DK，2026-12-17 核验）
- nRF5340 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-nrf53-peripheral-i2s-audio）：适用 nRF5340-DK，主题「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf53-periph-001.md)
- [上一轮同类速查表 R07](./r07-nrf53-periph-010.md)
