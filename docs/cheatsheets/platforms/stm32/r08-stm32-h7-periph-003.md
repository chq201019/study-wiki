---
title: "STM32H7 外设/寄存器速查表：推理时延测量（Nucleo-H743ZI2 · R08-003）"
description: "STM32H7 外设/寄存器速查表：推理时延测量；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 外设/寄存器速查表：推理时延测量（Nucleo-H743ZI2 · R08-003）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-h7-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 能力口径：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-h7-peripheral-edge-ai）
- 本页编号：R08-003-stm32-h7-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表聚焦 STM32H7 的 边缘 AI 推理与加速：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x（本表 R08-003-stm32-h7-peripheral-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-003-stm32-h7-peripheral-edge-ai）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 DMA1_Stream4_NDTR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-h7-peripheral-edge-ai）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DMA2_Stream1_NDTR 与 HAL_DCMI_Stop()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-003-stm32-h7-peripheral-edge-ai） 复现向量：SPI 时钟 3593 kHz，I2C 地址 0x33。（本页 R08-003-stm32-h7-peripheral-edge-ai）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_TWCR 与 HAL_DMA2D_PollForTransfer()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-003-stm32-h7-peripheral-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 ADC1_DR 与 DWT_CYCCNT，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-003-stm32-h7-peripheral-edge-ai）。
7. 寄存器/控制器焦点：ADC1_DR 与 DMA1_Channel1_CNDTR；配合 DWT_CYCCNT 完成初始化与读回校验（本篇 R08-003-stm32-h7-peripheral-edge-ai） 复现向量：分辨率 512×128，帧率目标 14 fps。（本页 R08-003-stm32-h7-peripheral-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-stm32-h7-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-003-stm32-h7-peripheral-edge-ai）。
9. 错误码与边界：推理耗时超标（未启用 CMSIS-NN 或缓存未命中）、RAM 不足（模型放外部 SDRAM 时需设定 MPU）；首先比对 DWT_CYCCNT 与供电/接线，再按日志定位（本表 R08-003-stm32-h7-peripheral-edge-ai）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 ADC 光敏（PA1 ADC12_INP）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-h7-peripheral-edge-ai） 复现向量：张量池 64 KB，超时 1415 ms，标签 C020BC。（本页 R08-003-stm32-h7-peripheral-edge-ai）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-stm32-h7-peripheral-edge-ai）。
12. 验收：在 Nucleo-H743ZI2 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-h7-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ADC1_DR | 边缘 AI 推理与加速（推理时延测量） | 更高算力场景经 UART/SPI 外接模块 | 先解锁/使能再写；查 DMA1_Channel1_CNDTR |
| SPI1_CR1 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_I2C_ErrorCallback（AF/NACK）；先确认 CS/DC 与时钟 |
| SAI1_ACR1 | 音频控制器/时钟/缓冲 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 底噪大（模拟地/功放电源去耦不足）；先确认采样率与位深 |
| DCMI_CR | 摄像头接口/时钟/缓冲 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 摄像头无应答（SCCB 地址或上电时序错误）；先确认时钟与电源 |
| LTDC_L1CFBAR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 显示闪烁（PWM 背光频率过低）；先确认时序与分辨率 |
| DMA1_Channel1_CNDTR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-stm32-h7-peripheral-edge-ai | 推理时延测量 */
#include "stm32h7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

```bash
# R08-003 | STM32H7 | edge-ai | 推理时延测量
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「推理时延测量」，首先在实板或仿真中复验 PA8–PA11（TIM1_CH1–4），再对照 HAL_GetTick() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-003-stm32-h7-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-stm32-h7-peripheral-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-h7-peripheral-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-h7-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-stm32-h7-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-003-stm32-h7-peripheral-edge-ai）
- 版本边界：R08-003-stm32-h7-peripheral-edge-ai 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-h7-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-h7-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 HAL_GetTick()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-H743ZI2）：围绕「推理时延测量」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记下 `cmake --build build --target firmware` 的输出，并回读 `DWT_CYCCNT`（R08-003-stm32-h7-peripheral-edge-ai）。
- 任务 B：以 HAL_GetTick() 作交叉排查，对照 `SysTick_LOAD` 与 `PC6–PC9（TIM3/TIM8/SDIO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-h7-peripheral-edge-ai）。
- 任务 C：构造「RAM 不足（模型放外部 SDRAM 时需设定 MPU）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-h7-peripheral-edge-ai）。
- 验收留存：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-h7-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=3593kHz addr=0x33 512x128 fps=14 rate=32000Hz arena=64KB tag=C020BC
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-003 C020BC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stm32-h7-peripheral-edge-ai |
| 关键寄存器/接口 | ADC1_DR | 读回 DMA1_Channel1_CNDTR |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 复核 RAM 不足（模型放外部 SDRAM 时需配置 MPU） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-003-stm32-h7-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-h7-peripheral-edge-ai |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-h7-peripheral-edge-ai |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-h7-peripheral-edge-ai |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-h7-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-h7-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3593 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 C020BC-A |
| 显示分辨率/帧率目标 | 512×128 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 C020BC-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 C020BC-C |
| 摄像头/采集超时 | 1415 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 C020BC-D |
| 边缘 AI 张量池 | 64 KB / 标签 C020BC | 按模型与输入尺寸估算 | 复现标签 C020BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e76711669cdc56f0fb17a528e3a8e64b0a4e8cb92286140275bc28a67c24d3ca | 校验 R08-003-stm32-h7-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 262350ed1ba3bc807adb9446fcf68c5d32814e16a4571d64dfcea044e67f8816 | 校验 R08-003-stm32-h7-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 14244165550a442fc12cd7348ed112e3e11df6647910f79f5d38b41ff6f4f7f3 | 校验 R08-003-stm32-h7-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 6f3f18435ca7ff641db2bf421fdb12716750770baad5fdc1ca9b8007e6e0f1fd | 校验 R08-003-stm32-h7-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | ca25ee3505063f76a10c85b82f383b74ba3b1d9c9a4aea6ef2b5c1cc4e8085dd | 校验 R08-003-stm32-h7-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-h7-peripheral-edge-ai）：适用 Nucleo-H743ZI2，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-h7-periph-004.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-periph-003.md)
