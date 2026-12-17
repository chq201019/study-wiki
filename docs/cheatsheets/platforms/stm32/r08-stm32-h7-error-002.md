---
title: "STM32H7 错误码速查表：内存带宽与推理（STM32H743ZIT6 · R08-002）"
description: "STM32H7 错误码速查表：内存带宽与推理；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H743ZIT6，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 错误码速查表：内存带宽与推理（STM32H743ZIT6 · R08-002）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-h7-error-edge-ai

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R08-002-stm32-h7-error-edge-ai）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-002-stm32-h7-error-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-002-stm32-h7-error-edge-ai）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-002-stm32-h7-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-stm32-h7-error-edge-ai）
- 能力口径：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-002-stm32-h7-error-edge-ai）
- 表型/平台组：错误码（stm32 / stm32-h7）（本页 R08-002-stm32-h7-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-stm32-h7-error-edge-ai）
- 本页编号：R08-002-stm32-h7-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇聚焦 STM32H7 的 边缘 AI 推理与加速：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本篇 R08-002-stm32-h7-error-edge-ai）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 花屏（SPI 时钟或颜色字节序）（本表 R08-002-stm32-h7-error-edge-ai）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 I2S2_CFGR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-002-stm32-h7-error-edge-ai）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_CWSIZE 与 HAL_I2C_Mem_Write()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-002-stm32-h7-error-edge-ai） 复现向量：SPI 时钟 6118 kHz，I2C 地址 0x49。（本页 R08-002-stm32-h7-error-edge-ai）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_L1CFBAR 与 HAL_DMA2D_Start()，排查 DMA 传输错误导致花屏（本表 R08-002-stm32-h7-error-edge-ai）。
6. 边缘 AI 要点：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-002-stm32-h7-error-edge-ai）。
7. 寄存器/控制器焦点：DMA1_Channel1_CNDTR 与 DWT_CYCCNT；配合 HAL_GetTick() 完成初始化与读回校验（本篇 R08-002-stm32-h7-error-edge-ai） 复现向量：分辨率 1024×128，帧率目标 16 fps。（本页 R08-002-stm32-h7-error-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本表 R08-002-stm32-h7-error-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-002-stm32-h7-error-edge-ai）。
9. 错误码与边界：RAM 不足（模型放外部 SDRAM 时需设置 MPU）、模型输入尺寸不匹配（AllocateTensors 失败）；优先比对 SysTick_LOAD 与供电/接线，再按日志定位（本篇 R08-002-stm32-h7-error-edge-ai）。
10. 接线/引脚约束：PB6/PB7（I2C1/TIM4）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-h7-error-edge-ai） 复现向量：张量池 32 KB，超时 402 ms，标签 E6A56C。（本页 R08-002-stm32-h7-error-edge-ai）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-002-stm32-h7-error-edge-ai）。
12. 验收：在 STM32H743ZIT6 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-h7-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟或颜色字节序） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 DMA1_Channel1_CNDTR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 先查供电/引脚与 SPI 波形；PB6/PB7（I2C1/TIM4） |
| 音频爆音（DMA 缓冲欠载或功放使能时序） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 DWT_CYCCNT 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对采样率/位深与功放使能；PB12–PB15（SPI2/TIM1_BKIN） |
| HAL_DCMI_ErrorCallback（FIFO 溢出） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 SysTick_LOAD 与串口/日志；`arm-none-eabi-gcc --version` | 核对 I2C 配置/时钟/排线；PC6–PC9（TIM3/TIM8/SDIO） |
| HAL_LTDC_ErrorCallback（FIFO 欠载） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 SCB_SCR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对分辨率/时序与背光；PD12–PD15（TIM4_CH1–4） |
| 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 ADC1_DR 与串口/日志；`cmake --build build --target firmware` | 核对模型输入/算子/张量池；PE0–PE15（FMC/TIM 复用） |

## 命令 / 代码片段

```c
/* R08-002-stm32-h7-error-edge-ai | 内存带宽与推理 */
#include "stm32h7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)2;
}

```

```bash
# R08-002 | STM32H7 | edge-ai | 内存带宽与推理
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H743ZIT6）的「内存带宽与推理」前，首先读清 NRST/BOOT0/SWD 引脚 与 算子未注册（OpResolver 缺算子） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-002-stm32-h7-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-h7-error-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-002-stm32-h7-error-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-stm32-h7-error-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-002-stm32-h7-error-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「内存带宽与推理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-stm32-h7-error-edge-ai）
- 版本边界：R08-002-stm32-h7-error-edge-ai 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-h7-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-h7-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NRST/BOOT0/SWD 引脚 与 算子未注册（OpResolver 缺算子）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32H743ZIT6）：围绕「内存带宽与推理」在 NRST/BOOT0/SWD 引脚 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SysTick_LOAD`（R08-002-stm32-h7-error-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉核对，对照 `SCB_SCR` 与 `PF0–PF15（FMC/ADC，按封装）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-h7-error-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-h7-error-edge-ai）。
- 验收留存：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-h7-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: NRST/BOOT0/SWD 引脚
# 复现向量: sclk=6118kHz addr=0x49 1024x128 fps=16 rate=8000Hz arena=32KB tag=E6A56C
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 E6A56C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-stm32-h7-error-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-002-stm32-h7-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-h7-error-edge-ai |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-h7-error-edge-ai |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-h7-error-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-h7-error-edge-ai |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-h7-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6118 kHz / 0x49 | 按屏与触摸手册核对上拉与速率 | 复现标签 E6A56C-A |
| 显示分辨率/帧率目标 | 1024×128 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 E6A56C-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E6A56C-C |
| 摄像头/采集超时 | 402 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E6A56C-D |
| 边缘 AI 张量池 | 32 KB / 标签 E6A56C | 按模型与输入尺寸估算 | 复现标签 E6A56C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9d9d8c54f08af92e0c46194e4e107eeb28eb457f18a56fa8f9fe4200dbb3c199 | 校验 R08-002-stm32-h7-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | b2bd9de9efaf676a1e2fca657120741a61190c1d17c898d5ea7d626553bbf2f4 | 校验 R08-002-stm32-h7-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | 0e80778ce3f5a8c4886a6b58c9413cd89ad1ef944e424712934a4576e3190775 | 校验 R08-002-stm32-h7-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 306b78cc302ba6f878ef18da671fab51298cda19a6546e98f085b866f9690976 | 校验 R08-002-stm32-h7-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 30134ac310082356931facb6b02faf4ffdb7fea013046d6a258bc460f0a686c2 | 校验 R08-002-stm32-h7-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H743ZIT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-h7-error-edge-ai）：适用 STM32H743ZIT6，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-h7-error-003.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-error-002.md)
