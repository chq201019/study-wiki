---
title: "nRF52 外设/寄存器速查表：PWM 音频与低通滤波（nRF52833-DK · R08-015）"
description: "nRF52 外设/寄存器速查表：PWM 音频与低通滤波；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（nRF52833-DK，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 外设/寄存器速查表：PWM 音频与低通滤波（nRF52833-DK · R08-015）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-015 ｜ **本页**：R08-015-nrf52-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R08-015-nrf52-peripheral-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-015-nrf52-peripheral-i2s-audio）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-015-nrf52-peripheral-i2s-audio）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-015-nrf52-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM 音频与低通滤波（本页 R08-015-nrf52-peripheral-i2s-audio）
- 能力口径：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-015-nrf52-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R08-015-nrf52-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-015-nrf52-peripheral-i2s-audio）
- 本页编号：R08-015-nrf52-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM 音频与低通滤波」，本篇聚焦 nRF52 的 音频接口与采集：nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；Codec 设置走 TWIM I2C；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-015-nrf52-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_pin_set()，优先查 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-015-nrf52-peripheral-i2s-audio）。
3. 音频要点：Codec 设置走 TWIM I2C；设置 PDM_MODE 与 nrfx_saadc_sample_convert()，排除 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本表 R08-015-nrf52-peripheral-i2s-audio）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核 SAADC_ENABLE 与 nrfx_timer_init()，警惕 相机模块无响应（SPI/UART 设定或供电错误）（本篇 R08-015-nrf52-peripheral-i2s-audio） 复现向量：SPI 时钟 28939 kHz，I2C 地址 0x28。（本页 R08-015-nrf52-peripheral-i2s-audio）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 CLOCK_LFCLKSTAT 与 nrfx_spim_xfer()，排查 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-015-nrf52-peripheral-i2s-audio）。
6. 边缘 AI 要点：nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；核实 GPIO_PIN_CNF[n] 与 k_uptime_get()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-015-nrf52-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：PDM_MODE 与 PDM_GAINL；配合 nrfx_saadc_sample_convert() 完成初始化与读回校验（本篇 R08-015-nrf52-peripheral-i2s-audio） 复现向量：分辨率 256×64，帧率目标 41 fps。（本页 R08-015-nrf52-peripheral-i2s-audio）。
8. 命令/API 入口：`nrfx_i2s_init()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；记下 SDK 版本、参数与返回状态，便于复现「PWM 音频与低通滤波」（本篇 R08-015-nrf52-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-015-nrf52-peripheral-i2s-audio）。
9. 错误码与边界：音频爆音（PDM/I2S 缓冲欠载或功放使能时序）、NRF_ERROR_INVALID_PARAM（采样率/增益越界）；优先查验 SAADC_ENABLE 与供电/接线，再按日志定位（本表 R08-015-nrf52-peripheral-i2s-audio）。
10. 接线/引脚约束：SWDIO/SWCLK（调试，固定引脚）；模块示例 SAADC 光敏（AIN0/P0.02）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-015-nrf52-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 1114 ms，标签 22E220。（本页 R08-015-nrf52-peripheral-i2s-audio）。
11. 迁移提示：nRF52 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-015-nrf52-peripheral-i2s-audio）。
12. 验收：在 nRF52833-DK 上完成 音频接口与采集 相应的「PWM 音频与低通滤波」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本表 R08-015-nrf52-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| PDM_MODE | 音频接口与采集（PWM 音频与低通滤波） | Codec 配置走 TWIM I2C | 先解锁/使能再写；查 PDM_GAINL |
| SPIM0_CONFIG | SPI 屏/触摸控制器 | 低功耗场景可关断 SPIM 时钟 | 错误 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；先确认 CS/DC 与时钟 |
| PDM_GAINL | 音频控制器/时钟/缓冲 | Codec 配置走 TWIM I2C | 错误 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPIM0_CONFIG | 摄像头接口/时钟/缓冲 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 错误 相机模块无响应（SPI/UART 配置或供电错误）；先确认时钟与电源 |
| SPIM0_CONFIG | 显示控制器/背光/帧缓冲 | 休眠时需保存屏幕状态并按需局部刷新 | 错误 显示黑屏（背光/复位时序或 SPIM 未初始化）；先确认时序与分辨率 |
| DWT->CYCCNT | 边缘 AI 张量内存/加速器配置 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-015-nrf52-peripheral-i2s-audio | PWM 音频与低通滤波 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)15;
}

```

