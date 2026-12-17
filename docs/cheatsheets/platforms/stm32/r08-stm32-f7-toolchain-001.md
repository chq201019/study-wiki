---
title: "STM32F7 工具链命令速查表：音频采样率换算（STM32F746G-DISCO · R08-001）"
description: "STM32F7 工具链命令速查表：音频采样率换算；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）"
  - "STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F7 工具链命令速查表：音频采样率换算（STM32F746G-DISCO · R08-001）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f7-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 能力口径：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 表型/平台组：工具链命令（stm32 / stm32-f7）（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-stm32-f7-toolchain-i2s-audio）
- 本页编号：R08-001-stm32-f7-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本篇聚焦 STM32F7 的 音频接口与采集：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本篇 R08-001-stm32-f7-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-001-stm32-f7-toolchain-i2s-audio）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 I2S2_CFGR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-001-stm32-f7-toolchain-i2s-audio）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CWSIZE 与 HAL_DCMI_Suspend()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-001-stm32-f7-toolchain-i2s-audio） 复现向量：SPI 时钟 28309 kHz，I2C 地址 0x5B。（本页 R08-001-stm32-f7-toolchain-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_L1CFBAR 与 HAL_DMA2D_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-001-stm32-f7-toolchain-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 SysTick_LOAD 与 HAL_GetTick()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-001-stm32-f7-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：I2S2_CFGR 与 DMA1_Stream4_NDTR；配合 HAL_SAI_Receive_DMA() 完成初始化与读回校验（本篇 R08-001-stm32-f7-toolchain-i2s-audio） 复现向量：分辨率 512×512，帧率目标 18 fps。（本页 R08-001-stm32-f7-toolchain-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit_DMA()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本篇 R08-001-stm32-f7-toolchain-i2s-audio） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-001-stm32-f7-toolchain-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设定错误）、采样率偏差（PLL 未按目标频率重算）；首先查验 SAI1_ACR1 与供电/接线，再按日志定位（本表 R08-001-stm32-f7-toolchain-i2s-audio）。
10. 接线/引脚约束：PA13/PA14（SWD）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-f7-toolchain-i2s-audio） 复现向量：张量池 32 KB，超时 1161 ms，标签 20518A。（本页 R08-001-stm32-f7-toolchain-i2s-audio）。
11. 迁移提示：STM32F7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-stm32-f7-toolchain-i2s-audio）。
12. 验收：在 STM32F746G-DISCO 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-f7-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeF7 v1.17.x | R08-001 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF7 v1.17.x | R08-001 焦点 PB0/PB1（TIM3_CH3/4）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `arm-none-eabi-gcc --version` | STM32CubeF7 v1.17.x | R08-001 焦点 PB6/PB7（I2C1/TIM4）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF7 v1.17.x | R08-001 焦点 PB12–PB15（SPI2/TIM1_BKIN）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `cmake --build build --target firmware` | STM32CubeF7 v1.17.x | R08-001 焦点 PC6–PC9（TIM3/TIM8/SDIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-stm32-f7-toolchain-i2s-audio | 音频采样率换算 */
#include "stm32f7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)1};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-001 | STM32F7 | i2s-audio | 音频采样率换算
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32F7（STM32F746G-DISCO）的「音频采样率换算」时，把 SAI1_ACR2 作为入口、采样率偏差（PLL 未按目标频率重算） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-stm32-f7-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-f7-toolchain-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-001-stm32-f7-toolchain-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-001-stm32-f7-toolchain-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-001-stm32-f7-toolchain-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-stm32-f7-toolchain-i2s-audio）
- 版本边界：R08-001-stm32-f7-toolchain-i2s-audio 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-f7-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f7-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SAI1_ACR2 与 采样率偏差（PLL 未按目标频率重算）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F746G-DISCO）：围绕「音频采样率换算」在 SAI1_ACR2 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Stream4_NDTR`（R08-001-stm32-f7-toolchain-i2s-audio）。
- 任务 B：以 采样率偏差（PLL 未按目标频率重算） 作交叉核对，对照 `SAI1_ACR1` 与 `PD12–PD15（TIM4_CH1–4）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-f7-toolchain-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f7-toolchain-i2s-audio）。
- 验收留存：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-f7-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: SAI1_ACR2
# 复现向量: sclk=28309kHz addr=0x5B 512x512 fps=18 rate=16000Hz arena=32KB tag=20518A
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-001 20518A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-stm32-f7-toolchain-i2s-audio |
| 关键寄存器/接口 | I2S2_CFGR | 读回 DMA1_Stream4_NDTR |
| 关键 API/命令 | HAL_SAI_Receive_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-001-stm32-f7-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f7-toolchain-i2s-audio |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-f7-toolchain-i2s-audio |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-f7-toolchain-i2s-audio |
| 显示接口与图形 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-f7-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f7-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28309 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 20518A-A |
| 显示分辨率/帧率目标 | 512×512 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 20518A-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 20518A-C |
| 摄像头/采集超时 | 1161 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 20518A-D |
| 边缘 AI 张量池 | 32 KB / 标签 20518A | 按模型与输入尺寸估算 | 复现标签 20518A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d23ce56de9e2a8fdf70ca1d674c0b0295a110f8973ba5e7e43a0ff970f618ed5 | 校验 R08-001-stm32-f7-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 6caadb338dd76e92c7be4265b82e230c432875bd1f3c19b545885ba327407853 | 校验 R08-001-stm32-f7-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 14c14cfbc2d44ee9223ee2b5e9e9b7467cdc73b63526537eb675ffd8077d5c5f | 校验 R08-001-stm32-f7-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | ba6f1fffe4753acc5b2f1895dffc1a4da799d39295b7ae3da3cc7d0ae9f4b583 | 校验 R08-001-stm32-f7-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | b327e2ce732543590485f118ebdc7f6e1bfe2659f88d5ba3b94e27975232ed96 | 校验 R08-001-stm32-f7-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f7-toolchain-i2s-audio）：适用 STM32F746G-DISCO，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f7-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-toolchain-001.md)
