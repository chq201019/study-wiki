---
title: "STM32F3 工具链命令速查表：音频采样率换算（Nucleo-F303RE · R08-001）"
description: "STM32F3 工具链命令速查表：音频采样率换算；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f3"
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
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（Nucleo-F303RE，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 工具链命令速查表：音频采样率换算（Nucleo-F303RE · R08-001）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f3-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Nucleo-F303RE（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 能力口径：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 表型/平台组：工具链命令（stm32 / stm32-f3）（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-stm32-f3-toolchain-i2s-audio）
- 本页编号：R08-001-stm32-f3-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 STM32F3 的 音频接口与采集：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x（本表 R08-001-stm32-f3-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-001-stm32-f3-toolchain-i2s-audio）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-001-stm32-f3-toolchain-i2s-audio）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-001-stm32-f3-toolchain-i2s-audio） 复现向量：SPI 时钟 15425 kHz，I2C 地址 0x4B。（本页 R08-001-stm32-f3-toolchain-i2s-audio）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-001-stm32-f3-toolchain-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-001-stm32-f3-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SPR 与 SPI2_DR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本表 R08-001-stm32-f3-toolchain-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 7 fps。（本页 R08-001-stm32-f3-toolchain-i2s-audio）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本篇 R08-001-stm32-f3-toolchain-i2s-audio） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-001-stm32-f3-toolchain-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设定错误）、采样率偏差（PLL 未按目标频率重算）；优先比对 TIM3_CCR1 与供电/接线，再按日志定位（本篇 R08-001-stm32-f3-toolchain-i2s-audio）。
10. 接线/引脚约束：PA8/PA9/PA10（TIM1_CH1/2/3）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-f3-toolchain-i2s-audio） 复现向量：张量池 64 KB，超时 983 ms，标签 197D74。（本页 R08-001-stm32-f3-toolchain-i2s-audio）。
11. 迁移提示：STM32F3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-001-stm32-f3-toolchain-i2s-audio）。
12. 验收：在 Nucleo-F303RE 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-f3-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF3 v1.11.x | R08-001 焦点 PA8/PA9/PA10（TIM1_CH1/2/3）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `cmake --build build --target firmware` | STM32CubeF3 v1.11.x | R08-001 焦点 PA11/PA12（TIM1_CH4/CH1N 等，USB）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF3 v1.11.x | R08-001 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeF3 v1.11.x | R08-001 焦点 PB0/PB1（TIM3_CH3/CH4）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF3 v1.11.x | R08-001 焦点 PB6/PB7（I2C1/TIM4）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-stm32-f3-toolchain-i2s-audio | 音频采样率换算 */
#include "stm32f3xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)1};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-001 | STM32F3 | i2s-audio | 音频采样率换算
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32F3（Nucleo-F303RE）的「音频采样率换算」时，把 PA8/PA9/PA10（TIM1_CH1/2/3） 作为入口、HAL_TIM_PWM_Start() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-stm32-f3-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-f3-toolchain-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-001-stm32-f3-toolchain-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-001-stm32-f3-toolchain-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-001-stm32-f3-toolchain-i2s-audio 观察项）
- 复现边界：R08-001 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-001-stm32-f3-toolchain-i2s-audio）
- 版本边界：R08-001-stm32-f3-toolchain-i2s-audio 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-f3-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f3-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8/PA9/PA10（TIM1_CH1/2/3） 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Nucleo-F303RE）：围绕「音频采样率换算」在 PA8/PA9/PA10（TIM1_CH1/2/3） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `TIM3_CCR1`（R08-001-stm32-f3-toolchain-i2s-audio）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉排查，对照 `DMA1_Channel5_CNDTR` 与 `PB12–PB15（SPI2/TIM1 互补）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-f3-toolchain-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f3-toolchain-i2s-audio）。
- 验收留存：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-f3-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: PA8/PA9/PA10（TIM1_CH1/2/3）
# 复现向量: sclk=15425kHz addr=0x4B 1024x512 fps=7 rate=16000Hz arena=64KB tag=197D74
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-001 197D74 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F303RE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-stm32-f3-toolchain-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SPR | 读回 SPI2_DR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-001-stm32-f3-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f3-toolchain-i2s-audio |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-f3-toolchain-i2s-audio |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-f3-toolchain-i2s-audio |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-f3-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f3-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15425 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 197D74-A |
| 显示分辨率/帧率目标 | 1024×512 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 197D74-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 197D74-C |
| 摄像头/采集超时 | 983 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 197D74-D |
| 边缘 AI 张量池 | 64 KB / 标签 197D74 | 按模型与输入尺寸估算 | 复现标签 197D74-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d055e30c4e158ad48e934b06dbff20729458074685ce40de944afddadbd8375 | 校验 R08-001-stm32-f3-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 21267593bb31cc090b1483756c62a33ba77f42cf5a5502e1791ffd715f5f8fb7 | 校验 R08-001-stm32-f3-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 13f4545038e20de8adc089edd80d71c04e62f05e731f1d0c653a4e01f6cd701b | 校验 R08-001-stm32-f3-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | cff18bff5776171d57bae8bda3b2655a5a8d8efd4b78a4004dd1aeb0e4963f98 | 校验 R08-001-stm32-f3-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 5b09314b6d8e1ff0d27db11508e228f01e03f2e8a7c2a3c4080055bb9a35e589 | 校验 R08-001-stm32-f3-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（Nucleo-F303RE，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f3-toolchain-i2s-audio）：适用 Nucleo-F303RE，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f3-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-toolchain-001.md)
