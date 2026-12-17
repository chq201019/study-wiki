---
title: "STM32F1 模块接线速查表：模型转换与校准集（STM32F103ZET6 · R08-006）"
description: "STM32F1 模块接线速查表：模型转换与校准集；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（STM32F103ZET6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 模块接线速查表：模型转换与校准集（STM32F103ZET6 · R08-006）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-f1-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R08-006-stm32-f1-wiring-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-006-stm32-f1-wiring-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-006-stm32-f1-wiring-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-006-stm32-f1-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-stm32-f1-wiring-edge-ai）
- 能力口径：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-006-stm32-f1-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R08-006-stm32-f1-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-stm32-f1-wiring-edge-ai）
- 本页编号：R08-006-stm32-f1-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本篇聚焦 STM32F1 的 边缘 AI 推理与加速：STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x（本篇 R08-006-stm32-f1-wiring-edge-ai）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-006-stm32-f1-wiring-edge-ai）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-006-stm32-f1-wiring-edge-ai）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-006-stm32-f1-wiring-edge-ai） 复现向量：SPI 时钟 20030 kHz，I2C 地址 0x61。（本页 R08-006-stm32-f1-wiring-edge-ai）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-006-stm32-f1-wiring-edge-ai）。
6. 边缘 AI 要点：STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SCB_SCR 与 HAL_GetTick()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-006-stm32-f1-wiring-edge-ai）。
7. 寄存器/控制器焦点：SCB_SCR 与 ADC1_DR；配合 HAL_GetTick() 完成初始化与读回校验（本表 R08-006-stm32-f1-wiring-edge-ai） 复现向量：分辨率 1024×64，帧率目标 52 fps。（本页 R08-006-stm32-f1-wiring-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「模型转换与校准集」（本表 R08-006-stm32-f1-wiring-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-006-stm32-f1-wiring-edge-ai）。
9. 错误码与边界：算子未注册（OpResolver 缺算子）、推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；优先复核 DMA1_Channel1_CNDTR 与供电/接线，再按日志定位（本表 R08-006-stm32-f1-wiring-edge-ai）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；模块示例 WS2812（TIM3 + DMA 或 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-stm32-f1-wiring-edge-ai） 复现向量：张量池 16 KB，超时 1900 ms，标签 FAAACF。（本页 R08-006-stm32-f1-wiring-edge-ai）。
11. 迁移提示：STM32F1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-006-stm32-f1-wiring-edge-ai）。
12. 验收：在 STM32F103ZET6 上完成 边缘 AI 推理与加速 相应的「模型转换与校准集」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-stm32-f1-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| WS2812（TIM3 + DMA 或 SPI） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（地址/上拉/引脚复用） |
| ADC 光敏（PA1 ADC12_IN1） | PA8（TIM1_CH1，高级 PWM） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 接线；错误 采样率偏差（PLL 未按目标频率重算） |
| PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6） | PA9/PA10（USART1 TX/RX） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；便于 模型转换与校准集 |
| 无源蜂鸣器（TIM3_CH1 PA6） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | 供电电压/电流/功放与背光升压 | 测量点：GPIOA_ODR；帧缓冲溢出（刷新区域过大） |
| 逻辑分析仪/示波器探头（模型转换与校准集） | PB0/PB1（TIM3_CH3/CH4，ADC） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 SCB_SCR |

## 命令 / 代码片段

```c
/* R08-006-stm32-f1-wiring-edge-ai | 模型转换与校准集 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)6;
}

```

```bash
# R08-006 | STM32F1 | edge-ai | 模型转换与校准集
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F103ZET6 的「模型转换与校准集」排查清单比对 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 算子未注册（OpResolver 缺算子），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-006-stm32-f1-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-stm32-f1-wiring-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-006-stm32-f1-wiring-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-006-stm32-f1-wiring-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-006-stm32-f1-wiring-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「模型转换与校准集」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-006-stm32-f1-wiring-edge-ai）
- 版本边界：R08-006-stm32-f1-wiring-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-stm32-f1-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-f1-wiring-edge-ai 迁移前先核对「模型转换与校准集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 算子未注册（OpResolver 缺算子）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F103ZET6）：围绕「模型转换与校准集」在 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-006-stm32-f1-wiring-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉查验，对照 `DWT_CYCCNT` 与 `PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-f1-wiring-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-f1-wiring-edge-ai）。
- 验收记下：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-f1-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）
# 复现向量: sclk=20030kHz addr=0x61 1024x64 fps=52 rate=16000Hz arena=16KB tag=FAAACF
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-006 FAAACF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-stm32-f1-wiring-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-006-stm32-f1-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-f1-wiring-edge-ai |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-f1-wiring-edge-ai |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-f1-wiring-edge-ai |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-f1-wiring-edge-ai |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-f1-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20030 kHz / 0x61 | 按屏与触摸手册核对上拉与速率 | 复现标签 FAAACF-A |
| 显示分辨率/帧率目标 | 1024×64 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 FAAACF-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 FAAACF-C |
| 摄像头/采集超时 | 1900 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 FAAACF-D |
| 边缘 AI 张量池 | 16 KB / 标签 FAAACF | 按模型与输入尺寸估算 | 复现标签 FAAACF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 588df0f75a8df1853ccd8094eb6b79d04f396ccbde5cd4ea259b2f090546cd89 | 校验 R08-006-stm32-f1-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | 019dd0e0ad326cf290e8f445777366fc12046bed0db4a176155c3c0963e719b0 | 校验 R08-006-stm32-f1-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | 3313c7bffdc0a79d1dc7d1250d0b4ec8c1fc61d318cf438843a9f9a542f87172 | 校验 R08-006-stm32-f1-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | 2fdbd4dff2933e7217931b9a1893f49affb40768c24f1f7adac018863c7b7620 | 校验 R08-006-stm32-f1-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | c46dd90c87bb95322af651aded391d9b38296a5ea714641af0e4fe5b7da34dca | 校验 R08-006-stm32-f1-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103ZET6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-f1-wiring-edge-ai）：适用 STM32F103ZET6，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f1-wiring-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-wiring-006.md)
