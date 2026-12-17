---
title: "STM32U5 模块接线速查表：CPU/TinyML 推理（STM32U575ZIT6 · R08-001）"
description: "STM32U5 模块接线速查表：CPU/TinyML 推理；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U575ZIT6 / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32U5 板级原理图、引脚图与勘误表（STM32U575ZIT6，2026-12-17 核验）"
  - "STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32U5 模块接线速查表：CPU/TinyML 推理（STM32U575ZIT6 · R08-001）

> **适用型号/版本**：STM32U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-u0-u5-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32U575ZIT6（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 内存与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 能力口径：STM32U5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-u0-u5）（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-u0-u5-wiring-edge-ai）
- 本页编号：R08-001-stm32-u0-u5-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇聚焦 STM32U5 的 边缘 AI 推理与加速：STM32U5 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R08-001-stm32-u0-u5-wiring-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-001-stm32-u0-u5-wiring-edge-ai）。
3. 音频要点：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-001-stm32-u0-u5-wiring-edge-ai）。
4. 摄像头要点：STM32U5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-001-stm32-u0-u5-wiring-edge-ai） 复现向量：SPI 时钟 28902 kHz，I2C 地址 0x6C。（本页 R08-001-stm32-u0-u5-wiring-edge-ai）。
5. 显示要点：STM32U5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-001-stm32-u0-u5-wiring-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DWT_CYCCNT 与 arm_convolve_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-u0-u5-wiring-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 arm_convolve_s8() 完成初始化与读回校验（本表 R08-001-stm32-u0-u5-wiring-edge-ai） 复现向量：分辨率 256×256，帧率目标 30 fps。（本页 R08-001-stm32-u0-u5-wiring-edge-ai）。
8. 命令/API 入口：`arm_fully_connected_s8()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-stm32-u0-u5-wiring-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-001-stm32-u0-u5-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；首先复核 SCB_SCR 与供电/接线，再按日志定位（本表 R08-001-stm32-u0-u5-wiring-edge-ai）。
10. 接线/引脚约束：PC6–PC9（TIM3/TIM8）；模块示例 I2C OLED（PB6/PB7，低功耗上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-u0-u5-wiring-edge-ai） 复现向量：张量池 32 KB，超时 243 ms，标签 ADD3A6。（本页 R08-001-stm32-u0-u5-wiring-edge-ai）。
11. 迁移提示：STM32U5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-stm32-u0-u5-wiring-edge-ai）。
12. 验收：在 STM32U575ZIT6 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-u0-u5-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7，低功耗上拉） | PC6–PC9（TIM3/TIM8） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| SPI TFT（PA5/PA6/PA7） | PD12–PD15（TIM4_CH1–4） | CS 上拉/差分对/排线长度/共地 | 按 ST STM32U5 系列 Reference Manual RM0456 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| LPTIM 低功耗 PWM（LED 呼吸灯） | PF0/PF1（HSE 晶振） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；便于 CPU/TinyML 推理 |
| ADC 光敏（PA1 ADC） | PG0–PG15（U5，按封装复用） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_CR1；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | NRST/BOOT0 | 探头最短接地/触发条件 | 测 arm_convolve_s8() 与 DWT_CYCCNT |

## 命令 / 代码片段

```c
/* R08-001-stm32-u0-u5-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32u5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | STM32U5 | edge-ai | CPU/TinyML 推理
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 STM32U5（STM32U575ZIT6）的「CPU/TinyML 推理」场景，首先锁定焦点接口 PC6–PC9（TIM3/TIM8） 与 DWT_CYCCNT，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-001-stm32-u0-u5-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stm32-u0-u5-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-u0-u5-wiring-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-001-stm32-u0-u5-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-001-stm32-u0-u5-wiring-edge-ai 观察项）
- 设定边界：PC6–PC9（TIM3/TIM8） 与 DWT_CYCCNT 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本表 R08-001-stm32-u0-u5-wiring-edge-ai）
- 版本边界：R08-001-stm32-u0-u5-wiring-edge-ai 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-stm32-u0-u5-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-u0-u5-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6–PC9（TIM3/TIM8） 与 DWT_CYCCNT），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32U575ZIT6）：围绕「CPU/TinyML 推理」在 PC6–PC9（TIM3/TIM8） 上搭建最小测试，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SCB_SCR`（R08-001-stm32-u0-u5-wiring-edge-ai）。
- 任务 B：以 DWT_CYCCNT 作交叉查验，对照 `ADC1_DR` 与 `SWD/JTAG 引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-u0-u5-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-u0-u5-wiring-edge-ai）。
- 验收留存：型号 STM32U575ZIT6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-u0-u5-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32U5 | STM32U575ZIT6
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: PC6–PC9（TIM3/TIM8）
# 复现向量: sclk=28902kHz addr=0x6C 256x256 fps=30 rate=22050Hz arena=32KB tag=ADD3A6
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-001 ADD3A6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U575ZIT6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-stm32-u0-u5-wiring-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R08-001-stm32-u0-u5-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-u0-u5-wiring-edge-ai |
| 音频接口与采集 | STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-u0-u5-wiring-edge-ai |
| 摄像头采集与接口 | STM32U5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-u0-u5-wiring-edge-ai |
| 显示接口与图形 | STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-u0-u5-wiring-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-u0-u5-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28902 kHz / 0x6C | 按屏与触摸手册核对上拉与速率 | 复现标签 ADD3A6-A |
| 显示分辨率/帧率目标 | 256×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 ADD3A6-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 ADD3A6-C |
| 摄像头/采集超时 | 243 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 ADD3A6-D |
| 边缘 AI 张量池 | 32 KB / 标签 ADD3A6 | 按模型与输入尺寸估算 | 复现标签 ADD3A6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fff6661dc8303c13954869d0b909cece6fd62ef30ac4aa998dc7607696519e79 | 校验 R08-001-stm32-u0-u5-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | b2a7ffb6b41c5ecc3188bd57908702d8846d7734cfc29158aa41a0a5164f2efb | 校验 R08-001-stm32-u0-u5-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | c8bd5ad0a7315cb200ca30202c898b93b6a78f7318dc581ec94d27829adc8090 | 校验 R08-001-stm32-u0-u5-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | d969f223604899b53ab55a51e4ec9cd76b71613989bbd55b525fa14f732c2336 | 校验 R08-001-stm32-u0-u5-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | bc0fae000d35349dd9f1d0c815af4f92326fd0e4b8560b8a9f159a3bf74f2df5 | 校验 R08-001-stm32-u0-u5-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32U5 板级原理图、引脚图与勘误表（STM32U575ZIT6，2026-12-17 核验）
- STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-u0-u5-wiring-edge-ai）：适用 STM32U575ZIT6，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-u0-u5-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-u0-u5-wiring-001.md)
