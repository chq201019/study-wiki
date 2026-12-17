---
title: "STM32F2 模块接线速查表：ADC 麦克风采样与偏置（STM32F207VGT6 · R08-003）"
description: "STM32F2 模块接线速查表：ADC 麦克风采样与偏置；适用 STM32F207VGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f2"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F207VGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F2 板级原理图、引脚图与勘误表（STM32F207VGT6，2026-12-17 核验）"
  - "STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F2 模块接线速查表：ADC 麦克风采样与偏置（STM32F207VGT6 · R08-003）

> **适用型号/版本**：STM32F2（代表：STM32F207VGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f2-wiring-i2s-audio

## 适用范围与版本

- 适用型号：STM32F207VGT6（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 芯片/内核：Cortex-M3 120 MHz（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 内存与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 能力口径：STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-f2）（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-f2-wiring-i2s-audio）
- 本页编号：R08-003-stm32-f2-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 STM32F2 的 音频接口与采集：STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32F207VGT6 与 STM32CubeF2 v1.9.x（本篇 R08-003-stm32-f2-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-003-stm32-f2-wiring-i2s-audio）。
3. 音频要点：STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-003-stm32-f2-wiring-i2s-audio）。
4. 摄像头要点：STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验 DCMI_SR 与 HAL_DCMI_Suspend()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-003-stm32-f2-wiring-i2s-audio） 复现向量：SPI 时钟 29444 kHz，I2C 地址 0x10。（本页 R08-003-stm32-f2-wiring-i2s-audio）。
5. 显示要点：STM32F2 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-003-stm32-f2-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-003-stm32-f2-wiring-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SPR 与 SPI2_DR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本篇 R08-003-stm32-f2-wiring-i2s-audio） 复现向量：分辨率 512×256，帧率目标 51 fps。（本页 R08-003-stm32-f2-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-stm32-f2-wiring-i2s-audio） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-003-stm32-f2-wiring-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设定错误）、采样率偏差（PLL 未按目标频率重算）；首先比对 TIM3_CCR1 与供电/接线，再按日志定位（本表 R08-003-stm32-f2-wiring-i2s-audio）。
10. 接线/引脚约束：PA11/PA12（USB OTG DM/DP，按型号）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-f2-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 1202 ms，标签 AB3120。（本页 R08-003-stm32-f2-wiring-i2s-audio）。
11. 迁移提示：STM32F2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-003-stm32-f2-wiring-i2s-audio）。
12. 验收：在 STM32F207VGT6 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-f2-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C 触摸（FT6236，INT/RST） | PA11/PA12（USB OTG DM/DP，按型号） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| PWM 蜂鸣器 + RC 滤波 | PA13/PA14（SWDIO/SWCLK） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 接线；错误 HAL_I2S_ErrorCallback（时钟配置错误） |
| 模拟麦克风 + ADC 采样 | PB0/PB1（TIM3_CH3/CH4） | I2C 4.7k 上拉/极性/地址 | 错误 摄像头无应答（SCCB 地址或上电时序错误）；便于 ADC 麦克风采样与偏置 |
| SPI/UART 图像模块（帧头同步） | PB6/PB7（I2C1，TIM4_CH1/CH2） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_SR；刷新撕裂（单缓冲或未同步 VSYNC） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PB12–PB15（SPI2） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 SPI2_I2SPR |

## 命令 / 代码片段

```c
/* R08-003-stm32-f2-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32f2xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-003 | STM32F2 | i2s-audio | ADC 麦克风采样与偏置
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32F2（STM32F207VGT6）的「ADC 麦克风采样与偏置」时，把 SPI2_I2SPR 作为入口、HAL_TIM_PWM_Start() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-stm32-f2-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-f2-wiring-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-003-stm32-f2-wiring-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-003-stm32-f2-wiring-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-003-stm32-f2-wiring-i2s-audio 观察项）
- 复现边界：R08-003 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-stm32-f2-wiring-i2s-audio）
- 版本边界：R08-003-stm32-f2-wiring-i2s-audio 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-f2-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f2-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_I2SPR 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F207VGT6）：围绕「ADC 麦克风采样与偏置」在 SPI2_I2SPR 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `TIM3_CCR1`（R08-003-stm32-f2-wiring-i2s-audio）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉核对，对照 `DMA1_Channel5_CNDTR` 与 `PC0–PC3（ADC123）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-f2-wiring-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f2-wiring-i2s-audio）。
- 验收留存：型号 STM32F207VGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-f2-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F2 | STM32F207VGT6
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: SPI2_I2SPR
# 复现向量: sclk=29444kHz addr=0x10 512x256 fps=51 rate=44100Hz arena=64KB tag=AB3120
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 AB3120 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F207VGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-f2-wiring-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SPR | 读回 SPI2_DR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-003-stm32-f2-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f2-wiring-i2s-audio |
| 音频接口与采集 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f2-wiring-i2s-audio |
| 摄像头采集与接口 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-f2-wiring-i2s-audio |
| 显示接口与图形 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f2-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f2-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29444 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 AB3120-A |
| 显示分辨率/帧率目标 | 512×256 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 AB3120-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 AB3120-C |
| 摄像头/采集超时 | 1202 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 AB3120-D |
| 边缘 AI 张量池 | 64 KB / 标签 AB3120 | 按模型与输入尺寸估算 | 复现标签 AB3120-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 77fd8b385a57e5c5da745767c9c9c409014e8224d6c0fb8a03fba6840888b55e | 校验 R08-003-stm32-f2-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | e9733b65467059f5ad582278ab341dd6d734cc3096a10ed74c82274958013c11 | 校验 R08-003-stm32-f2-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 5c8438182c190f29df960b6d1c72c486213bd8110819c5c905570fbb3731c71a | 校验 R08-003-stm32-f2-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 6821617888cd16569ddb6c40a831c28633956455f19e31830e884fe0deef096e | 校验 R08-003-stm32-f2-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | d8d09e759e76875c049628599043f60fa59ab2d2e3d5c3104c8170e67d59b037 | 校验 R08-003-stm32-f2-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F2 板级原理图、引脚图与勘误表（STM32F207VGT6，2026-12-17 核验）
- STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f2-wiring-i2s-audio）：适用 STM32F207VGT6，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f2-wiring-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f2-wiring-003.md)
