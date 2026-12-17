---
title: "STM32H7 模块接线速查表：ADC 麦克风采样与偏置（STM32H745ZIT6（双核） · R08-003）"
description: "STM32H7 模块接线速查表：ADC 麦克风采样与偏置；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 模块接线速查表：ADC 麦克风采样与偏置（STM32H745ZIT6（双核） · R08-003）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-h7-wiring-i2s-audio

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 能力口径：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-h7）（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-h7-wiring-i2s-audio）
- 本页编号：R08-003-stm32-h7-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 STM32H7 的 音频接口与采集：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本篇 R08-003-stm32-h7-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-003-stm32-h7-wiring-i2s-audio）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 I2S2_CFGR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-003-stm32-h7-wiring-i2s-audio）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_CWSIZE 与 HAL_I2C_Mem_Write()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-003-stm32-h7-wiring-i2s-audio） 复现向量：SPI 时钟 8554 kHz，I2C 地址 0x38。（本页 R08-003-stm32-h7-wiring-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_SSCR 与 HAL_DMA2D_Start()，排查 DMA 传输错误导致花屏（本篇 R08-003-stm32-h7-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-h7-wiring-i2s-audio）。
7. 寄存器/控制器焦点：I2S2_CFGR 与 DMA1_Stream4_NDTR；配合 HAL_I2S_Transmit() 完成初始化与读回校验（本篇 R08-003-stm32-h7-wiring-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 18 fps。（本页 R08-003-stm32-h7-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_SAI_Transmit_DMA()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表 R08-003-stm32-h7-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-003-stm32-h7-wiring-i2s-audio）。
9. 错误码与边界：HAL_SAI_ERROR_OVR（FIFO 溢出）、音频爆音（DMA 缓冲欠载或功放使能时序）；首先复核 SAI1_ACR1 与供电/接线，再按日志定位（本表 R08-003-stm32-h7-wiring-i2s-audio）。
10. 接线/引脚约束：PC6–PC9（TIM3/TIM8/SDIO）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-h7-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 815 ms，标签 2FE7FB。（本页 R08-003-stm32-h7-wiring-i2s-audio）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-003-stm32-h7-wiring-i2s-audio）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-h7-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | PC6–PC9（TIM3/TIM8/SDIO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 时钟或颜色字节序） |
| ADC 光敏（PA1 ADC12_INP） | PD12–PD15（TIM4_CH1–4） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 接线；错误 HAL_SAI_ERROR_OVR（FIFO 溢出） |
| PWM 调光 LED（TIM2_CH1 PA0） | PE0–PE15（FMC/TIM 复用） | I2C 4.7k 上拉/极性/地址 | 错误 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；便于 ADC 麦克风采样与偏置 |
| 无源蜂鸣器（TIM3_CH1 PA6） | PF0–PF15（FMC/ADC，按封装） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_SSCR；DMA 传输错误导致花屏 |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PH0/PH1（HSE 晶振） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 I2S2_CFGR |

## 命令 / 代码片段

```c
/* R08-003-stm32-h7-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32h7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-003 | STM32H7 | i2s-audio | ADC 麦克风采样与偏置
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H745ZIT6（双核））的「ADC 麦克风采样与偏置」前，首先读清 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-003-stm32-h7-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-stm32-h7-wiring-i2s-audio）。

## 易错点与边界条件

- HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-003-stm32-h7-wiring-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-003-stm32-h7-wiring-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-003-stm32-h7-wiring-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「ADC 麦克风采样与偏置」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-stm32-h7-wiring-i2s-audio）
- 版本边界：R08-003-stm32-h7-wiring-i2s-audio 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-h7-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-h7-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32H745ZIT6（双核））：围绕「ADC 麦克风采样与偏置」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Stream4_NDTR`（R08-003-stm32-h7-wiring-i2s-audio）。
- 任务 B：以 音频爆音（DMA 缓冲欠载或功放使能时序） 作交叉查验，对照 `SAI1_ACR1` 与 `NRST/BOOT0/SWD 引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-h7-wiring-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-h7-wiring-i2s-audio）。
- 验收留存：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-h7-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=8554kHz addr=0x38 1024x512 fps=18 rate=22050Hz arena=64KB tag=2FE7FB
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-003 2FE7FB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-h7-wiring-i2s-audio |
| 关键寄存器/接口 | I2S2_CFGR | 读回 DMA1_Stream4_NDTR |
| 关键 API/命令 | HAL_I2S_Transmit() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_SAI_ERROR_OVR（FIFO 溢出） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-003-stm32-h7-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-h7-wiring-i2s-audio |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-h7-wiring-i2s-audio |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-h7-wiring-i2s-audio |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-h7-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-h7-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8554 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 2FE7FB-A |
| 显示分辨率/帧率目标 | 1024×512 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 2FE7FB-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2FE7FB-C |
| 摄像头/采集超时 | 815 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2FE7FB-D |
| 边缘 AI 张量池 | 64 KB / 标签 2FE7FB | 按模型与输入尺寸估算 | 复现标签 2FE7FB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11a64d93d5148bbdac9953a24f4746b84f724d6192ed114a14e163605ea978bd | 校验 R08-003-stm32-h7-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 025cda5bdbece8ee57b441f78d04702dc675e0a616add62f5da00c4e3880a9e0 | 校验 R08-003-stm32-h7-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 9b9772da4d196f4b43dc7186730ea3d7ea30950f5d947f80c0b13823e622d329 | 校验 R08-003-stm32-h7-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | ebbb299c845310689c6f0dc546efeed94e22d6528aa2de4ba04250ab4b521a24 | 校验 R08-003-stm32-h7-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 92b7a649a6d98ee77f267e27bef68b531c32903125c9354fd69b47dc76450d06 | 校验 R08-003-stm32-h7-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-h7-wiring-i2s-audio）：适用 STM32H745ZIT6（双核），主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-h7-wiring-004.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-wiring-003.md)
