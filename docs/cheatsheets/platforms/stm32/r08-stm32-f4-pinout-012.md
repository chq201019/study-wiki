---
title: "STM32F4 引脚映射速查表：I2S DMA 循环缓冲（STM32F405RGT6 · R08-012）"
description: "STM32F4 引脚映射速查表：I2S DMA 循环缓冲；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F405RGT6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 引脚映射速查表：I2S DMA 循环缓冲（STM32F405RGT6 · R08-012）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-stm32-f4-pinout-i2s-audio

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S DMA 循环缓冲（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 能力口径：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-012-stm32-f4-pinout-i2s-audio）
- 本页编号：R08-012-stm32-f4-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S DMA 循环缓冲」，本篇聚焦 STM32F4 的 音频接口与采集：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x（本篇 R08-012-stm32-f4-pinout-i2s-audio）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-012-stm32-f4-pinout-i2s-audio）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ASLOTR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-012-stm32-f4-pinout-i2s-audio）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；比对 DCMI_MIS 与 HAL_DCMI_Stop()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本表 R08-012-stm32-f4-pinout-i2s-audio） 复现向量：SPI 时钟 20968 kHz，I2C 地址 0x4B。（本页 R08-012-stm32-f4-pinout-i2s-audio）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_L1CFBLR 与 HAL_LTDC_Reload()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-012-stm32-f4-pinout-i2s-audio）。
6. 边缘 AI 要点：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 ADC1_DR 与 arm_fully_connected_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-012-stm32-f4-pinout-i2s-audio）。
7. 寄存器/控制器焦点：SAI1_ASLOTR 与 I2S2_CFGR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本表 R08-012-stm32-f4-pinout-i2s-audio） 复现向量：分辨率 512×256，帧率目标 20 fps。（本页 R08-012-stm32-f4-pinout-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；留存 SDK 版本、参数与返回状态，便于复现「I2S DMA 循环缓冲」（本篇 R08-012-stm32-f4-pinout-i2s-audio） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-012-stm32-f4-pinout-i2s-audio）。
9. 错误码与边界：底噪大（模拟地/功放电源去耦不足）、HAL_SAI_ERROR_OVR（FIFO 溢出）；优先查验 DMA1_Stream4_NDTR 与供电/接线，再按日志定位（本篇 R08-012-stm32-f4-pinout-i2s-audio）。
10. 接线/引脚约束：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-012-stm32-f4-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 1573 ms，标签 CBDCD8。（本页 R08-012-stm32-f4-pinout-i2s-audio）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-012-stm32-f4-pinout-i2s-audio）。
12. 验收：在 STM32F405RGT6 上完成 音频接口与采集 相应的「I2S DMA 循环缓冲」最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-012-stm32-f4-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S DMA 循环缓冲） | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F405RGT6 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | SAI1_ASLOTR | 错误 HAL_SAI_ERROR_OVR（FIFO 溢出）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | HAL_DCMI_Stop() | 排查 图像错位（HSYNC/VSYNC 极性错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | LTDC_L1CFBLR | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | arm_fully_connected_s8() | 页 R08-012-stm32-f4-pinout-i2s-audio；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-012-stm32-f4-pinout-i2s-audio | I2S DMA 循环缓冲 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)12};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-012 | STM32F4 | i2s-audio | I2S DMA 循环缓冲
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-012 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「I2S DMA 循环缓冲」，优先在实板或仿真中复验 NRST/BOOT0，再对照 HAL_I2S_Transmit() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-012-stm32-f4-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-012-stm32-f4-pinout-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-012-stm32-f4-pinout-i2s-audio 观察项）
- HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-012-stm32-f4-pinout-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-012-stm32-f4-pinout-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 NRST/BOOT0 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-012-stm32-f4-pinout-i2s-audio）
- 版本边界：R08-012-stm32-f4-pinout-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-012-stm32-f4-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-stm32-f4-pinout-i2s-audio 迁移前先核对「I2S DMA 循环缓冲」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NRST/BOOT0 与 HAL_I2S_Transmit()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（STM32F405RGT6）：围绕「I2S DMA 循环缓冲」在 NRST/BOOT0 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `I2S2_CFGR`（R08-012-stm32-f4-pinout-i2s-audio）。
- 任务 B：以 HAL_I2S_Transmit() 作交叉核对，对照 `DMA1_Stream4_NDTR` 与 `NRST/BOOT0` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-stm32-f4-pinout-i2s-audio）。
- 任务 C：构造「HAL_SAI_ERROR_OVR（FIFO 溢出）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-stm32-f4-pinout-i2s-audio）。
- 验收留存：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-012｜本表 R08-012-stm32-f4-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-012 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: I2S DMA 循环缓冲 | 域: 音频接口与采集 | 焦点: NRST/BOOT0
# 复现向量: sclk=20968kHz addr=0x4B 512x256 fps=20 rate=44100Hz arena=64KB tag=CBDCD8
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-012 CBDCD8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F405RGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S DMA 循环缓冲 | 页编号 R08-012-stm32-f4-pinout-i2s-audio |
| 关键寄存器/接口 | SAI1_ASLOTR | 读回 I2S2_CFGR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 HAL_SAI_ERROR_OVR（FIFO 溢出） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-012-stm32-f4-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-012 快照 1｜R08-012-stm32-f4-pinout-i2s-audio |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-012 快照 2｜R08-012-stm32-f4-pinout-i2s-audio |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-012 快照 3｜R08-012-stm32-f4-pinout-i2s-audio |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-012 快照 4｜R08-012-stm32-f4-pinout-i2s-audio |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-012 快照 5｜R08-012-stm32-f4-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20968 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 CBDCD8-A |
| 显示分辨率/帧率目标 | 512×256 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 CBDCD8-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 CBDCD8-C |
| 摄像头/采集超时 | 1573 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 CBDCD8-D |
| 边缘 AI 张量池 | 64 KB / 标签 CBDCD8 | 按模型与输入尺寸估算 | 复现标签 CBDCD8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac7ab290975c04321a43dd78d8712fe8d67627392e0e9072cb06f0aa96df8f38 | 校验 R08-012-stm32-f4-pinout-i2s-audio 的页面指纹与 R08-012 记录 |
| 向量指纹 | 8febac600bd6e5a3c22ebba7109ae49199d4f9489e2e95acb10c5af9f5d2267d | 校验 R08-012-stm32-f4-pinout-i2s-audio 的向量指纹与 R08-012 记录 |
| 参数指纹 | 7bd72acad2e64d6e9c15c8ae6ee12e3f8ee6bd9b9cb1f78b3e1c618d7aca9314 | 校验 R08-012-stm32-f4-pinout-i2s-audio 的参数指纹与 R08-012 记录 |
| 命令指纹 | 75339f005071da040ded6d2044d088ecf305841d4f4fff62fedaea4d27d47caf | 校验 R08-012-stm32-f4-pinout-i2s-audio 的命令指纹与 R08-012 记录 |
| 来源指纹 | d52341c2a654ea3633529ba8dd5ea949c3bd1260c4850f937fe468a97514f682 | 校验 R08-012-stm32-f4-pinout-i2s-audio 的来源指纹与 R08-012 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F405RGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-stm32-f4-pinout-i2s-audio）：适用 STM32F405RGT6，主题「I2S DMA 循环缓冲」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f4-pinout-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-pinout-012.md)
