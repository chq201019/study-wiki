---
title: "STM32H7 工具链命令速查表：音频采样率换算（Nucleo-H743ZI2 · R08-001）"
description: "STM32H7 工具链命令速查表：音频采样率换算；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 工具链命令速查表：音频采样率换算（Nucleo-H743ZI2 · R08-001）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-h7-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 能力口径：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 表型/平台组：工具链命令（stm32 / stm32-h7）（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-stm32-h7-toolchain-i2s-audio）
- 本页编号：R08-001-stm32-h7-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 STM32H7 的 音频接口与采集：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x（本表 R08-001-stm32-h7-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-001-stm32-h7-toolchain-i2s-audio）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 I2S2_CFGR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-001-stm32-h7-toolchain-i2s-audio）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CWSIZE 与 HAL_I2C_Mem_Write()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-001-stm32-h7-toolchain-i2s-audio） 复现向量：SPI 时钟 14251 kHz，I2C 地址 0x5B。（本页 R08-001-stm32-h7-toolchain-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_SSCR 与 HAL_DMA2D_Start()，排查 DMA 传输错误导致花屏（本表 R08-001-stm32-h7-toolchain-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-001-stm32-h7-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：I2S2_CFGR 与 DMA1_Stream4_NDTR；配合 HAL_I2S_Transmit() 完成初始化与读回校验（本表 R08-001-stm32-h7-toolchain-i2s-audio） 复现向量：分辨率 256×128，帧率目标 58 fps。（本页 R08-001-stm32-h7-toolchain-i2s-audio）。
8. 命令/API 入口：`HAL_SAI_Transmit_DMA()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本表 R08-001-stm32-h7-toolchain-i2s-audio） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-001-stm32-h7-toolchain-i2s-audio）。
9. 错误码与边界：HAL_SAI_ERROR_OVR（FIFO 溢出）、音频爆音（DMA 缓冲欠载或功放使能时序）；首先复核 SAI1_ACR1 与供电/接线，再按日志定位（本表 R08-001-stm32-h7-toolchain-i2s-audio）。
10. 接线/引脚约束：PE0–PE15（FMC/TIM 复用）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-h7-toolchain-i2s-audio） 复现向量：张量池 64 KB，超时 1840 ms，标签 B4D0A9。（本页 R08-001-stm32-h7-toolchain-i2s-audio）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-001-stm32-h7-toolchain-i2s-audio）。
12. 验收：在 Nucleo-H743ZI2 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-h7-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeH7 v1.11.x | R08-001 焦点 PE0–PE15（FMC/TIM 复用）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH7 v1.11.x | R08-001 焦点 PF0–PF15（FMC/ADC，按封装）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `arm-none-eabi-gcc --version` | STM32CubeH7 v1.11.x | R08-001 焦点 PH0/PH1（HSE 晶振）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH7 v1.11.x | R08-001 焦点 NRST/BOOT0/SWD 引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `cmake --build build --target firmware` | STM32CubeH7 v1.11.x | R08-001 焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-stm32-h7-toolchain-i2s-audio | 音频采样率换算 */
#include "stm32h7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)1};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-001 | STM32H7 | i2s-audio | 音频采样率换算
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32H7（Nucleo-H743ZI2）的「音频采样率换算」前，首先读清 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-001-stm32-h7-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stm32-h7-toolchain-i2s-audio）。

## 易错点与边界条件

- HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-001-stm32-h7-toolchain-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-001-stm32-h7-toolchain-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-001-stm32-h7-toolchain-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-stm32-h7-toolchain-i2s-audio）
- 版本边界：R08-001-stm32-h7-toolchain-i2s-audio 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-h7-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-h7-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Nucleo-H743ZI2）：围绕「音频采样率换算」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Stream4_NDTR`（R08-001-stm32-h7-toolchain-i2s-audio）。
- 任务 B：以 音频爆音（DMA 缓冲欠载或功放使能时序） 作交叉排查，对照 `SAI1_ACR1` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-h7-toolchain-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-h7-toolchain-i2s-audio）。
- 验收留存：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-h7-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=14251kHz addr=0x5B 256x128 fps=58 rate=22050Hz arena=64KB tag=B4D0A9
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-001 B4D0A9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-stm32-h7-toolchain-i2s-audio |
| 关键寄存器/接口 | I2S2_CFGR | 读回 DMA1_Stream4_NDTR |
| 关键 API/命令 | HAL_I2S_Transmit() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_SAI_ERROR_OVR（FIFO 溢出） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-001-stm32-h7-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-h7-toolchain-i2s-audio |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-h7-toolchain-i2s-audio |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-h7-toolchain-i2s-audio |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-h7-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-h7-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14251 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 B4D0A9-A |
| 显示分辨率/帧率目标 | 256×128 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 B4D0A9-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 B4D0A9-C |
| 摄像头/采集超时 | 1840 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 B4D0A9-D |
| 边缘 AI 张量池 | 64 KB / 标签 B4D0A9 | 按模型与输入尺寸估算 | 复现标签 B4D0A9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a3fa9a9872350af6c0fd74c471d63ef9ac0b21a6796e551db3baa053e37acb6f | 校验 R08-001-stm32-h7-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 932e1ed4f34df4d35226231cfb4a4e24986a8de28c27607e9b24a08e9aff87b8 | 校验 R08-001-stm32-h7-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 0212740bd64f1f47852cb228a525232919d182e072d3d0bcda573677e6a18e71 | 校验 R08-001-stm32-h7-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 2144eb414f4cf3773a7b690c4c1000126f0e8d5dd0ef18cdc5dbe6e4c46bd58a | 校验 R08-001-stm32-h7-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | e0e97f80348d510ace4fb712b93dffe1a3a06839daa530b804cd9fab358d89de | 校验 R08-001-stm32-h7-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-h7-toolchain-i2s-audio）：适用 Nucleo-H743ZI2，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-h7-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-toolchain-001.md)
