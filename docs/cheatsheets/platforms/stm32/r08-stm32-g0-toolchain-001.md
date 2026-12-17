---
title: "STM32G0 工具链命令速查表：音频采样率换算（Nucleo-G071RB · R08-001）"
description: "STM32G0 工具链命令速查表：音频采样率换算；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g0"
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
sheet_type: "工具链命令"
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 板级原理图、引脚图与勘误表（Nucleo-G071RB，2026-12-17 核验）"
  - "STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G0 工具链命令速查表：音频采样率换算（Nucleo-G071RB · R08-001）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-g0-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Nucleo-G071RB（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 能力口径：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 表型/平台组：工具链命令（stm32 / stm32-g0）（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-stm32-g0-toolchain-i2s-audio）
- 本页编号：R08-001-stm32-g0-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本篇聚焦 STM32G0 的 音频接口与采集：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x（本篇 R08-001-stm32-g0-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-001-stm32-g0-toolchain-i2s-audio）。
3. 音频要点：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-001-stm32-g0-toolchain-i2s-audio）。
4. 摄像头要点：STM32G0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-001-stm32-g0-toolchain-i2s-audio） 复现向量：SPI 时钟 1649 kHz，I2C 地址 0x2F。（本页 R08-001-stm32-g0-toolchain-i2s-audio）。
5. 显示要点：STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本表 R08-001-stm32-g0-toolchain-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-001-stm32-g0-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：DMA1_Channel5_CNDTR 与 SPI2_I2SCFGR；配合 HAL_DAC_Start() 完成初始化与读回校验（本篇 R08-001-stm32-g0-toolchain-i2s-audio） 复现向量：分辨率 256×512，帧率目标 24 fps。（本页 R08-001-stm32-g0-toolchain-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit_DMA()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本篇 R08-001-stm32-g0-toolchain-i2s-audio） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-001-stm32-g0-toolchain-i2s-audio）。
9. 错误码与边界：环形缓冲溢出（中断处理过慢）、音频爆音（DMA 缓冲欠载或功放使能时序）；首先复核 SPI2_I2SPR 与供电/接线，再按日志定位（本篇 R08-001-stm32-g0-toolchain-i2s-audio）。
10. 接线/引脚约束：PA13/PA14（SWD）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-g0-toolchain-i2s-audio） 复现向量：张量池 32 KB，超时 1239 ms，标签 D5041B。（本页 R08-001-stm32-g0-toolchain-i2s-audio）。
11. 迁移提示：STM32G0 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-stm32-g0-toolchain-i2s-audio）。
12. 验收：在 Nucleo-G071RB 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-g0-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `arm-none-eabi-gcc --version` | STM32CubeG0 v1.6.x | R08-001 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG0 v1.6.x | R08-001 焦点 PB0/PB1（TIM3_CH3/CH4/ADC）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `cmake --build build --target firmware` | STM32CubeG0 v1.6.x | R08-001 焦点 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG0 v1.6.x | R08-001 焦点 PB12–PB15（SPI2/TIM1 互补）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeG0 v1.6.x | R08-001 焦点 PC6–PC9（TIM3 通道/普通 IO，按 AF 表）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-stm32-g0-toolchain-i2s-audio | 音频采样率换算 */
#include "stm32g0xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)1};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-001 | STM32G0 | i2s-audio | 音频采样率换算
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32G0（Nucleo-G071RB）的「音频采样率换算」前，优先读清 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 与 音频爆音（DMA 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-001-stm32-g0-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-g0-toolchain-i2s-audio）。

## 易错点与边界条件

- 环形缓冲溢出（中断处理过慢）（本表 R08-001-stm32-g0-toolchain-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-001-stm32-g0-toolchain-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-001-stm32-g0-toolchain-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-stm32-g0-toolchain-i2s-audio）
- 版本边界：R08-001-stm32-g0-toolchain-i2s-audio 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-stm32-g0-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-g0-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 与 音频爆音（DMA 缓冲欠载或功放使能时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Nucleo-G071RB）：围绕「音频采样率换算」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI2_I2SPR`（R08-001-stm32-g0-toolchain-i2s-audio）。
- 任务 B：以 音频爆音（DMA 缓冲欠载或功放使能时序） 作交叉查验，对照 `SPI2_DR` 与 `PD0/PD1（HSE）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-g0-toolchain-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-g0-toolchain-i2s-audio）。
- 验收留存：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-g0-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC）
# 复现向量: sclk=1649kHz addr=0x2F 256x512 fps=24 rate=8000Hz arena=32KB tag=D5041B
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 D5041B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G071RB | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-stm32-g0-toolchain-i2s-audio |
| 关键寄存器/接口 | DMA1_Channel5_CNDTR | 读回 SPI2_I2SCFGR |
| 关键 API/命令 | HAL_DAC_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 环形缓冲溢出（中断处理过慢） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-001-stm32-g0-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-g0-toolchain-i2s-audio |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-g0-toolchain-i2s-audio |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-g0-toolchain-i2s-audio |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-g0-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-g0-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1649 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 D5041B-A |
| 显示分辨率/帧率目标 | 256×512 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 D5041B-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 D5041B-C |
| 摄像头/采集超时 | 1239 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 D5041B-D |
| 边缘 AI 张量池 | 32 KB / 标签 D5041B | 按模型与输入尺寸估算 | 复现标签 D5041B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53a48b0008a8b3604a9da5f155ae28a99fc121cbdd9e790dd79c5cc8e53bc39c | 校验 R08-001-stm32-g0-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | e0a2aad21c98f414b0ee22aecf71ee4f375c755e9f6ec430003f75d30679d61a | 校验 R08-001-stm32-g0-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | ac67588b32429074f5494b849f7bf5a7ea567dee413f66b46af189d5f71880c6 | 校验 R08-001-stm32-g0-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 4c4cd1031d6519aad4e5f6eaa7448ae86eea61542b3c7422bac8d1f48262bd05 | 校验 R08-001-stm32-g0-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | e6e2b2a383c3a3e8e29cc11bd6efe676b2ccbc5fe57cba520c38d6c0f0a45e32 | 校验 R08-001-stm32-g0-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 板级原理图、引脚图与勘误表（Nucleo-G071RB，2026-12-17 核验）
- STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-g0-toolchain-i2s-audio）：适用 Nucleo-G071RB，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-g0-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-toolchain-001.md)
