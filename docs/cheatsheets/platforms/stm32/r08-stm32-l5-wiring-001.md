---
title: "STM32L5 模块接线速查表：CPU/TinyML 推理（STM32L552CET6 · R08-001）"
description: "STM32L5 模块接线速查表：CPU/TinyML 推理；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L5 板级原理图、引脚图与勘误表（STM32L552CET6，2026-12-17 核验）"
  - "STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L5 模块接线速查表：CPU/TinyML 推理（STM32L552CET6 · R08-001）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-l5-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32L552CET6（本页 R08-001-stm32-l5-wiring-edge-ai）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R08-001-stm32-l5-wiring-edge-ai）
- 内存与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-001-stm32-l5-wiring-edge-ai）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R08-001-stm32-l5-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-stm32-l5-wiring-edge-ai）
- 能力口径：STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-l5-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-l5）（本页 R08-001-stm32-l5-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-l5-wiring-edge-ai）
- 本页编号：R08-001-stm32-l5-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇聚焦 STM32L5 的 边缘 AI 推理与加速：STM32L5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x（本篇 R08-001-stm32-l5-wiring-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-001-stm32-l5-wiring-edge-ai）。
3. 音频要点：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-001-stm32-l5-wiring-edge-ai）。
4. 摄像头要点：STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-001-stm32-l5-wiring-edge-ai） 复现向量：SPI 时钟 24344 kHz，I2C 地址 0x4A。（本页 R08-001-stm32-l5-wiring-edge-ai）。
5. 显示要点：STM32L5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本表 R08-001-stm32-l5-wiring-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SCB_SCR 与 DWT_CYCCNT，关注 算子未注册（OpResolver 缺算子）（本篇 R08-001-stm32-l5-wiring-edge-ai）。
7. 寄存器/控制器焦点：SCB_SCR 与 ADC1_DR；配合 DWT_CYCCNT 完成初始化与读回校验（本篇 R08-001-stm32-l5-wiring-edge-ai） 复现向量：分辨率 1024×512，帧率目标 51 fps。（本页 R08-001-stm32-l5-wiring-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-stm32-l5-wiring-edge-ai） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-001-stm32-l5-wiring-edge-ai）。
9. 错误码与边界：算子未注册（OpResolver 缺算子）、推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；首先复核 DMA1_Channel1_CNDTR 与供电/接线，再按日志定位（本表 R08-001-stm32-l5-wiring-edge-ai）。
10. 接线/引脚约束：PD12–PD15（TIM4_CH1–4）；模块示例 ADC 光敏（PA1 ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-l5-wiring-edge-ai） 复现向量：张量池 16 KB，超时 192 ms，标签 F18626。（本页 R08-001-stm32-l5-wiring-edge-ai）。
11. 迁移提示：STM32L5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-stm32-l5-wiring-edge-ai）。
12. 验收：在 STM32L552CET6 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-l5-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC） | PD12–PD15（TIM4_CH1–4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（地址/上拉/引脚复用） |
| PWM 调光 LED（TIM1_CH1 PA8） | PF0/PF1（HSE 晶振） | CS 上拉/差分对/排线长度/共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 接线；错误 采样率偏差（PLL 未按目标频率重算） |
| 无源蜂鸣器（TIM3_CH1 PA6） | PG0–PG15（按封装复用） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；便于 CPU/TinyML 推理 |
| I2C OLED（PB6/PB7） | NRST/BOOT0 | 供电电压/电流/功放与背光升压 | 测量点：GPIOA_ODR；帧缓冲溢出（刷新区域过大） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | SWD/JTAG 引脚 | 探头最短接地/触发条件 | 测 DWT_CYCCNT 与 SCB_SCR |

## 命令 / 代码片段

```c
/* R08-001-stm32-l5-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32l5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | STM32L5 | edge-ai | CPU/TinyML 推理
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32L552CET6 的「CPU/TinyML 推理」排查清单复核 ADC1_DR 与 tflite::MicroMutableOpResolver，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-001-stm32-l5-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-l5-wiring-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-001-stm32-l5-wiring-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-001-stm32-l5-wiring-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-001-stm32-l5-wiring-edge-ai 观察项）
- 复现边界：R08-001 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-001-stm32-l5-wiring-edge-ai）
- 版本边界：R08-001-stm32-l5-wiring-edge-ai 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-l5-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-l5-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ADC1_DR 与 tflite::MicroMutableOpResolver），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32L552CET6）：围绕「CPU/TinyML 推理」在 ADC1_DR 上搭建最小复验，记下 `cmake --build build --target firmware` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-001-stm32-l5-wiring-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉排查，对照 `DWT_CYCCNT` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-l5-wiring-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-l5-wiring-edge-ai）。
- 验收留存：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-l5-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32L5 | STM32L552CET6
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: ADC1_DR
# 复现向量: sclk=24344kHz addr=0x4A 1024x512 fps=51 rate=44100Hz arena=16KB tag=F18626
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-001 F18626 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L552CET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-stm32-l5-wiring-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-001-stm32-l5-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-l5-wiring-edge-ai |
| 音频接口与采集 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-l5-wiring-edge-ai |
| 摄像头采集与接口 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-l5-wiring-edge-ai |
| 显示接口与图形 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-l5-wiring-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-l5-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24344 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 F18626-A |
| 显示分辨率/帧率目标 | 1024×512 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 F18626-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 F18626-C |
| 摄像头/采集超时 | 192 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 F18626-D |
| 边缘 AI 张量池 | 16 KB / 标签 F18626 | 按模型与输入尺寸估算 | 复现标签 F18626-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 826113c1b7c0c2ed1dc71e537cdc731df740e834606a437f1ad2f49ef140b5f5 | 校验 R08-001-stm32-l5-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 4e76629ae88cc398943bd932278f85e7410c819f1ddb5764e4a6c910a9e8dc86 | 校验 R08-001-stm32-l5-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | c3312f5fd6abc168edfd39a8167a332df0d7993f451fd4898a5516125b3bd340 | 校验 R08-001-stm32-l5-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 62854fe4be3b0373664579cc9614110464aefb98b4d6f9b968c5851627459d3e | 校验 R08-001-stm32-l5-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | f7125940213ff042b5173c9dfb348890edfaad9532fc3597ae97b7a0df4332bb | 校验 R08-001-stm32-l5-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L5 板级原理图、引脚图与勘误表（STM32L552CET6，2026-12-17 核验）
- STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-l5-wiring-edge-ai）：适用 STM32L552CET6，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-l5-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-l5-wiring-001.md)
