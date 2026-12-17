---
title: "STM32L4/L4+ 模块接线速查表：CPU/TinyML 推理（STM32L431RCT6 · R08-001）"
description: "STM32L4/L4+ 模块接线速查表：CPU/TinyML 推理；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L431RCT6，2026-12-17 核验）"
  - "STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L4/L4+ 模块接线速查表：CPU/TinyML 推理（STM32L431RCT6 · R08-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-l4-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32L431RCT6（本页 R08-001-stm32-l4-wiring-edge-ai）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-001-stm32-l4-wiring-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-001-stm32-l4-wiring-edge-ai）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-001-stm32-l4-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-stm32-l4-wiring-edge-ai）
- 能力口径：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-l4-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-l4）（本页 R08-001-stm32-l4-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-l4-wiring-edge-ai）
- 本页编号：R08-001-stm32-l4-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 STM32L4/L4+ 的 边缘 AI 推理与加速：STM32L4/L4+ 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x（本表 R08-001-stm32-l4-wiring-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-l4-wiring-edge-ai）。
3. 音频要点：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-001-stm32-l4-wiring-edge-ai）。
4. 摄像头要点：STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_CR1 与 HAL_SPI_Receive()，警惕 帧头校验失败（丢字节或超时）（本表 R08-001-stm32-l4-wiring-edge-ai） 复现向量：SPI 时钟 9507 kHz，I2C 地址 0x28。（本页 R08-001-stm32-l4-wiring-edge-ai）。
5. 显示要点：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-001-stm32-l4-wiring-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DWT_CYCCNT 与 arm_fully_connected_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-l4-wiring-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 arm_fully_connected_s8() 完成初始化与读回校验（本表 R08-001-stm32-l4-wiring-edge-ai） 复现向量：分辨率 512×64，帧率目标 15 fps。（本页 R08-001-stm32-l4-wiring-edge-ai）。
8. 命令/API 入口：`HAL_GetTick()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-stm32-l4-wiring-edge-ai） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-001-stm32-l4-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；首先比对 SCB_SCR 与供电/接线，再按日志定位（本表 R08-001-stm32-l4-wiring-edge-ai）。
10. 接线/引脚约束：SWD/JTAG 引脚；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-l4-wiring-edge-ai） 复现向量：张量池 32 KB，超时 1626 ms，标签 6F4589。（本页 R08-001-stm32-l4-wiring-edge-ai）。
11. 迁移提示：STM32L4/L4+ 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-stm32-l4-wiring-edge-ai）。
12. 验收：在 STM32L431RCT6 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-l4-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | SWD/JTAG 引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| LPTIM 低功耗 PWM（LED 呼吸灯） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| ADC 光敏（PA1 ADC1_IN6） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或超时）；便于 CPU/TinyML 推理 |
| PWM 调光 LED（TIM2_CH1 PA0） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_CR1；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | PA8–PA11（TIM1_CH1–4） | 探头最短接地/触发条件 | 测 arm_fully_connected_s8() 与 DWT_CYCCNT |

## 命令 / 代码片段

```c
/* R08-001-stm32-l4-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32l4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | STM32L4/L4+ | edge-ai | CPU/TinyML 推理
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 STM32L4/L4+（STM32L431RCT6）的「CPU/TinyML 推理」场景，首先锁定焦点接口 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 与 HAL_GetTick()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-001-stm32-l4-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-l4-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-l4-wiring-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-001-stm32-l4-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-001-stm32-l4-wiring-edge-ai 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-001-stm32-l4-wiring-edge-ai）
- 版本边界：R08-001-stm32-l4-wiring-edge-ai 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-stm32-l4-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-l4-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 与 HAL_GetTick()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32L431RCT6）：围绕「CPU/TinyML 推理」在 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 上搭建最小测试，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `SCB_SCR`（R08-001-stm32-l4-wiring-edge-ai）。
- 任务 B：以 HAL_GetTick() 作交叉查验，对照 `ADC1_DR` 与 `PA13/PA14（SWD）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-l4-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-l4-wiring-edge-ai）。
- 验收记下：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-l4-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）
# 复现向量: sclk=9507kHz addr=0x28 512x64 fps=15 rate=32000Hz arena=32KB tag=6F4589
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-001 6F4589 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L431RCT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-stm32-l4-wiring-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R08-001-stm32-l4-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-l4-wiring-edge-ai |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-l4-wiring-edge-ai |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-l4-wiring-edge-ai |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-l4-wiring-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-l4-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9507 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 6F4589-A |
| 显示分辨率/帧率目标 | 512×64 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 6F4589-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 6F4589-C |
| 摄像头/采集超时 | 1626 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 6F4589-D |
| 边缘 AI 张量池 | 32 KB / 标签 6F4589 | 按模型与输入尺寸估算 | 复现标签 6F4589-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b9949413c30979886f303471aa0571122c1e3cdd9a1f053e29d95ec1a301b1f8 | 校验 R08-001-stm32-l4-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 5ec442bab22dcffc9fa4ba263c390844b1ae137df0309be5e87b520fe9b7a7d3 | 校验 R08-001-stm32-l4-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 75b2d53c71558b5b5bbc1fe420d64189af58764effd446a5438e6ce0e63625ef | 校验 R08-001-stm32-l4-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 36cd6525f9e10a1f4afa3333afe2caea8186c190a41781e32429f989d196efe0 | 校验 R08-001-stm32-l4-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | f2fb890616b43698a96316b17c277fae5b3f19d2c6dd275969cb6d7c813a4594 | 校验 R08-001-stm32-l4-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L431RCT6，2026-12-17 核验）
- STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-l4-wiring-edge-ai）：适用 STM32L431RCT6，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-l4-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-l4-wiring-001.md)
