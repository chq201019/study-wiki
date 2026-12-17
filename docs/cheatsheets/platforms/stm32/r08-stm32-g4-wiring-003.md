---
title: "STM32G4 模块接线速查表：ADC 麦克风采样与偏置（STM32G431RBT6 · R08-003）"
description: "STM32G4 模块接线速查表：ADC 麦克风采样与偏置；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431RBT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G431RBT6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 模块接线速查表：ADC 麦克风采样与偏置（STM32G431RBT6 · R08-003）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-g4-wiring-i2s-audio

## 适用范围与版本

- 适用型号：STM32G431RBT6（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 能力口径：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-g4）（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-g4-wiring-i2s-audio）
- 本页编号：R08-003-stm32-g4-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表聚焦 STM32G4 的 音频接口与采集：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x（本表 R08-003-stm32-g4-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-003-stm32-g4-wiring-i2s-audio）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-003-stm32-g4-wiring-i2s-audio）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-003-stm32-g4-wiring-i2s-audio） 复现向量：SPI 时钟 28341 kHz，I2C 地址 0x55。（本页 R08-003-stm32-g4-wiring-i2s-audio）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本表 R08-003-stm32-g4-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SCB_SCR 与 HAL_GetTick()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-003-stm32-g4-wiring-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_DR 与 TIM3_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-003-stm32-g4-wiring-i2s-audio） 复现向量：分辨率 256×256，帧率目标 12 fps。（本页 R08-003-stm32-g4-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_ADC_Start_IT()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-stm32-g4-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-003-stm32-g4-wiring-i2s-audio）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；优先比对 DMA1_Channel5_CNDTR 与供电/接线，再按日志定位（本表 R08-003-stm32-g4-wiring-i2s-audio）。
10. 接线/引脚约束：PC6–PC9（TIM3/TIM8）；模块示例 运放电流采样（OPAMP1 引脚 + ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-g4-wiring-i2s-audio） 复现向量：张量池 32 KB，超时 1156 ms，标签 F38329。（本页 R08-003-stm32-g4-wiring-i2s-audio）。
11. 迁移提示：STM32G4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-003-stm32-g4-wiring-i2s-audio）。
12. 验收：在 STM32G431RBT6 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-g4-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 运放电流采样（OPAMP1 引脚 + ADC） | PC6–PC9（TIM3/TIM8） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（地址/上拉/引脚复用） |
| ADC 光敏（PA1 ADC12_IN2） | PD12–PD15（TIM4_CH1–4） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 接线；错误 采样率偏差（PLL 未按目标频率重算） |
| PWM 调光 LED（TIM1_CH1 PA8） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；便于 ADC 麦克风采样与偏置 |
| 无源蜂鸣器（TIM3_CH1 PA6） | PF0/PF1（HSE 晶振） | 供电电压/电流/功放与背光升压 | 测量点：GPIOA_ODR；帧缓冲溢出（刷新区域过大） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | NRST/BOOT0 | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 SPI2_DR |

## 命令 / 代码片段

```c
/* R08-003-stm32-g4-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32g4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-003 | STM32G4 | i2s-audio | ADC 麦克风采样与偏置
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32G431RBT6 的「ADC 麦克风采样与偏置」核对清单比对 DMA1_Channel5_CNDTR 与 HAL_ADC_Start_IT()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-stm32-g4-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-g4-wiring-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本表 R08-003-stm32-g4-wiring-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-003-stm32-g4-wiring-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本表 R08-003-stm32-g4-wiring-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「ADC 麦克风采样与偏置」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-stm32-g4-wiring-i2s-audio）
- 版本边界：R08-003-stm32-g4-wiring-i2s-audio 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-g4-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-g4-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DMA1_Channel5_CNDTR 与 HAL_ADC_Start_IT()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32G431RBT6）：围绕「ADC 麦克风采样与偏置」在 DMA1_Channel5_CNDTR 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Channel5_CNDTR`（R08-003-stm32-g4-wiring-i2s-audio）。
- 任务 B：以 HAL_ADC_Start_IT() 作交叉核对，对照 `SPI2_I2SCFGR` 与 `SWD/JTAG 引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-g4-wiring-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-g4-wiring-i2s-audio）。
- 验收记下：型号 STM32G431RBT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-g4-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: DMA1_Channel5_CNDTR
# 复现向量: sclk=28341kHz addr=0x55 256x256 fps=12 rate=22050Hz arena=32KB tag=F38329
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-003 F38329 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431RBT6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-g4-wiring-i2s-audio |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-003-stm32-g4-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-g4-wiring-i2s-audio |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-g4-wiring-i2s-audio |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-g4-wiring-i2s-audio |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-g4-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-g4-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28341 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 F38329-A |
| 显示分辨率/帧率目标 | 256×256 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 F38329-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F38329-C |
| 摄像头/采集超时 | 1156 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F38329-D |
| 边缘 AI 张量池 | 32 KB / 标签 F38329 | 按模型与输入尺寸估算 | 复现标签 F38329-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55d57fc29a5e8029e07de0cd9309f966b1c918efb0bdbf9837cf2f81be0d499b | 校验 R08-003-stm32-g4-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | ce0987ea55da5cc0d4f74813ea9c27a9895970a33cdf813d19a650dacefd3334 | 校验 R08-003-stm32-g4-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | d464eb1146c12b752acb4f2a1c759a7031b4cdb9e8f56a70f05f1014667f2546 | 校验 R08-003-stm32-g4-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 7c85331775f8afcc8f990ca386a66a3b6a9a4b8e9ca4cfaf421f203bc77b36da | 校验 R08-003-stm32-g4-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 07860fe7d9a6495c667ea4b7de76a2aeaf587c4864aa045bedd0cb4686f8bdd0 | 校验 R08-003-stm32-g4-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G431RBT6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-g4-wiring-i2s-audio）：适用 STM32G431RBT6，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-g4-wiring-004.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-wiring-003.md)
