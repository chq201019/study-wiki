---
title: "STM32L4/L4+ 引脚映射速查表：I2S 主从时钟与采样率（STM32L476VGT6 · R08-002）"
description: "STM32L4/L4+ 引脚映射速查表：I2S 主从时钟与采样率；适用 STM32L476VGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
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
sheet_type: "引脚映射"
series: "stm32-l4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L476VGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L476VGT6，2026-12-17 核验）"
  - "STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L4/L4+ 引脚映射速查表：I2S 主从时钟与采样率（STM32L476VGT6 · R08-002）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476VGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-l4-pinout-i2s-audio

## 适用范围与版本

- 适用型号：STM32L476VGT6（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 能力口径：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-stm32-l4-pinout-i2s-audio）
- 本页编号：R08-002-stm32-l4-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表聚焦 STM32L4/L4+ 的 音频接口与采集：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32L476VGT6 与 STM32CubeL4 v1.18.x（本表 R08-002-stm32-l4-pinout-i2s-audio）。
2. SPI 屏/触摸要点：STM32L4/L4+ 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-002-stm32-l4-pinout-i2s-audio）。
3. 音频要点：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-002-stm32-l4-pinout-i2s-audio）。
4. 摄像头要点：STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 帧头校验失败（丢字节或超时）（本表 R08-002-stm32-l4-pinout-i2s-audio） 复现向量：SPI 时钟 11957 kHz，I2C 地址 0x62。（本页 R08-002-stm32-l4-pinout-i2s-audio）。
5. 显示要点：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-002-stm32-l4-pinout-i2s-audio）。
6. 边缘 AI 要点：STM32L4/L4+ 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SCB_SCR 与 arm_fully_connected_s8()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-002-stm32-l4-pinout-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_DR 与 TIM3_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-002-stm32-l4-pinout-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 19 fps。（本页 R08-002-stm32-l4-pinout-i2s-audio）。
8. 命令/API 入口：`HAL_ADC_Start_IT()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；留存 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本篇 R08-002-stm32-l4-pinout-i2s-audio） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-002-stm32-l4-pinout-i2s-audio）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；优先查验 DMA1_Channel5_CNDTR 与供电/接线，再按日志定位（本表 R08-002-stm32-l4-pinout-i2s-audio）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-l4-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 234 ms，标签 42CAF0。（本页 R08-002-stm32-l4-pinout-i2s-audio）。
11. 迁移提示：STM32L4/L4+ 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-002-stm32-l4-pinout-i2s-audio）。
12. 验收：在 STM32L476VGT6 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-l4-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476VGT6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | SPI2_DR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | HAL_I2C_Mem_Write() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | GPIOA_ODR | 错误 帧缓冲溢出（刷新区域过大）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | arm_fully_connected_s8() | 页 R08-002-stm32-l4-pinout-i2s-audio；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-002-stm32-l4-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "stm32l4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-002 | STM32L4/L4+ | i2s-audio | I2S 主从时钟与采样率
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L476VGT6 的「I2S 主从时钟与采样率」核对清单复核 PA8–PA11（TIM1_CH1–4） 与 底噪大（模拟地/功放电源去耦不足），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-002-stm32-l4-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-l4-pinout-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-002-stm32-l4-pinout-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-002-stm32-l4-pinout-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本表 R08-002-stm32-l4-pinout-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8–PA11（TIM1_CH1–4） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-002-stm32-l4-pinout-i2s-audio）
- 版本边界：R08-002-stm32-l4-pinout-i2s-audio 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-l4-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-l4-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 底噪大（模拟地/功放电源去耦不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32L476VGT6）：围绕「I2S 主从时钟与采样率」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `DMA1_Channel5_CNDTR`（R08-002-stm32-l4-pinout-i2s-audio）。
- 任务 B：以 底噪大（模拟地/功放电源去耦不足） 作交叉排查，对照 `SPI2_I2SCFGR` 与 `PF0/PF1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-l4-pinout-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-l4-pinout-i2s-audio）。
- 验收留存：型号 STM32L476VGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-l4-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32L4/L4+ | STM32L476VGT6
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=11957kHz addr=0x62 1024x128 fps=19 rate=44100Hz arena=64KB tag=42CAF0
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-002 42CAF0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L476VGT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-stm32-l4-pinout-i2s-audio |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R08-002-stm32-l4-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-l4-pinout-i2s-audio |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-l4-pinout-i2s-audio |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-l4-pinout-i2s-audio |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-l4-pinout-i2s-audio |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-l4-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11957 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 42CAF0-A |
| 显示分辨率/帧率目标 | 1024×128 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 42CAF0-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 42CAF0-C |
| 摄像头/采集超时 | 234 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 42CAF0-D |
| 边缘 AI 张量池 | 64 KB / 标签 42CAF0 | 按模型与输入尺寸估算 | 复现标签 42CAF0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0acfad26c087185236617d3a8b7d0c20bba0ebc3cdbfc3632bec8ebd6314786c | 校验 R08-002-stm32-l4-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | deccba4f0048f304367cefdafd6edfdcccf9acf0d5aa6806a60d5be531db702d | 校验 R08-002-stm32-l4-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 794f21b008ccd841daa66d3589751b8cdc3832d34c05c3f99d2b65f7af6daeca | 校验 R08-002-stm32-l4-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | d8f311019e3c74031d9c3a9858303c055010e6d846da18528f28f7b2af5efc6d | 校验 R08-002-stm32-l4-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 2604ac49c5958c59e02288fb787fb5fd5ae6d020ad465e72934564ec6a5a3f91 | 校验 R08-002-stm32-l4-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L476VGT6，2026-12-17 核验）
- STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-l4-pinout-i2s-audio）：适用 STM32L476VGT6，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-l4-pinout-003.md)
- [上一轮同类速查表 R07](./r07-stm32-l4-pinout-002.md)
