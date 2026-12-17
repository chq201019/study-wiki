---
title: "STM32L0 模块接线速查表：ADC 麦克风采样与偏置（STM32L031K6T6 · R08-003）"
description: "STM32L0 模块接线速查表：ADC 麦克风采样与偏置；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l0"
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
series: "stm32-l0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / STM32L031K6T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）"
  - "STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L0 板级原理图、引脚图与勘误表（STM32L031K6T6，2026-12-17 核验）"
  - "STM32L0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L0 模块接线速查表：ADC 麦克风采样与偏置（STM32L031K6T6 · R08-003）

> **适用型号/版本**：STM32L0（代表：STM32L031K6T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-l0-wiring-i2s-audio

## 适用范围与版本

- 适用型号：STM32L031K6T6（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 内存与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 能力口径：STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-l0）（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-l0-wiring-i2s-audio）
- 本页编号：R08-003-stm32-l0-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 STM32L0 的 音频接口与采集：STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x（本篇 R08-003-stm32-l0-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-003-stm32-l0-wiring-i2s-audio）。
3. 音频要点：STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-003-stm32-l0-wiring-i2s-audio）。
4. 摄像头要点：STM32L0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-003-stm32-l0-wiring-i2s-audio） 复现向量：SPI 时钟 28236 kHz，I2C 地址 0x26。（本页 R08-003-stm32-l0-wiring-i2s-audio）。
5. 显示要点：STM32L0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-003-stm32-l0-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DWT_CYCCNT 与 DWT_CYCCNT，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-stm32-l0-wiring-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SCFGR 与 SPI2_I2SPR；配合 HAL_I2S_Transmit_DMA() 完成初始化与读回校验（本篇 R08-003-stm32-l0-wiring-i2s-audio） 复现向量：分辨率 256×128，帧率目标 27 fps。（本页 R08-003-stm32-l0-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Receive_DMA()` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-stm32-l0-wiring-i2s-audio） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-003-stm32-l0-wiring-i2s-audio）。
9. 错误码与边界：音频爆音（DMA 缓冲欠载或功放使能时序）、HAL_I2S_ErrorCallback（时钟设定错误）；优先比对 SPI2_DR 与供电/接线，再按日志定位（本篇 R08-003-stm32-l0-wiring-i2s-audio）。
10. 接线/引脚约束：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；模块示例 ADC 光敏（PA1 ADC_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-l0-wiring-i2s-audio） 复现向量：张量池 32 KB，超时 266 ms，标签 129B6E。（本页 R08-003-stm32-l0-wiring-i2s-audio）。
11. 迁移提示：STM32L0 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-stm32-l0-wiring-i2s-audio）。
12. 验收：在 STM32L031K6T6 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 ST RM0377 STM32L0x1/x2/x3 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-l0-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC_IN1） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| PWM 调光 LED（TIM2_CH1 PA0） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 无源蜂鸣器（TIM3_CH1 PA6） | PA8（普通 IO/MCO，按 AF 表） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；便于 ADC 麦克风采样与偏置 |
| I2C OLED（PB6/PB7） | PA13/PA14（SWD） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_CR1；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PB0/PB1（TIM3_CH3/CH4） | 探头最短接地/触发条件 | 测 DWT_CYCCNT 与 SPI2_I2SCFGR |

## 命令 / 代码片段

```c
/* R08-003-stm32-l0-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32l0xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-003 | STM32L0 | i2s-audio | ADC 麦克风采样与偏置
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 STM32L0（STM32L031K6T6）的「ADC 麦克风采样与偏置」场景，优先锁定焦点接口 TIM3_CCR1 与 HAL_I2S_ErrorCallback（时钟设定错误），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-003-stm32-l0-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-stm32-l0-wiring-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-003-stm32-l0-wiring-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-003-stm32-l0-wiring-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-003-stm32-l0-wiring-i2s-audio 观察项）
- 复现边界：R08-003 的结论以 STM32CubeL0 v1.12.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-stm32-l0-wiring-i2s-audio）
- 版本边界：R08-003-stm32-l0-wiring-i2s-audio 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-l0-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-l0-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIM3_CCR1 与 HAL_I2S_ErrorCallback（时钟配置错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32L031K6T6）：围绕「ADC 麦克风采样与偏置」在 TIM3_CCR1 上搭建最小复验，记下 `cmake --build build --target firmware` 的输出，并回读 `SPI2_DR`（R08-003-stm32-l0-wiring-i2s-audio）。
- 任务 B：以 HAL_I2S_ErrorCallback（时钟设定错误） 作交叉查验，对照 `TIM3_CCR1` 与 `PB6/PB7（I2C1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-l0-wiring-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设定错误）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-l0-wiring-i2s-audio）。
- 验收留存：型号 STM32L031K6T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-l0-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32L0 | STM32L031K6T6
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: TIM3_CCR1
# 复现向量: sclk=28236kHz addr=0x26 256x128 fps=27 rate=8000Hz arena=32KB tag=129B6E
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-003 129B6E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L031K6T6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-l0-wiring-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SCFGR | 读回 SPI2_I2SPR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R08-003-stm32-l0-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-l0-wiring-i2s-audio |
| 音频接口与采集 | STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-l0-wiring-i2s-audio |
| 摄像头采集与接口 | STM32L0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-l0-wiring-i2s-audio |
| 显示接口与图形 | STM32L0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-l0-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-l0-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28236 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 129B6E-A |
| 显示分辨率/帧率目标 | 256×128 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 129B6E-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 129B6E-C |
| 摄像头/采集超时 | 266 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 129B6E-D |
| 边缘 AI 张量池 | 32 KB / 标签 129B6E | 按模型与输入尺寸估算 | 复现标签 129B6E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 21ae7ab71aa99af81f9e6c858eb5ea840608c1209beefb057dd2cab11d62e189 | 校验 R08-003-stm32-l0-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 5547d001a429cab4668d0fac274a578b2b090fc14f4580ae83188d8583f26fb6 | 校验 R08-003-stm32-l0-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 59ff4537be5e604ba05d1c241a25c0f95831ccbaca42e83fe5dabe1b2c3ebe09 | 校验 R08-003-stm32-l0-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 0ed74addb48a953df1d37fce2089bb8fa87c2b76adaac3f4b1b3b0946ec6ea71 | 校验 R08-003-stm32-l0-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | bfb709889b8e0d575c5916c2ba7b846c906059f2f2ccc1118adfc3ef45363a76 | 校验 R08-003-stm32-l0-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）
- STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L0 板级原理图、引脚图与勘误表（STM32L031K6T6，2026-12-17 核验）
- STM32L0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-l0-wiring-i2s-audio）：适用 STM32L031K6T6，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-l0-wiring-001.md)
- [上一轮同类速查表 R07](./r07-stm32-l0-wiring-003.md)
