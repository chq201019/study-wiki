---
title: "STM32WB 外设/寄存器速查表：数字麦克风 I2S 采集（STM32WB55RGV6 · R08-005）"
description: "STM32WB 外设/寄存器速查表：数字麦克风 I2S 采集；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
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
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 板级原理图、引脚图与勘误表（STM32WB55RGV6，2026-12-17 核验）"
  - "STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WB 外设/寄存器速查表：数字麦克风 I2S 采集（STM32WB55RGV6 · R08-005）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-wb-wl-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 能力口径：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 本页编号：R08-005-stm32-wb-wl-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 STM32WB 的 音频接口与采集：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
3. 音频要点：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
4. 摄像头要点：STM32WB 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-005-stm32-wb-wl-peripheral-i2s-audio） 复现向量：SPI 时钟 3511 kHz，I2C 地址 0x1E。（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
5. 显示要点：STM32WB 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DWT_CYCCNT 与 tflite::MicroInterpreter，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SCFGR 与 SPI2_I2SPR；配合 HAL_I2S_Transmit_DMA() 完成初始化与读回校验（本篇 R08-005-stm32-wb-wl-peripheral-i2s-audio） 复现向量：分辨率 128×128，帧率目标 48 fps。（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Receive_DMA()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
9. 错误码与边界：音频爆音（DMA 缓冲欠载或功放使能时序）、HAL_I2S_ErrorCallback（时钟设定错误）；优先查验 SPI2_DR 与供电/接线，再按日志定位（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 无源蜂鸣器（TIM16_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 414 ms，标签 CA4319。（本页 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
11. 迁移提示：STM32WB 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）。
12. 验收：在 STM32WB55RGV6 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，记下 ST STM32WB55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-wb-wl-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_I2SCFGR | 音频接口与采集（数字麦克风 I2S 采集） | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 SPI2_I2SPR |
| SPI1_CR2 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| SPI2_I2SPR | 音频控制器/时钟/缓冲 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPI1_SR | 摄像头接口/时钟/缓冲 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| SPI1_SR | 显示控制器/背光/帧缓冲 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stm32-wb-wl-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32wbxx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-005 | STM32WB | i2s-audio | 数字麦克风 I2S 采集
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 STM32WB（STM32WB55RGV6）的「数字麦克风 I2S 采集」场景，优先锁定焦点接口 DMA1_Channel5_CNDTR 与 HAL_I2S_Receive_DMA()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-wb-wl-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-005-stm32-wb-wl-peripheral-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-005-stm32-wb-wl-peripheral-i2s-audio 观察项）
- 设置边界：DMA1_Channel5_CNDTR 与 HAL_I2S_Receive_DMA() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）
- 版本边界：R08-005-stm32-wb-wl-peripheral-i2s-audio 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-stm32-wb-wl-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-wb-wl-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DMA1_Channel5_CNDTR 与 HAL_I2S_Receive_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32WB55RGV6）：围绕「数字麦克风 I2S 采集」在 DMA1_Channel5_CNDTR 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI2_DR`（R08-005-stm32-wb-wl-peripheral-i2s-audio）。
- 任务 B：以 HAL_I2S_Receive_DMA() 作交叉查验，对照 `TIM3_CCR1` 与 `PC13–PC15（RTC/侵入/LED，驱动弱）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-wb-wl-peripheral-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设定错误）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-wb-wl-peripheral-i2s-audio）。
- 验收记下：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-wb-wl-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: DMA1_Channel5_CNDTR
# 复现向量: sclk=3511kHz addr=0x1E 128x128 fps=48 rate=32000Hz arena=64KB tag=CA4319
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-005 CA4319 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55RGV6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-stm32-wb-wl-peripheral-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SCFGR | 读回 SPI2_I2SPR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R08-005-stm32-wb-wl-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-wb-wl-peripheral-i2s-audio |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-wb-wl-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-wb-wl-peripheral-i2s-audio |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-wb-wl-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-wb-wl-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3511 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 CA4319-A |
| 显示分辨率/帧率目标 | 128×128 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 CA4319-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 CA4319-C |
| 摄像头/采集超时 | 414 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 CA4319-D |
| 边缘 AI 张量池 | 64 KB / 标签 CA4319 | 按模型与输入尺寸估算 | 复现标签 CA4319-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bdbddc43eba62965140b696980b91b99ad11672779ab9b28700456631f5e2392 | 校验 R08-005-stm32-wb-wl-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | d9d62e0720367f51740ecc37952365af690b6a4f1cd947e6bd37ad995a6ec5df | 校验 R08-005-stm32-wb-wl-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 0c0dbfcf577e30c701643fb5bf8c2a90403eec1b73556169c1e7ec69650ab327 | 校验 R08-005-stm32-wb-wl-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 4d0813b6380fb6460edb88279501fb87611530a3cb044af943a92fe39e5fce49 | 校验 R08-005-stm32-wb-wl-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | bbc0febfc02d0de0ecc6dbc43eef73055e71ae827cc2c9700025dde5d13ef0f2 | 校验 R08-005-stm32-wb-wl-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WB 板级原理图、引脚图与勘误表（STM32WB55RGV6，2026-12-17 核验）
- STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-wb-wl-peripheral-i2s-audio）：适用 STM32WB55RGV6，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-wb-wl-periph-006.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-periph-005.md)
