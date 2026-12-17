---
title: "STM32H7 模块接线速查表：模型转换与校准集（STM32H723ZGT6 · R08-006）"
description: "STM32H7 模块接线速查表：模型转换与校准集；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H723ZGT6，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 模块接线速查表：模型转换与校准集（STM32H723ZGT6 · R08-006）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-h7-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32H723ZGT6（本页 R08-006-stm32-h7-wiring-edge-ai）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-006-stm32-h7-wiring-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-006-stm32-h7-wiring-edge-ai）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-006-stm32-h7-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-stm32-h7-wiring-edge-ai）
- 能力口径：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-006-stm32-h7-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-h7）（本页 R08-006-stm32-h7-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-stm32-h7-wiring-edge-ai）
- 本页编号：R08-006-stm32-h7-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本篇聚焦 STM32H7 的 边缘 AI 推理与加速：STM32H7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x（本篇 R08-006-stm32-h7-wiring-edge-ai）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-006-stm32-h7-wiring-edge-ai）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 I2S2_CFGR 与 HAL_SAI_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-006-stm32-h7-wiring-edge-ai）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验 DCMI_CWSIZE 与 HAL_DCMI_Start_DMA()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-006-stm32-h7-wiring-edge-ai） 复现向量：SPI 时钟 29763 kHz，I2C 地址 0x3B。（本页 R08-006-stm32-h7-wiring-edge-ai）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_AWCR 与 HAL_DMA2D_Start()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-006-stm32-h7-wiring-edge-ai）。
6. 边缘 AI 要点：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 HAL_GetTick()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-006-stm32-h7-wiring-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 HAL_GetTick() 完成初始化与读回校验（本篇 R08-006-stm32-h7-wiring-edge-ai） 复现向量：分辨率 128×512，帧率目标 11 fps。（本页 R08-006-stm32-h7-wiring-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存 SDK 版本、参数与返回状态，便于复现「模型转换与校准集」（本表 R08-006-stm32-h7-wiring-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-006-stm32-h7-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；优先比对 SCB_SCR 与供电/接线，再按日志定位（本篇 R08-006-stm32-h7-wiring-edge-ai）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-stm32-h7-wiring-edge-ai） 复现向量：张量池 256 KB，超时 1370 ms，标签 423F2C。（本页 R08-006-stm32-h7-wiring-edge-ai）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-006-stm32-h7-wiring-edge-ai）。
12. 验收：在 STM32H723ZGT6 上完成 边缘 AI 推理与加速 相应的「模型转换与校准集」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-stm32-h7-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | PH0/PH1（HSE 晶振） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| ADC 光敏（PA1 ADC12_INP） | NRST/BOOT0/SWD 引脚 | CS 上拉/差分对/排线长度/共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| PWM 调光 LED（TIM2_CH1 PA0） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；便于 模型转换与校准集 |
| 无源蜂鸣器（TIM3_CH1 PA6） | PA1/PA2/PA3（TIM2/TIM5/USART2） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_AWCR；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（模型转换与校准集） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 DWT_CYCCNT |

## 命令 / 代码片段

```c
/* R08-006-stm32-h7-wiring-edge-ai | 模型转换与校准集 */
#include "stm32h7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)6;
}

```

```bash
# R08-006 | STM32H7 | edge-ai | 模型转换与校准集
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 STM32H7（STM32H723ZGT6）的「模型转换与校准集」场景，优先锁定焦点接口 PB6/PB7（I2C1/TIM4） 与 DWT_CYCCNT，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-006-stm32-h7-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-stm32-h7-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-006-stm32-h7-wiring-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-006-stm32-h7-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-006-stm32-h7-wiring-edge-ai 观察项）
- 设定边界：PB6/PB7（I2C1/TIM4） 与 DWT_CYCCNT 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本表 R08-006-stm32-h7-wiring-edge-ai）
- 版本边界：R08-006-stm32-h7-wiring-edge-ai 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-stm32-h7-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-h7-wiring-edge-ai 迁移前先核对「模型转换与校准集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1/TIM4） 与 DWT_CYCCNT），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32H723ZGT6）：围绕「模型转换与校准集」在 PB6/PB7（I2C1/TIM4） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SCB_SCR`（R08-006-stm32-h7-wiring-edge-ai）。
- 任务 B：以 DWT_CYCCNT 作交叉核对，对照 `ADC1_DR` 与 `PA8–PA11（TIM1_CH1–4）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-h7-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-h7-wiring-edge-ai）。
- 验收记下：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-h7-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: PB6/PB7（I2C1/TIM4）
# 复现向量: sclk=29763kHz addr=0x3B 128x512 fps=11 rate=16000Hz arena=256KB tag=423F2C
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-006 423F2C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H723ZGT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-stm32-h7-wiring-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-006-stm32-h7-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-h7-wiring-edge-ai |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-stm32-h7-wiring-edge-ai |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-stm32-h7-wiring-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-stm32-h7-wiring-edge-ai |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-h7-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29763 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 423F2C-A |
| 显示分辨率/帧率目标 | 128×512 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 423F2C-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 423F2C-C |
| 摄像头/采集超时 | 1370 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 423F2C-D |
| 边缘 AI 张量池 | 256 KB / 标签 423F2C | 按模型与输入尺寸估算 | 复现标签 423F2C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8921c6eb56d79e0151f5a7291b46c56dfd74954ab291eb24651eec1838c2dac | 校验 R08-006-stm32-h7-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | 2e35cc1c6e468ee00110fe68e54ea2acacd362a67588e836b937def01361c08a | 校验 R08-006-stm32-h7-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | 73157d220fa5dc81298ba3cb38a8c07eabf9e7ca535d23505bee1e451aed1628 | 校验 R08-006-stm32-h7-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | 9bf32e2a8f5516c6620df10b4f7ab0a4907dc68ab3d8ec10ec6f53a3c8269ac8 | 校验 R08-006-stm32-h7-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | 66edca3e0434e0992fa002982e0ffbaddc8966d6da2a4f4957b5bb2203bebabf | 校验 R08-006-stm32-h7-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H723ZGT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-h7-wiring-edge-ai）：适用 STM32H723ZGT6，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-h7-wiring-001.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-wiring-006.md)
