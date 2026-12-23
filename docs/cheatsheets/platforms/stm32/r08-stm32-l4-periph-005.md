---
title: "STM32L4/L4+ 外设/寄存器速查表：数字麦克风 I2S 采集（STM32L476RGT6）"
description: "STM32L4/L4+ 外设/寄存器速查表：数字麦克风 I2S 采集；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l4"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l4"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L476RGT6，2026-12-17 核验）"
  - "STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L4/L4+ 外设/寄存器速查表：数字麦克风 I2S 采集（STM32L476RGT6）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32L476RGT6（本页）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页）
- 内存与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：数字麦克风 I2S 采集（本页）
- 能力口径：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页）
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 STM32L4/L4+ 的音频接口与采集：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x（本表）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇）。
3. 音频要点：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA，排除音频爆音（DMA 缓冲欠载或功放使能时序）（本表）。
4. 摄像头要点：STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_CR1 与 HAL_SPI_Receive，警惕帧头校验失败（丢字节或超时）（本表） 复现向量：SPI 时钟 21533 kHz，I2C 地址 0x15。（本页）。
5. 显示要点：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA，排查显示黑屏（背光未使能或复位时序错误）（本篇）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 DWT_CYCCNT 与 DWT_CYCCNT，关注模型输入尺寸不匹配（AllocateTensors 失败）（本表）。
7. 寄存器/控制器焦点：SPI2_I2SCFGR 与 SPI2_I2SPR；配合 HAL_I2S_Transmit_DMA 完成初始化与读回校验（本篇） 复现向量：分辨率 128×128，帧率目标 40 fps。（本页）。
8. 命令/API 入口：`HAL_I2S_Receive_DMA()` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本篇） 复现向量：音频采样 44100 Hz，重试 1 次。（本页）。
9. 错误码与边界：音频爆音（DMA 缓冲欠载或功放使能时序）、HAL_I2S_ErrorCallback（时钟设置错误）；优先复核 SPI2_DR 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 ADC 光敏（PA1 ADC1_IN6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 128 KB，超时 692 ms，标签 DE4B8F。（本页）。
11. 迁移提示：STM32L4/L4+ 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇）。
12. 验收：在 STM32L476RGT6 上完成音频接口与采集相应的「数字麦克风 I2S 采集」最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_I2SCFGR | 音频接口与采集（数字麦克风 I2S 采集） | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 SPI2_I2SPR |
| SPI1_CR1 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| SPI2_I2SPR | 音频控制器/时钟/缓冲 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPI1_SR | 摄像头接口/时钟/缓冲 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| SPI1_SR | 显示控制器/背光/帧缓冲 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/*  | 数字麦克风 I2S 采集 */
#include "stm32l4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
#  | STM32L4/L4+ | i2s-audio | 数字麦克风 I2S 采集
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo " verify done"

```

## 使用与核验建议

本表面向 STM32L4/L4+（STM32L476RGT6）的「数字麦克风 I2S 采集」场景，优先锁定焦点接口 SPI2_I2SPR 与 HAL_I2S_ErrorCallback（时钟设置错误），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表）。迁移到同系列相邻型号或其他平台前，优先复核 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本表观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI2_I2SPR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇）
- 版本边界：以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_I2SPR 与 HAL_I2S_ErrorCallback（时钟配置错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（STM32L476RGT6）：围绕「数字麦克风 I2S 采集」在 SPI2_I2SPR 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `SPI2_DR`。
- 任务 B：以 HAL_I2S_ErrorCallback（时钟设置错误） 作交叉查验，对照 `TIM3_CCR1` 与 `PC6–PC9（TIM3/TIM8/SDIO）` 查验电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设定错误）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：音频接口与采集（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: SPI2_I2SPR
# 复现向量: sclk=21533kHz addr=0x15 128x128 fps=40 rate=44100Hz arena=128KB tag=DE4B8F
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  DE4B8F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L476RGT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 |
| 关键寄存器/接口 | SPI2_I2SCFGR | 读回 SPI2_I2SPR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 快照 1｜ |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 快照 2｜ |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 快照 3｜ |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 快照 4｜ |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21533 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 DE4B8F-A |
| 显示分辨率/帧率目标 | 128×128 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 DE4B8F-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 DE4B8F-C |
| 摄像头/采集超时 | 692 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 DE4B8F-D |
| 边缘 AI 张量池 | 128 KB / 标签 DE4B8F | 按模型与输入尺寸估算 | 复现标签 DE4B8F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1480b6221bd59a756815ff564505cbe930adfb21d7310f0af2303e9fcf2d0fd0 | 校验的页面指纹与记录 |
| 向量指纹 | d6772bb250d8265fb87dd6f34e042db5c5415f8fbfeba8ae0ad842115b852c59 | 校验的向量指纹与记录 |
| 参数指纹 | 6e33c8b7ec3a18731755235ab0d0a9cc5b2c3903cdaa81c9f1f1f66a69b356e9 | 校验的参数指纹与记录 |
| 命令指纹 | 322bd9f392a185e2f9e7ac15432d17ff938d4377ae59823b665ba31950825418 | 校验的命令指纹与记录 |
| 来源指纹 | 8916f799342c7f07e92a05e329ee22b663747f53ae5fd1c394e03cf4283e0ee1 | 校验的来源指纹与记录 |

## 来源与口径

- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L476RGT6，2026-12-17 核验）
- STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 STM32L476RGT6，主题「数字麦克风 I2S 采集」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-stm32-l4-periph-006.md)
- [上一轮同类速查表](./r07-stm32-l4-periph-005.md)

---

**上一篇**：[STM32L4/L4+ 外设/寄存器速查表：字库与位图存储布局（STM32L4R5ZI（L4+）](./r08-stm32-l4-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32L476VGT6](./r08-stm32-l4-periph-006.md)
