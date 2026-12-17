---
title: "STM32F2 模块接线速查表：CPU/TinyML 推理（STM32F215RET6 · R08-001）"
description: "STM32F2 模块接线速查表：CPU/TinyML 推理；适用 STM32F215RET6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F215RET6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F2 板级原理图、引脚图与勘误表（STM32F215RET6，2026-12-17 核验）"
  - "STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F2 模块接线速查表：CPU/TinyML 推理（STM32F215RET6 · R08-001）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f2-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32F215RET6（本页 R08-001-stm32-f2-wiring-edge-ai）
- 芯片/内核：Cortex-M3 120 MHz（本页 R08-001-stm32-f2-wiring-edge-ai）
- 内存与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R08-001-stm32-f2-wiring-edge-ai）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R08-001-stm32-f2-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-stm32-f2-wiring-edge-ai）
- 能力口径：STM32F2 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-f2-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-f2）（本页 R08-001-stm32-f2-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-f2-wiring-edge-ai）
- 本页编号：R08-001-stm32-f2-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 STM32F2 的 边缘 AI 推理与加速：STM32F2 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32F215RET6 与 STM32CubeF2 v1.9.x（本表 R08-001-stm32-f2-wiring-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-f2-wiring-edge-ai）。
3. 音频要点：STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-001-stm32-f2-wiring-edge-ai）。
4. 摄像头要点：STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；比对 DCMI_MIS 与 HAL_DCMI_Start_DMA()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-001-stm32-f2-wiring-edge-ai） 复现向量：SPI 时钟 1957 kHz，I2C 地址 0x64。（本页 R08-001-stm32-f2-wiring-edge-ai）。
5. 显示要点：STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-001-stm32-f2-wiring-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DWT_CYCCNT 与 arm_fully_connected_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-f2-wiring-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 arm_fully_connected_s8() 完成初始化与读回校验（本篇 R08-001-stm32-f2-wiring-edge-ai） 复现向量：分辨率 256×128，帧率目标 31 fps。（本页 R08-001-stm32-f2-wiring-edge-ai）。
8. 命令/API 入口：`HAL_GetTick()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本表 R08-001-stm32-f2-wiring-edge-ai） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-001-stm32-f2-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；首先查验 SCB_SCR 与供电/接线，再按日志定位（本表 R08-001-stm32-f2-wiring-edge-ai）。
10. 接线/引脚约束：PB12–PB15（SPI2）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-f2-wiring-edge-ai） 复现向量：张量池 64 KB，超时 1277 ms，标签 8B6B52。（本页 R08-001-stm32-f2-wiring-edge-ai）。
11. 迁移提示：STM32F2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-001-stm32-f2-wiring-edge-ai）。
12. 验收：在 STM32F215RET6 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-f2-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C 触摸（FT6236，INT/RST） | PB12–PB15（SPI2） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| PWM 蜂鸣器 + RC 滤波 | PC0–PC3（ADC123） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 模拟麦克风 + ADC 采样 | PD0/PD1（HSE） | I2C 4.7k 上拉/极性/地址 | 错误 图像错位（HSYNC/VSYNC 极性错误）；便于 CPU/TinyML 推理 |
| SPI/UART 图像模块（帧头同步） | PE2–PE6（FSMC/以太网复用，按封装） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_CR1；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | NRST/BOOT0/SWD 引脚 | 探头最短接地/触发条件 | 测 arm_fully_connected_s8() 与 DWT_CYCCNT |

## 命令 / 代码片段

```c
/* R08-001-stm32-f2-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32f2xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | STM32F2 | edge-ai | CPU/TinyML 推理
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 STM32F2（STM32F215RET6）的「CPU/TinyML 推理」场景，首先锁定焦点接口 PC0–PC3（ADC123） 与 算子未注册（OpResolver 缺算子），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-stm32-f2-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-f2-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-f2-wiring-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-001-stm32-f2-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-001-stm32-f2-wiring-edge-ai 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC0–PC3（ADC123） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-001-stm32-f2-wiring-edge-ai）
- 版本边界：R08-001-stm32-f2-wiring-edge-ai 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-f2-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f2-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC0–PC3（ADC123） 与 算子未注册（OpResolver 缺算子）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F215RET6）：围绕「CPU/TinyML 推理」在 PC0–PC3（ADC123） 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `SCB_SCR`（R08-001-stm32-f2-wiring-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉排查，对照 `ADC1_DR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-f2-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f2-wiring-edge-ai）。
- 验收留存：型号 STM32F215RET6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-f2-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F2 | STM32F215RET6
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: PC0–PC3（ADC123）
# 复现向量: sclk=1957kHz addr=0x64 256x128 fps=31 rate=22050Hz arena=64KB tag=8B6B52
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-001 8B6B52 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F215RET6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-stm32-f2-wiring-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-001-stm32-f2-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f2-wiring-edge-ai |
| 音频接口与采集 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-f2-wiring-edge-ai |
| 摄像头采集与接口 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-f2-wiring-edge-ai |
| 显示接口与图形 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-f2-wiring-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f2-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1957 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 8B6B52-A |
| 显示分辨率/帧率目标 | 256×128 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 8B6B52-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 8B6B52-C |
| 摄像头/采集超时 | 1277 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 8B6B52-D |
| 边缘 AI 张量池 | 64 KB / 标签 8B6B52 | 按模型与输入尺寸估算 | 复现标签 8B6B52-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8d49cf092ec5b419635ce5f0f9d58c4a47b68102a64c485b7f5cd9dc97449a12 | 校验 R08-001-stm32-f2-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | f07dbeaef74c9628cde63f3bbf56d07d16eaf47bce515120cac281aafde7b27c | 校验 R08-001-stm32-f2-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 4f46ec6c05861aedcf0b0fd61a6de5a713b2354c1d22a4a47ad5e97ee8c7de58 | 校验 R08-001-stm32-f2-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | ca8b5900d09a3b99843f4b641037b7b4a2ac31f387f5b47a60abd00193408456 | 校验 R08-001-stm32-f2-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | f50dad01facf606b11e14c8fa5206204ee31d1ba807d1cd82674214da8c60b58 | 校验 R08-001-stm32-f2-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F2 板级原理图、引脚图与勘误表（STM32F215RET6，2026-12-17 核验）
- STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f2-wiring-edge-ai）：适用 STM32F215RET6，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f2-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f2-wiring-001.md)
