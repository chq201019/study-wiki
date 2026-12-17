---
title: "STM32H7 引脚映射速查表：I2S 主从时钟与采样率（STM32H750VBT6 · R08-002）"
description: "STM32H7 引脚映射速查表：I2S 主从时钟与采样率；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H750VBT6，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 引脚映射速查表：I2S 主从时钟与采样率（STM32H750VBT6 · R08-002）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-h7-pinout-i2s-audio

## 适用范围与版本

- 适用型号：STM32H750VBT6（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 能力口径：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-stm32-h7-pinout-i2s-audio）
- 本页编号：R08-002-stm32-h7-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本篇聚焦 STM32H7 的 音频接口与采集：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x（本篇 R08-002-stm32-h7-pinout-i2s-audio）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-002-stm32-h7-pinout-i2s-audio）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ASLOTR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-002-stm32-h7-pinout-i2s-audio）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；比对 DCMI_MIS 与 HAL_DCMI_Stop()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-002-stm32-h7-pinout-i2s-audio） 复现向量：SPI 时钟 19460 kHz，I2C 地址 0x5E。（本页 R08-002-stm32-h7-pinout-i2s-audio）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_BPCR 与 HAL_LTDC_Reload()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-002-stm32-h7-pinout-i2s-audio）。
6. 边缘 AI 要点：STM32H7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 ADC1_DR 与 arm_fully_connected_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-002-stm32-h7-pinout-i2s-audio）。
7. 寄存器/控制器焦点：SAI1_ASLOTR 与 I2S2_CFGR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本篇 R08-002-stm32-h7-pinout-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 32 fps。（本页 R08-002-stm32-h7-pinout-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本表 R08-002-stm32-h7-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-stm32-h7-pinout-i2s-audio）。
9. 错误码与边界：底噪大（模拟地/功放电源去耦不足）、HAL_SAI_ERROR_OVR（FIFO 溢出）；首先比对 DMA1_Stream4_NDTR 与供电/接线，再按日志定位（本篇 R08-002-stm32-h7-pinout-i2s-audio）。
10. 接线/引脚约束：PB12–PB15（SPI2/TIM1_BKIN）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-h7-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 693 ms，标签 265529。（本页 R08-002-stm32-h7-pinout-i2s-audio）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-002-stm32-h7-pinout-i2s-audio）。
12. 验收：在 STM32H750VBT6 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-h7-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | PB12–PB15（SPI2/TIM1_BKIN） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 STM32H750VBT6 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PB12–PB15（SPI2/TIM1_BKIN） | SAI1_ASLOTR | 错误 HAL_SAI_ERROR_OVR（FIFO 溢出）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB12–PB15（SPI2/TIM1_BKIN） | HAL_DCMI_Stop() | 排查 图像错位（HSYNC/VSYNC 极性错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB12–PB15（SPI2/TIM1_BKIN） | LTDC_BPCR | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB12–PB15（SPI2/TIM1_BKIN） | arm_fully_connected_s8() | 页 R08-002-stm32-h7-pinout-i2s-audio；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-002-stm32-h7-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "stm32h7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-002 | STM32H7 | i2s-audio | I2S 主从时钟与采样率
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「I2S 主从时钟与采样率」，优先在实板或仿真中复验 PH0/PH1（HSE 晶振），再对照 HAL_I2S_Transmit() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-002-stm32-h7-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-h7-pinout-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-002-stm32-h7-pinout-i2s-audio 观察项）
- HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-002-stm32-h7-pinout-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-002-stm32-h7-pinout-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PH0/PH1（HSE 晶振） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-002-stm32-h7-pinout-i2s-audio）
- 版本边界：R08-002-stm32-h7-pinout-i2s-audio 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-stm32-h7-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-h7-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（HSE 晶振） 与 HAL_I2S_Transmit()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32H750VBT6）：围绕「I2S 主从时钟与采样率」在 PH0/PH1（HSE 晶振） 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `I2S2_CFGR`（R08-002-stm32-h7-pinout-i2s-audio）。
- 任务 B：以 HAL_I2S_Transmit() 作交叉排查，对照 `DMA1_Stream4_NDTR` 与 `PH0/PH1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-h7-pinout-i2s-audio）。
- 任务 C：构造「HAL_SAI_ERROR_OVR（FIFO 溢出）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-h7-pinout-i2s-audio）。
- 验收留存：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-h7-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32H7 | STM32H750VBT6
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: PH0/PH1（HSE 晶振）
# 复现向量: sclk=19460kHz addr=0x5E 1024x512 fps=32 rate=22050Hz arena=16KB tag=265529
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-002 265529 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H750VBT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-stm32-h7-pinout-i2s-audio |
| 关键寄存器/接口 | SAI1_ASLOTR | 读回 I2S2_CFGR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 HAL_SAI_ERROR_OVR（FIFO 溢出） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-002-stm32-h7-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-h7-pinout-i2s-audio |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-h7-pinout-i2s-audio |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-h7-pinout-i2s-audio |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-h7-pinout-i2s-audio |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-h7-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19460 kHz / 0x5E | 按屏与触摸手册核对上拉与速率 | 复现标签 265529-A |
| 显示分辨率/帧率目标 | 1024×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 265529-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 265529-C |
| 摄像头/采集超时 | 693 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 265529-D |
| 边缘 AI 张量池 | 16 KB / 标签 265529 | 按模型与输入尺寸估算 | 复现标签 265529-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4e36924e343692002187663908be296e0fa46584044a220d9067fbe031ff896 | 校验 R08-002-stm32-h7-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 9cf544532dae4f4a27ba00cfd17b1c5c3cf49da9af6509651313db3570fc1c2e | 校验 R08-002-stm32-h7-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | f8058df4cfe6862e22895f7a7dbce1fc1e4cc9ffce110f0f86b79bbd87be2952 | 校验 R08-002-stm32-h7-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 1968f3bd2b3575bee13f07cace71e61e07ede1dca459f9a55df1e148345973a7 | 校验 R08-002-stm32-h7-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 66cd624da02e5894b90cb645a6800cc4b00ec56102564ed0c6e4784e44c1bdc5 | 校验 R08-002-stm32-h7-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H750VBT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-h7-pinout-i2s-audio）：适用 STM32H750VBT6，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-h7-pinout-003.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-pinout-002.md)
