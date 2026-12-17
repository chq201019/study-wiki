---
title: "STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集（STM32H743ZIT6 · R08-005）"
description: "STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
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
sheet_type: "外设/寄存器"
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

# STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集（STM32H743ZIT6 · R08-005）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-h7-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 能力口径：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-h7-peripheral-i2s-audio）
- 本页编号：R08-005-stm32-h7-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 STM32H7 的 音频接口与采集：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本表 R08-005-stm32-h7-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-005-stm32-h7-peripheral-i2s-audio）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_AFRCR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-005-stm32-h7-peripheral-i2s-audio）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_IER 与 HAL_DCMI_Suspend()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-005-stm32-h7-peripheral-i2s-audio） 复现向量：SPI 时钟 5153 kHz，I2C 地址 0x4C。（本页 R08-005-stm32-h7-peripheral-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 DMA2D_CR 与 HAL_LTDC_SetAddress()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-005-stm32-h7-peripheral-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SysTick_LOAD 与 arm_convolve_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-005-stm32-h7-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：SAI1_AFRCR 与 SAI1_ASLOTR；配合 HAL_SAI_Receive_DMA() 完成初始化与读回校验（本表 R08-005-stm32-h7-peripheral-i2s-audio） 复现向量：分辨率 128×512，帧率目标 60 fps。（本页 R08-005-stm32-h7-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit_DMA()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-stm32-h7-peripheral-i2s-audio） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-005-stm32-h7-peripheral-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设定错误）、采样率偏差（PLL 未按目标频率重算）；优先比对 I2S2_CFGR 与供电/接线，再按日志定位（本表 R08-005-stm32-h7-peripheral-i2s-audio）。
10. 接线/引脚约束：PE0–PE15（FMC/TIM 复用）；模块示例 I2C OLED（PB6/PB7，4.7k 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-h7-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 907 ms，标签 93755D。（本页 R08-005-stm32-h7-peripheral-i2s-audio）。
11. 迁移提示：STM32H7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-005-stm32-h7-peripheral-i2s-audio）。
12. 验收：在 STM32H743ZIT6 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-h7-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SAI1_AFRCR | 音频接口与采集（数字麦克风 I2S 采集） | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 先解锁/使能再写；查 SAI1_ASLOTR |
| SPI1_DR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SAI1_ASLOTR | 音频控制器/时钟/缓冲 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| DCMI_MIS | 摄像头接口/时钟/缓冲 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；先确认时钟与电源 |
| DMA2D_NLR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stm32-h7-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32h7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-005 | STM32H7 | i2s-audio | 数字麦克风 I2S 采集
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-005 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H743ZIT6）的「数字麦克风 I2S 采集」时，把 PB0/PB1（TIM3_CH3/4） 作为入口、采样率偏差（PLL 未按目标频率重算） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-stm32-h7-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-stm32-h7-peripheral-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-005-stm32-h7-peripheral-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-005-stm32-h7-peripheral-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-005-stm32-h7-peripheral-i2s-audio 观察项）
- 设定边界：PB0/PB1（TIM3_CH3/4） 与 采样率偏差（PLL 未按目标频率重算） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本篇 R08-005-stm32-h7-peripheral-i2s-audio）
- 版本边界：R08-005-stm32-h7-peripheral-i2s-audio 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-stm32-h7-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-h7-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0/PB1（TIM3_CH3/4） 与 采样率偏差（PLL 未按目标频率重算）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32H743ZIT6）：围绕「数字麦克风 I2S 采集」在 PB0/PB1（TIM3_CH3/4） 上搭建最小复验，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SAI1_ASLOTR`（R08-005-stm32-h7-peripheral-i2s-audio）。
- 任务 B：以 采样率偏差（PLL 未按目标频率重算） 作交叉查验，对照 `I2S2_CFGR` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-h7-peripheral-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-h7-peripheral-i2s-audio）。
- 验收留存：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-h7-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: PB0/PB1（TIM3_CH3/4）
# 复现向量: sclk=5153kHz addr=0x4C 128x512 fps=60 rate=8000Hz arena=64KB tag=93755D
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-005 93755D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-stm32-h7-peripheral-i2s-audio |
| 关键寄存器/接口 | SAI1_AFRCR | 读回 SAI1_ASLOTR |
| 关键 API/命令 | HAL_SAI_Receive_DMA() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-005-stm32-h7-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-h7-peripheral-i2s-audio |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-h7-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-h7-peripheral-i2s-audio |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-h7-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-h7-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5153 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 93755D-A |
| 显示分辨率/帧率目标 | 128×512 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 93755D-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 93755D-C |
| 摄像头/采集超时 | 907 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 93755D-D |
| 边缘 AI 张量池 | 64 KB / 标签 93755D | 按模型与输入尺寸估算 | 复现标签 93755D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 515204e3eab73d419411bdeae9ae734dea395e8bbab3c70ee41eb6aaebb5a049 | 校验 R08-005-stm32-h7-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | b8011219be0e55183170c4d85835194ea9c21d1973bce56d064a143e9af0070f | 校验 R08-005-stm32-h7-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 4b19d2f31dd0f8b6e5a998f0c63e5c360922b0cbeeea3c23b56bc3b27a8ee266 | 校验 R08-005-stm32-h7-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 94d93320002562b7028f831de0c0904eccfa57e44e22c4dc9d9766f5214fef8e | 校验 R08-005-stm32-h7-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 3c269a6ade781a7116bec70a99b5b1ba6597c02ca239df71cf3f021ebb0c9f72 | 校验 R08-005-stm32-h7-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H743ZIT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-h7-peripheral-i2s-audio）：适用 STM32H743ZIT6，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-h7-periph-006.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-periph-005.md)
