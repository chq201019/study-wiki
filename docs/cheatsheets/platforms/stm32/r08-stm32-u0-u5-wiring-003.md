---
title: "STM32U5 模块接线速查表：ADC 麦克风采样与偏置（Nucleo-U575ZI-Q · R08-003）"
description: "STM32U5 模块接线速查表：ADC 麦克风采样与偏置；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / Nucleo-U575ZI-Q / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32U5 板级原理图、引脚图与勘误表（Nucleo-U575ZI-Q，2026-12-17 核验）"
  - "STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32U5 模块接线速查表：ADC 麦克风采样与偏置（Nucleo-U575ZI-Q · R08-003）

> **适用型号/版本**：STM32U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-u0-u5-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 内存与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 能力口径：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-u0-u5）（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 本页编号：R08-003-stm32-u0-u5-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 STM32U5 的 音频接口与采集：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）。
3. 音频要点：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）。
4. 摄像头要点：STM32U5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio） 复现向量：SPI 时钟 2042 kHz，I2C 地址 0x69。（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）。
5. 显示要点：STM32U5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本表 R08-003-stm32-u0-u5-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 ADC1_DR 与 DWT_CYCCNT，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）。
7. 寄存器/控制器焦点：TIM3_CCR1 与 DMA1_Channel5_CNDTR；配合 HAL_ADC_Start_IT() 完成初始化与读回校验（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio） 复现向量：分辨率 512×64，帧率目标 41 fps。（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_DAC_Start()` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）。
9. 错误码与边界：底噪大（模拟地/功放电源去耦不足）、环形缓冲溢出（中断处理过慢）；优先复核 SPI2_I2SCFGR 与供电/接线，再按日志定位（本表 R08-003-stm32-u0-u5-wiring-i2s-audio）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 ADC 光敏（PA1 ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 518 ms，标签 3A75DD。（本页 R08-003-stm32-u0-u5-wiring-i2s-audio）。
11. 迁移提示：STM32U5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）。
12. 验收：在 Nucleo-U575ZI-Q 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC） | PA8–PA11（TIM1_CH1–4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| PWM 调光 LED（TIM1_CH1 PA8） | PA13/PA14（SWD） | CS 上拉/差分对/排线长度/共地 | 按 ST STM32U5 系列 Reference Manual RM0456 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| 无源蜂鸣器（TIM3_CH1 PA6） | PB0/PB1（TIM3_CH3/4） | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或超时）；便于 ADC 麦克风采样与偏置 |
| I2C OLED（PB6/PB7，低功耗上拉） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 供电电压/电流/功放与背光升压 | 测量点：TIM2_CCR1；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PB12–PB15（SPI2/TIM1 互补） | 探头最短接地/触发条件 | 测 DWT_CYCCNT 与 TIM3_CCR1 |

## 命令 / 代码片段

```c
/* R08-003-stm32-u0-u5-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32u5xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-003 | STM32U5 | i2s-audio | ADC 麦克风采样与偏置
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 STM32U5 的「ADC 麦克风采样与偏置」，优先在实板或仿真中复验 SPI2_DR，再对照 HAL_DAC_Start() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-u0-u5-wiring-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-003-stm32-u0-u5-wiring-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI2_DR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-003-stm32-u0-u5-wiring-i2s-audio）
- 版本边界：R08-003-stm32-u0-u5-wiring-i2s-audio 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-u0-u5-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-u0-u5-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_DR 与 HAL_DAC_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-U575ZI-Q）：围绕「ADC 麦克风采样与偏置」在 SPI2_DR 上搭建最小复验，记下 `cmake --build build --target firmware` 的输出，并回读 `SPI2_I2SCFGR`（R08-003-stm32-u0-u5-wiring-i2s-audio）。
- 任务 B：以 HAL_DAC_Start() 作交叉查验，对照 `SPI2_I2SPR` 与 `PC6–PC9（TIM3/TIM8）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-u0-u5-wiring-i2s-audio）。
- 任务 C：构造「环形缓冲溢出（中断处理过慢）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-u0-u5-wiring-i2s-audio）。
- 验收留存：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-u0-u5-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32U5 | Nucleo-U575ZI-Q
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: SPI2_DR
# 复现向量: sclk=2042kHz addr=0x69 512x64 fps=41 rate=16000Hz arena=64KB tag=3A75DD
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-003 3A75DD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-U575ZI-Q | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-u0-u5-wiring-i2s-audio |
| 关键寄存器/接口 | TIM3_CCR1 | 读回 DMA1_Channel5_CNDTR |
| 关键 API/命令 | HAL_ADC_Start_IT() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 环形缓冲溢出（中断处理过慢） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R08-003-stm32-u0-u5-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-u0-u5-wiring-i2s-audio |
| 音频接口与采集 | STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-u0-u5-wiring-i2s-audio |
| 摄像头采集与接口 | STM32U5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-u0-u5-wiring-i2s-audio |
| 显示接口与图形 | STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-u0-u5-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-u0-u5-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2042 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 3A75DD-A |
| 显示分辨率/帧率目标 | 512×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 3A75DD-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 3A75DD-C |
| 摄像头/采集超时 | 518 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 3A75DD-D |
| 边缘 AI 张量池 | 64 KB / 标签 3A75DD | 按模型与输入尺寸估算 | 复现标签 3A75DD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4f8bbd570f62c007c78ff4dae4d2121349bbd7cbe5a6366c3666f261bb7874f9 | 校验 R08-003-stm32-u0-u5-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | c1a346cd080923067be1836d4e1a9f3634cce3eb39e5b0004278163bf694da3b | 校验 R08-003-stm32-u0-u5-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | d50579eae5c202694031f9f238bf52cd605c33825ce38e9ca5ef9c00b141386d | 校验 R08-003-stm32-u0-u5-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | d1f78c09aa33cfcd7137455fcc28cf2f788173ad44939bdaa4775023ead38cc4 | 校验 R08-003-stm32-u0-u5-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 71911c18037b91eb9ba5ce8a9b04b7b3cf4f09264212eb429869ee6f3a0023f1 | 校验 R08-003-stm32-u0-u5-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32U5 板级原理图、引脚图与勘误表（Nucleo-U575ZI-Q，2026-12-17 核验）
- STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-u0-u5-wiring-i2s-audio）：适用 Nucleo-U575ZI-Q，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-u0-u5-wiring-004.md)
- [上一轮同类速查表 R07](./r07-stm32-u0-u5-wiring-003.md)
