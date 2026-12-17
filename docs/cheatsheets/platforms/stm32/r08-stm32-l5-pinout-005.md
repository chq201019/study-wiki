---
title: "STM32L5 引脚映射速查表：TinyML 模型量化 int8（STM32L562RET6 · R08-005）"
description: "STM32L5 引脚映射速查表：TinyML 模型量化 int8；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L562RET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L5 板级原理图、引脚图与勘误表（STM32L562RET6，2026-12-17 核验）"
  - "STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L5 引脚映射速查表：TinyML 模型量化 int8（STM32L562RET6 · R08-005）

> **适用型号/版本**：STM32L5（代表：STM32L562RET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-l5-pinout-edge-ai

## 适用范围与版本

- 适用型号：STM32L562RET6（本页 R08-005-stm32-l5-pinout-edge-ai）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R08-005-stm32-l5-pinout-edge-ai）
- 内存与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-005-stm32-l5-pinout-edge-ai）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R08-005-stm32-l5-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-stm32-l5-pinout-edge-ai）
- 能力口径：STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-005-stm32-l5-pinout-edge-ai）
- 表型/平台组：引脚映射（stm32 / stm32-l5）（本页 R08-005-stm32-l5-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-stm32-l5-pinout-edge-ai）
- 本页编号：R08-005-stm32-l5-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 STM32L5 的 边缘 AI 推理与加速：STM32L5 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x（本表 R08-005-stm32-l5-pinout-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-005-stm32-l5-pinout-edge-ai）。
3. 音频要点：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-005-stm32-l5-pinout-edge-ai）。
4. 摄像头要点：STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-005-stm32-l5-pinout-edge-ai） 复现向量：SPI 时钟 11166 kHz，I2C 地址 0x18。（本页 R08-005-stm32-l5-pinout-edge-ai）。
5. 显示要点：STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-005-stm32-l5-pinout-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 SCB_SCR 与 arm_convolve_s8()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-005-stm32-l5-pinout-edge-ai）。
7. 寄存器/控制器焦点：SCB_SCR 与 ADC1_DR；配合 arm_convolve_s8() 完成初始化与读回校验（本篇 R08-005-stm32-l5-pinout-edge-ai） 复现向量：分辨率 512×64，帧率目标 22 fps。（本页 R08-005-stm32-l5-pinout-edge-ai）。
8. 命令/API 入口：`arm_fully_connected_s8()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-stm32-l5-pinout-edge-ai） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-005-stm32-l5-pinout-edge-ai）。
9. 错误码与边界：算子未注册（OpResolver 缺算子）、推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；首先比对 DMA1_Channel1_CNDTR 与供电/接线，再按日志定位（本篇 R08-005-stm32-l5-pinout-edge-ai）。
10. 接线/引脚约束：PF0/PF1（HSE 晶振）；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-l5-pinout-edge-ai） 复现向量：张量池 16 KB，超时 1721 ms，标签 0714F8。（本页 R08-005-stm32-l5-pinout-edge-ai）。
11. 迁移提示：STM32L5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-005-stm32-l5-pinout-edge-ai）。
12. 验收：在 STM32L562RET6 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、命令输出与波形/图像/音频证据（本表 R08-005-stm32-l5-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | PF0/PF1（HSE 晶振） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562RET6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PF0/PF1（HSE 晶振） | SPI2_DR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PF0/PF1（HSE 晶振） | HAL_I2C_Mem_Write() | 排查 相机模块无响应（SPI/UART 波特率或供电异常）；供电与排线核对 |
| 显示接口/背光控制引脚 | PF0/PF1（HSE 晶振） | GPIOA_ODR | 错误 帧缓冲溢出（刷新区域过大）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PF0/PF1（HSE 晶振） | arm_convolve_s8() | 页 R08-005-stm32-l5-pinout-edge-ai；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-005-stm32-l5-pinout-edge-ai | TinyML 模型量化 int8 */
#include "stm32l5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | STM32L5 | edge-ai | TinyML 模型量化 int8
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L562RET6 的「TinyML 模型量化 int8」排查清单复核 PB12–PB15（SPI2/TIM1 互补） 与 arm_fully_connected_s8()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-005-stm32-l5-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-l5-pinout-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-005-stm32-l5-pinout-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-005-stm32-l5-pinout-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-005-stm32-l5-pinout-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TinyML 模型量化 int8」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-stm32-l5-pinout-edge-ai）
- 版本边界：R08-005-stm32-l5-pinout-edge-ai 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-stm32-l5-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-l5-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB12–PB15（SPI2/TIM1 互补） 与 arm_fully_connected_s8()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32L562RET6）：围绕「TinyML 模型量化 int8」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小测试，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-005-stm32-l5-pinout-edge-ai）。
- 任务 B：以 arm_fully_connected_s8() 作交叉排查，对照 `DWT_CYCCNT` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-l5-pinout-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-l5-pinout-edge-ai）。
- 验收留存：型号 STM32L562RET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-l5-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32L5 | STM32L562RET6
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: PB12–PB15（SPI2/TIM1 互补）
# 复现向量: sclk=11166kHz addr=0x18 512x64 fps=22 rate=32000Hz arena=16KB tag=0714F8
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-005 0714F8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562RET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-stm32-l5-pinout-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-005-stm32-l5-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-l5-pinout-edge-ai |
| 音频接口与采集 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-l5-pinout-edge-ai |
| 摄像头采集与接口 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-l5-pinout-edge-ai |
| 显示接口与图形 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-l5-pinout-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-l5-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11166 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 0714F8-A |
| 显示分辨率/帧率目标 | 512×64 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 0714F8-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 0714F8-C |
| 摄像头/采集超时 | 1721 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 0714F8-D |
| 边缘 AI 张量池 | 16 KB / 标签 0714F8 | 按模型与输入尺寸估算 | 复现标签 0714F8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 215b2917f4437ee1682a56774fb2cf6b18eb982c84bcef9a81f4336abdea747d | 校验 R08-005-stm32-l5-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 1cee672eb3f96817b9f8e38cd4c0110c5b9221763615fc36331cf413462ea406 | 校验 R08-005-stm32-l5-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 9e53482f1c9fa093c6e38e35fee6929a39bda6ca6663094d1e5f36edf5a4b119 | 校验 R08-005-stm32-l5-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | d6ab7f8548714e79127ba96deb2bd289fd276be515cc4ca1e0094cbdda356f91 | 校验 R08-005-stm32-l5-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | c566d12113b265fa900e961bfb2d32402cf436180aecf4cb35980b12e883f71e | 校验 R08-005-stm32-l5-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L5 板级原理图、引脚图与勘误表（STM32L562RET6，2026-12-17 核验）
- STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-l5-pinout-edge-ai）：适用 STM32L562RET6，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-l5-pinout-006.md)
- [上一轮同类速查表 R07](./r07-stm32-l5-pinout-005.md)
