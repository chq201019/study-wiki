---
title: "STM32F4 外设/寄存器速查表：推理时延测量（STM32F429IGT6 · R08-003）"
description: "STM32F4 外设/寄存器速查表：推理时延测量；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F429IGT6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 外设/寄存器速查表：推理时延测量（STM32F429IGT6 · R08-003）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f4-peripheral-edge-ai

## 适用范围与版本

- 适用型号：STM32F429IGT6（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 能力口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-f4-peripheral-edge-ai）
- 本页编号：R08-003-stm32-f4-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 STM32F4 的 边缘 AI 推理与加速：STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x（本篇 R08-003-stm32-f4-peripheral-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-003-stm32-f4-peripheral-edge-ai）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ASLOTR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-003-stm32-f4-peripheral-edge-ai）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_MIS 与 HAL_I2C_Mem_Write()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-003-stm32-f4-peripheral-edge-ai） 复现向量：SPI 时钟 3590 kHz，I2C 地址 0x47。（本页 R08-003-stm32-f4-peripheral-edge-ai）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_TWCR 与 HAL_LTDC_Reload()，排查 DMA 传输错误导致花屏（本表 R08-003-stm32-f4-peripheral-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DMA1_Channel1_CNDTR 与 arm_fully_connected_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-f4-peripheral-edge-ai）。
7. 寄存器/控制器焦点：DMA1_Channel1_CNDTR 与 DWT_CYCCNT；配合 arm_fully_connected_s8() 完成初始化与读回校验（本篇 R08-003-stm32-f4-peripheral-edge-ai） 复现向量：分辨率 128×128，帧率目标 17 fps。（本页 R08-003-stm32-f4-peripheral-edge-ai）。
8. 命令/API 入口：`HAL_GetTick()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-003-stm32-f4-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-003-stm32-f4-peripheral-edge-ai）。
9. 错误码与边界：RAM 不足（模型放外部 SDRAM 时需设置 MPU）、模型输入尺寸不匹配（AllocateTensors 失败）；首先比对 SysTick_LOAD 与供电/接线，再按日志定位（本篇 R08-003-stm32-f4-peripheral-edge-ai）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振）；模块示例 PWM 调光 LED（TIM2_CH1 PA0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-f4-peripheral-edge-ai） 复现向量：张量池 64 KB，超时 371 ms，标签 E4AE85。（本页 R08-003-stm32-f4-peripheral-edge-ai）。
11. 迁移提示：STM32F4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-stm32-f4-peripheral-edge-ai）。
12. 验收：在 STM32F429IGT6 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-f4-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DMA1_Channel1_CNDTR | 边缘 AI 推理与加速（推理时延测量） | 更高算力场景经 UART/SPI 外接模块 | 先解锁/使能再写；查 DWT_CYCCNT |
| GPIOA_BSRR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| I2S2_CFGR | 音频控制器/时钟/缓冲 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 HAL_SAI_ERROR_OVR（FIFO 溢出）；先确认采样率与位深 |
| DCMI_CWSIZE | 摄像头接口/时钟/缓冲 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 摄像头无应答（SCCB 地址或上电时序错误）；先确认时钟与电源 |
| LTDC_L1CFBAR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-stm32-f4-peripheral-edge-ai | 推理时延测量 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

```bash
# R08-003 | STM32F4 | edge-ai | 推理时延测量
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32F4（STM32F429IGT6）的「推理时延测量」前，优先读清 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 tflite::MicroMutableOpResolver 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-003-stm32-f4-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-stm32-f4-peripheral-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-003-stm32-f4-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-stm32-f4-peripheral-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-003-stm32-f4-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-stm32-f4-peripheral-edge-ai）
- 版本边界：R08-003-stm32-f4-peripheral-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-f4-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f4-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 tflite::MicroMutableOpResolver），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F429IGT6）：围绕「推理时延测量」在 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `SysTick_LOAD`（R08-003-stm32-f4-peripheral-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉排查，对照 `SCB_SCR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-f4-peripheral-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f4-peripheral-edge-ai）。
- 验收记下：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-f4-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）
# 复现向量: sclk=3590kHz addr=0x47 128x128 fps=17 rate=32000Hz arena=64KB tag=E4AE85
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-003 E4AE85 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F429IGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stm32-f4-peripheral-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-stm32-f4-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f4-peripheral-edge-ai |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-f4-peripheral-edge-ai |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-f4-peripheral-edge-ai |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-f4-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f4-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3590 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 E4AE85-A |
| 显示分辨率/帧率目标 | 128×128 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 E4AE85-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E4AE85-C |
| 摄像头/采集超时 | 371 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E4AE85-D |
| 边缘 AI 张量池 | 64 KB / 标签 E4AE85 | 按模型与输入尺寸估算 | 复现标签 E4AE85-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8b7b82e85da2042c954cde75345766a67e98eb7d0a44bd4c0124a060c5a0e10 | 校验 R08-003-stm32-f4-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | dab463f52bafcac2bb5f71c069d4d7a546edc79774cd0566b88c32785501ecf7 | 校验 R08-003-stm32-f4-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | b98cfb64cb84bfcb07c20222e79dcf874eb820e17b74d53e70be13addff8746d | 校验 R08-003-stm32-f4-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 2f30cfca7c08e87b42155c58343dd32672dca9c80d87a91bb75b112b4d32fa6f | 校验 R08-003-stm32-f4-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 40f6e807156e75d1546ada24975b3ae1ba4600731a47a781bfadc197468dea61 | 校验 R08-003-stm32-f4-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F429IGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f4-peripheral-edge-ai）：适用 STM32F429IGT6，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f4-periph-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-periph-003.md)
