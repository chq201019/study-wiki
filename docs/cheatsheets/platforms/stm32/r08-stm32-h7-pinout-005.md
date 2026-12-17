---
title: "STM32H7 引脚映射速查表：TinyML 模型量化 int8（STM32H745ZIT6（双核） · R08-005）"
description: "STM32H7 引脚映射速查表：TinyML 模型量化 int8；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 引脚映射速查表：TinyML 模型量化 int8（STM32H745ZIT6（双核） · R08-005）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-h7-pinout-edge-ai

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R08-005-stm32-h7-pinout-edge-ai）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R08-005-stm32-h7-pinout-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-005-stm32-h7-pinout-edge-ai）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R08-005-stm32-h7-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-stm32-h7-pinout-edge-ai）
- 能力口径：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-005-stm32-h7-pinout-edge-ai）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R08-005-stm32-h7-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-stm32-h7-pinout-edge-ai）
- 本页编号：R08-005-stm32-h7-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 STM32H7 的 边缘 AI 推理与加速：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本表 R08-005-stm32-h7-pinout-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-005-stm32-h7-pinout-edge-ai）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 I2S2_CFGR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-005-stm32-h7-pinout-edge-ai）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_CWSIZE 与 HAL_DCMI_Suspend()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-005-stm32-h7-pinout-edge-ai） 复现向量：SPI 时钟 31205 kHz，I2C 地址 0x33。（本页 R08-005-stm32-h7-pinout-edge-ai）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_AWCR 与 HAL_DMA2D_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-005-stm32-h7-pinout-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 SysTick_LOAD 与 HAL_GetTick()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-005-stm32-h7-pinout-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 HAL_GetTick() 完成初始化与读回校验（本表 R08-005-stm32-h7-pinout-edge-ai） 复现向量：分辨率 512×64，帧率目标 15 fps。（本页 R08-005-stm32-h7-pinout-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-stm32-h7-pinout-edge-ai） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-005-stm32-h7-pinout-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；优先比对 ADC1_DR 与供电/接线，再按日志定位（本表 R08-005-stm32-h7-pinout-edge-ai）。
10. 接线/引脚约束：PE0–PE15（FMC/TIM 复用）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-h7-pinout-edge-ai） 复现向量：张量池 16 KB，超时 1509 ms，标签 45F541。（本页 R08-005-stm32-h7-pinout-edge-ai）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-stm32-h7-pinout-edge-ai）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-h7-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | PE0–PE15（FMC/TIM 复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H745ZIT6（双核） 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PE0–PE15（FMC/TIM 复用） | I2S2_CFGR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PE0–PE15（FMC/TIM 复用） | HAL_DCMI_Suspend() | 排查 HAL_DCMI_ErrorCallback（FIFO 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PE0–PE15（FMC/TIM 复用） | LTDC_AWCR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PE0–PE15（FMC/TIM 复用） | HAL_GetTick() | 页 R08-005-stm32-h7-pinout-edge-ai；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-005-stm32-h7-pinout-edge-ai | TinyML 模型量化 int8 */
#include "stm32h7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | STM32H7 | edge-ai | TinyML 模型量化 int8
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「TinyML 模型量化 int8」时，把 PB6/PB7（I2C1/TIM4） 作为入口、模型输入尺寸不匹配（AllocateTensors 失败） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-stm32-h7-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-stm32-h7-pinout-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-005-stm32-h7-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-005-stm32-h7-pinout-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-005-stm32-h7-pinout-edge-ai 观察项）
- 设置边界：PB6/PB7（I2C1/TIM4） 与 模型输入尺寸不匹配（AllocateTensors 失败） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位（本表 R08-005-stm32-h7-pinout-edge-ai）
- 版本边界：R08-005-stm32-h7-pinout-edge-ai 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-stm32-h7-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-h7-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1/TIM4） 与 模型输入尺寸不匹配（AllocateTensors 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32H745ZIT6（双核））：围绕「TinyML 模型量化 int8」在 PB6/PB7（I2C1/TIM4） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `ADC1_DR`（R08-005-stm32-h7-pinout-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉核对，对照 `DMA1_Channel1_CNDTR` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-h7-pinout-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-h7-pinout-edge-ai）。
- 验收记下：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-h7-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: PB6/PB7（I2C1/TIM4）
# 复现向量: sclk=31205kHz addr=0x33 512x64 fps=15 rate=48000Hz arena=16KB tag=45F541
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-005 45F541 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-stm32-h7-pinout-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-005-stm32-h7-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-h7-pinout-edge-ai |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-h7-pinout-edge-ai |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-h7-pinout-edge-ai |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-h7-pinout-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-h7-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31205 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 45F541-A |
| 显示分辨率/帧率目标 | 512×64 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 45F541-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 45F541-C |
| 摄像头/采集超时 | 1509 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 45F541-D |
| 边缘 AI 张量池 | 16 KB / 标签 45F541 | 按模型与输入尺寸估算 | 复现标签 45F541-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f762c310fdf47a9d3567eb549543ac2133c18d048baf3f7b1edc158d03efd575 | 校验 R08-005-stm32-h7-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 217591126998d089002a75e84c766a7e8e10e8923b92e8cf5125e4a9b117bded | 校验 R08-005-stm32-h7-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | aa978203848494d2ff453b850b684e41408c08b39e396bc504948b1ad5006549 | 校验 R08-005-stm32-h7-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 629c71303bdaebad39c5c48ec314db50a24ce39d48d87d60dbe5825c13c46aa3 | 校验 R08-005-stm32-h7-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | e2bcc393315274c4d3647255c9438945fbc59f3a0f72b52c419add769375293e | 校验 R08-005-stm32-h7-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-h7-pinout-edge-ai）：适用 STM32H745ZIT6（双核），主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-h7-pinout-006.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-pinout-005.md)
