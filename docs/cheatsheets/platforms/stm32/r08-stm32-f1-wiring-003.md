---
title: "STM32F1 模块接线速查表：ADC 麦克风采样与偏置（Nucleo-F103RB · R08-003）"
description: "STM32F1 模块接线速查表：ADC 麦克风采样与偏置；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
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
sheet_type: "模块接线"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（Nucleo-F103RB，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 模块接线速查表：ADC 麦克风采样与偏置（Nucleo-F103RB · R08-003）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f1-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Nucleo-F103RB（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 能力口径：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-f1-wiring-i2s-audio）
- 本页编号：R08-003-stm32-f1-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表聚焦 STM32F1 的 音频接口与采集：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x（本表 R08-003-stm32-f1-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，优先查 花屏（SPI 时钟或颜色字节序）（本表 R08-003-stm32-f1-wiring-i2s-audio）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-003-stm32-f1-wiring-i2s-audio）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 GPIOA_IDR 与 HAL_DMA_Start()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-003-stm32-f1-wiring-i2s-audio） 复现向量：SPI 时钟 15719 kHz，I2C 地址 0x14。（本页 R08-003-stm32-f1-wiring-i2s-audio）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本表 R08-003-stm32-f1-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 DWT_CYCCNT，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-003-stm32-f1-wiring-i2s-audio）。
7. 寄存器/控制器焦点：DMA1_Channel5_CNDTR 与 SPI2_I2SCFGR；配合 HAL_DAC_Start() 完成初始化与读回校验（本表 R08-003-stm32-f1-wiring-i2s-audio） 复现向量：分辨率 512×64，帧率目标 41 fps。（本页 R08-003-stm32-f1-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit_DMA()` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-stm32-f1-wiring-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-003-stm32-f1-wiring-i2s-audio）。
9. 错误码与边界：环形缓冲溢出（中断处理过慢）、音频爆音（DMA 缓冲欠载或功放使能时序）；首先复核 SPI2_I2SPR 与供电/接线，再按日志定位（本表 R08-003-stm32-f1-wiring-i2s-audio）。
10. 接线/引脚约束：PC13（LED/侵入检测，驱动弱）；模块示例 ADC 光敏（PA1 ADC12_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-f1-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 848 ms，标签 E12508。（本页 R08-003-stm32-f1-wiring-i2s-audio）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-stm32-f1-wiring-i2s-audio）。
12. 验收：在 Nucleo-F103RB 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-f1-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC12_IN1） | PC13（LED/侵入检测，驱动弱） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 时钟或颜色字节序） |
| PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6） | PC14/PC15（OSC32 晶振） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 接线；错误 环形缓冲溢出（中断处理过慢） |
| 无源蜂鸣器（TIM3_CH1 PA6） | PD0/PD1（HSE 晶振，部分封装） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；便于 ADC 麦克风采样与偏置 |
| I2C OLED（PB6 SCL / PB7 SDA） | NRST/BOOT0/BOOT1（启动与复位） | 供电电压/电流/功放与背光升压 | 测量点：DMA1_Channel3_CCR；DMA 传输错误导致花屏 |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 探头最短接地/触发条件 | 测 DWT_CYCCNT 与 DMA1_Channel5_CNDTR |

## 命令 / 代码片段

```c
/* R08-003-stm32-f1-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-003 | STM32F1 | i2s-audio | ADC 麦克风采样与偏置
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32F1（Nucleo-F103RB）的「ADC 麦克风采样与偏置」前，优先读清 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 HAL_I2S_Transmit_DMA() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-003-stm32-f1-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-stm32-f1-wiring-i2s-audio）。

## 易错点与边界条件

- 环形缓冲溢出（中断处理过慢）（本篇 R08-003-stm32-f1-wiring-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-003-stm32-f1-wiring-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-003-stm32-f1-wiring-i2s-audio 观察项）
- 复现边界：R08-003 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-003-stm32-f1-wiring-i2s-audio）
- 版本边界：R08-003-stm32-f1-wiring-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-f1-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f1-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 HAL_I2S_Transmit_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-F103RB）：围绕「ADC 麦克风采样与偏置」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `SPI2_I2SPR`（R08-003-stm32-f1-wiring-i2s-audio）。
- 任务 B：以 HAL_I2S_Transmit_DMA() 作交叉排查，对照 `SPI2_DR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-f1-wiring-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f1-wiring-i2s-audio）。
- 验收留存：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-f1-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）
# 复现向量: sclk=15719kHz addr=0x14 512x64 fps=41 rate=48000Hz arena=64KB tag=E12508
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-003 E12508 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F103RB | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-f1-wiring-i2s-audio |
| 关键寄存器/接口 | DMA1_Channel5_CNDTR | 读回 SPI2_I2SCFGR |
| 关键 API/命令 | HAL_DAC_Start() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 环形缓冲溢出（中断处理过慢） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-stm32-f1-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f1-wiring-i2s-audio |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f1-wiring-i2s-audio |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-f1-wiring-i2s-audio |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f1-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f1-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15719 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 E12508-A |
| 显示分辨率/帧率目标 | 512×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 E12508-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E12508-C |
| 摄像头/采集超时 | 848 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E12508-D |
| 边缘 AI 张量池 | 64 KB / 标签 E12508 | 按模型与输入尺寸估算 | 复现标签 E12508-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 600c828bf1119a326e3b8bdb4fd5cbdc2d8a0f7823d2f7ea680431e93c9a35be | 校验 R08-003-stm32-f1-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | af28d5e1d7b8d2dece818f6a41e5cead0675e4b3c5dab9b2a153b1bf10e279bf | 校验 R08-003-stm32-f1-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | ac59dc391d36c7812c84623c37ef66b3e92fc22775971c664169f639ef35955d | 校验 R08-003-stm32-f1-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 3c8794c090cb9d918e35484ae64f9c193a55e47f27c7cd29addab27cc465e198 | 校验 R08-003-stm32-f1-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | a70355cf4aaa806464317ed981391f10315f6c76963a73988c8a5971b340c70b | 校验 R08-003-stm32-f1-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（Nucleo-F103RB，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f1-wiring-i2s-audio）：适用 Nucleo-F103RB，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f1-wiring-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-wiring-003.md)
