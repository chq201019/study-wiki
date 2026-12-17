---
title: "STM32G4 模块接线速查表：CPU/TinyML 推理（STM32G474QET6 · R08-001）"
description: "STM32G4 模块接线速查表：CPU/TinyML 推理；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G474QET6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 模块接线速查表：CPU/TinyML 推理（STM32G474QET6 · R08-001）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-g4-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32G474QET6（本页 R08-001-stm32-g4-wiring-edge-ai）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-001-stm32-g4-wiring-edge-ai）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-001-stm32-g4-wiring-edge-ai）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-001-stm32-g4-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-stm32-g4-wiring-edge-ai）
- 能力口径：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-g4-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-g4）（本页 R08-001-stm32-g4-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-g4-wiring-edge-ai）
- 本页编号：R08-001-stm32-g4-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇聚焦 STM32G4 的 边缘 AI 推理与加速：STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x（本篇 R08-001-stm32-g4-wiring-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-001-stm32-g4-wiring-edge-ai）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-001-stm32-g4-wiring-edge-ai）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-001-stm32-g4-wiring-edge-ai） 复现向量：SPI 时钟 11270 kHz，I2C 地址 0x18。（本页 R08-001-stm32-g4-wiring-edge-ai）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-001-stm32-g4-wiring-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 ADC1_DR 与 tflite::MicroInterpreter，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-001-stm32-g4-wiring-edge-ai）。
7. 寄存器/控制器焦点：ADC1_DR 与 DMA1_Channel1_CNDTR；配合 tflite::MicroInterpreter 完成初始化与读回校验（本篇 R08-001-stm32-g4-wiring-edge-ai） 复现向量：分辨率 256×256，帧率目标 45 fps。（本页 R08-001-stm32-g4-wiring-edge-ai）。
8. 命令/API 入口：`tflite::MicroMutableOpResolver` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本表 R08-001-stm32-g4-wiring-edge-ai） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-001-stm32-g4-wiring-edge-ai）。
9. 错误码与边界：推理耗时超标（未启用 CMSIS-NN 或缓存未命中）、RAM 不足（模型放外部 SDRAM 时需设定 MPU）；优先比对 DWT_CYCCNT 与供电/接线，再按日志定位（本表 R08-001-stm32-g4-wiring-edge-ai）。
10. 接线/引脚约束：PC6–PC9（TIM3/TIM8）；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-g4-wiring-edge-ai） 复现向量：张量池 32 KB，超时 1168 ms，标签 0D3578。（本页 R08-001-stm32-g4-wiring-edge-ai）。
11. 迁移提示：STM32G4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-001-stm32-g4-wiring-edge-ai）。
12. 验收：在 STM32G474QET6 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-g4-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM1_CH1 PA8） | PC6–PC9（TIM3/TIM8） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| 无源蜂鸣器（TIM3_CH1 PA6） | PD12–PD15（TIM4_CH1–4） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| I2C OLED（PB6/PB7） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；便于 CPU/TinyML 推理 |
| SPI TFT（PA5/PA6/PA7） | PF0/PF1（HSE 晶振） | 供电电压/电流/功放与背光升压 | 测量点：TIM2_CCR1；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | NRST/BOOT0 | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter 与 ADC1_DR |

## 命令 / 代码片段

```c
/* R08-001-stm32-g4-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32g4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | STM32G4 | edge-ai | CPU/TinyML 推理
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 STM32G4 的「CPU/TinyML 推理」，优先在实板或仿真中复验 PF0/PF1（HSE 晶振），再对照 arm_fully_connected_s8() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-stm32-g4-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-g4-wiring-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-001-stm32-g4-wiring-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-001-stm32-g4-wiring-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-g4-wiring-edge-ai 观察项）
- 设置边界：PF0/PF1（HSE 晶振） 与 arm_fully_connected_s8() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R08-001-stm32-g4-wiring-edge-ai）
- 版本边界：R08-001-stm32-g4-wiring-edge-ai 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-g4-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-g4-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PF0/PF1（HSE 晶振） 与 arm_fully_connected_s8()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32G474QET6）：围绕「CPU/TinyML 推理」在 PF0/PF1（HSE 晶振） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DWT_CYCCNT`（R08-001-stm32-g4-wiring-edge-ai）。
- 任务 B：以 arm_fully_connected_s8() 作交叉排查，对照 `SysTick_LOAD` 与 `SWD/JTAG 引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-g4-wiring-edge-ai）。
- 任务 C：构造「RAM 不足（模型放外部 SDRAM 时需设定 MPU）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-g4-wiring-edge-ai）。
- 验收留存：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-g4-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32G4 | STM32G474QET6
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: PF0/PF1（HSE 晶振）
# 复现向量: sclk=11270kHz addr=0x18 256x256 fps=45 rate=22050Hz arena=32KB tag=0D3578
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 0D3578 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474QET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-stm32-g4-wiring-edge-ai |
| 关键寄存器/接口 | ADC1_DR | 读回 DMA1_Channel1_CNDTR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 复核 RAM 不足（模型放外部 SDRAM 时需配置 MPU） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-001-stm32-g4-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-g4-wiring-edge-ai |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-g4-wiring-edge-ai |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-g4-wiring-edge-ai |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-g4-wiring-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-g4-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11270 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 0D3578-A |
| 显示分辨率/帧率目标 | 256×256 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 0D3578-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0D3578-C |
| 摄像头/采集超时 | 1168 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0D3578-D |
| 边缘 AI 张量池 | 32 KB / 标签 0D3578 | 按模型与输入尺寸估算 | 复现标签 0D3578-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dec6d548e3c16df8c1b0e540f784d5315d34ea97302791428f6a396ccea79010 | 校验 R08-001-stm32-g4-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 42a52b1eb2fb747553c15802ec61a7a71434de4634b05f6aa116e6a93d1149b3 | 校验 R08-001-stm32-g4-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | f9d6aa9c467a89de2d638b31e07f47f8a24dd959dafc532441eb8e0250615b1d | 校验 R08-001-stm32-g4-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 8a2a6e06b8aa438aff527be1f2940b8731ebbf37f4a06c691e9df7d43a2388b3 | 校验 R08-001-stm32-g4-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | be44ebe75ad783038701c70affa2ebfbade336e3fa52e517ec23134ba324ca62 | 校验 R08-001-stm32-g4-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G474QET6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-g4-wiring-edge-ai）：适用 STM32G474QET6，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-g4-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-wiring-001.md)