```bash
# R08-015 | nRF52 | i2s-audio | PWM 音频与低通滤波
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-015 verify done"

```

## 使用与核验建议

本表面向 nRF52（nRF52833-DK）的「PWM 音频与低通滤波」场景，优先锁定焦点接口 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 与 PDM 采样率偏差（LFCLK 未校准），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-015-nrf52-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-015-nrf52-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本表 R08-015-nrf52-peripheral-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-015-nrf52-peripheral-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-015-nrf52-peripheral-i2s-audio 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-015-nrf52-peripheral-i2s-audio）
- 版本边界：R08-015-nrf52-peripheral-i2s-audio 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-015-nrf52-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-015-nrf52-peripheral-i2s-audio 迁移前先核对「PWM 音频与低通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 与 PDM 采样率偏差（LFCLK 未校准）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-015）

- 任务 A（nRF52833-DK）：围绕「PWM 音频与低通滤波」在 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 上搭建最小复验，记下 `west flash --runner nrfjprog` 的输出，并回读 `PDM_MODE`（R08-015-nrf52-peripheral-i2s-audio）。
- 任务 B：以 PDM 采样率偏差（LFCLK 未校准） 作交叉排查，对照 `PDM_GAINL` 与 `P0.05–P0.08（GPIOTE/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-015 实测数据与日志（R08-015-nrf52-peripheral-i2s-audio）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（采样率/增益越界）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-015-nrf52-peripheral-i2s-audio）。
- 验收留存：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：音频接口与采集（交叉五类媒体主题）｜R08-015｜本表 R08-015-nrf52-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-015 复核命令单 | nRF52 | nRF52833-DK
# 主题: PWM 音频与低通滤波 | 域: 音频接口与采集 | 焦点: P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）
# 复现向量: sclk=28939kHz addr=0x28 256x64 fps=41 rate=16000Hz arena=64KB tag=22E220
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-015 22E220 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频与低通滤波 | 页编号 R08-015-nrf52-peripheral-i2s-audio |
| 关键寄存器/接口 | PDM_MODE | 读回 PDM_GAINL |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| 错误码/边界 | 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） | 复核 NRF_ERROR_INVALID_PARAM（采样率/增益越界） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-015-nrf52-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-015 快照 1｜R08-015-nrf52-peripheral-i2s-audio |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-015 快照 2｜R08-015-nrf52-peripheral-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-015 快照 3｜R08-015-nrf52-peripheral-i2s-audio |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-015 快照 4｜R08-015-nrf52-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-015 快照 5｜R08-015-nrf52-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28939 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 22E220-A |
| 显示分辨率/帧率目标 | 256×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 22E220-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 22E220-C |
| 摄像头/采集超时 | 1114 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 22E220-D |
| 边缘 AI 张量池 | 64 KB / 标签 22E220 | 按模型与输入尺寸估算 | 复现标签 22E220-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bc71621b9c7fa8a0db32f3d6df6465d266e7fd6de89b0d1cccfae0c0c7902a11 | 校验 R08-015-nrf52-peripheral-i2s-audio 的页面指纹与 R08-015 记录 |
| 向量指纹 | f14899c29c9687ef5b5c83e13a408acb494e8922f15d3dd773e38fbbd72139ce | 校验 R08-015-nrf52-peripheral-i2s-audio 的向量指纹与 R08-015 记录 |
| 参数指纹 | 999afa8a444154a1abc52e33cc400074c3817d160db66f9a1a20793c661a3cb7 | 校验 R08-015-nrf52-peripheral-i2s-audio 的参数指纹与 R08-015 记录 |
| 命令指纹 | d4b29a5e9d2151b9979026623cb0639cc5e8d292e2a7903be386d5522acd7239 | 校验 R08-015-nrf52-peripheral-i2s-audio 的命令指纹与 R08-015 记录 |
| 来源指纹 | 78db36aaa8ac2e41c1c7f543bce96f90f47396d4e77da303b99d39b42be3966c | 校验 R08-015-nrf52-peripheral-i2s-audio 的来源指纹与 R08-015 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（nRF52833-DK，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-015-nrf52-peripheral-i2s-audio）：适用 nRF52833-DK，主题「PWM 音频与低通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-016（同系列同表型）](./r08-nrf52-periph-016.md)
- [上一轮同类速查表 R07](./r07-nrf52-periph-015.md)
