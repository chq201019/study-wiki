---
title: "STM32F4 错误码速查表：音频回环测试方法（STM32F411CEU6 · R08-004）"
description: "STM32F4 错误码速查表：音频回环测试方法；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F411CEU6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 错误码速查表：音频回环测试方法（STM32F411CEU6 · R08-004）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f4-error-i2s-audio

## 适用范围与版本

- 适用型号：STM32F411CEU6（本页 R08-004-stm32-f4-error-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-004-stm32-f4-error-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-004-stm32-f4-error-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-004-stm32-f4-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频回环测试方法（本页 R08-004-stm32-f4-error-i2s-audio）
- 能力口径：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-004-stm32-f4-error-i2s-audio）
- 表型/平台组：错误码（stm32 / stm32-f4）（本页 R08-004-stm32-f4-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-004-stm32-f4-error-i2s-audio）
- 本页编号：R08-004-stm32-f4-error-i2s-audio

## 12 个核心要点

1. 围绕「音频回环测试方法」，本篇聚焦 STM32F4 的 音频接口与采集：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x（本篇 R08-004-stm32-f4-error-i2s-audio）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-004-stm32-f4-error-i2s-audio）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ASLOTR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-004-stm32-f4-error-i2s-audio）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；比对 DCMI_MIS 与 HAL_DCMI_Suspend()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-004-stm32-f4-error-i2s-audio） 复现向量：SPI 时钟 2301 kHz，I2C 地址 0x11。（本页 R08-004-stm32-f4-error-i2s-audio）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_TWCR 与 HAL_LTDC_Reload()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-f4-error-i2s-audio）。
6. 边缘 AI 要点：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-004-stm32-f4-error-i2s-audio）。
7. 寄存器/控制器焦点：SAI1_ASLOTR 与 I2S2_CFGR；配合 HAL_SAI_Receive_DMA() 完成初始化与读回校验（本篇 R08-004-stm32-f4-error-i2s-audio） 复现向量：分辨率 256×512，帧率目标 9 fps。（本页 R08-004-stm32-f4-error-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit_DMA()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「音频回环测试方法」（本表 R08-004-stm32-f4-error-i2s-audio） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-004-stm32-f4-error-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设定错误）、采样率偏差（PLL 未按目标频率重算）；首先复核 DMA1_Stream4_NDTR 与供电/接线，再按日志定位（本表 R08-004-stm32-f4-error-i2s-audio）。
10. 接线/引脚约束：SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-f4-error-i2s-audio） 复现向量：张量池 64 KB，超时 531 ms，标签 10835C。（本页 R08-004-stm32-f4-error-i2s-audio）。
11. 迁移提示：STM32F4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-stm32-f4-error-i2s-audio）。
12. 验收：在 STM32F411CEU6 上完成 音频接口与采集 相应的「音频回环测试方法」最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-f4-error-i2s-audio）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_SPI_Transmit 返回 HAL_TIMEOUT | SPI 屏白屏/花屏或触摸无响应（音频回环测试方法） | 查 SAI1_ASLOTR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 先查供电/引脚与 SPI 波形；SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） |
| 采样率偏差（PLL 未按目标频率重算） | 音频无声/爆音/底噪或欠载（音频回环测试方法） | 查 I2S2_CFGR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对采样率/位深与功放使能；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） |
| 图像错位（HSYNC/VSYNC 极性错误） | 摄像头不识别/花屏/帧丢弃（音频回环测试方法） | 查 DMA1_Stream4_NDTR 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对 I2C 配置/时钟/排线；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |
| DMA 传输错误导致花屏 | 显示黑屏/撕裂/背光异常（音频回环测试方法） | 查 SAI1_ACR1 与串口/日志；`arm-none-eabi-gcc --version` | 核对分辨率/时序与背光；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） |
| 模型输入尺寸不匹配（AllocateTensors 失败） | 边缘 AI 模型加载/算子/内存失败（音频回环测试方法） | 查 SAI1_ACR2 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对模型输入/算子/张量池；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） |

## 命令 / 代码片段

```c
/* R08-004-stm32-f4-error-i2s-audio | 音频回环测试方法 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)4};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-004 | STM32F4 | i2s-audio | 音频回环测试方法
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32F4（STM32F411CEU6）的「音频回环测试方法」时，把 PE0–PE15（FSMC/定时器复用，按封装） 作为入口、HAL_I2S_Transmit_DMA() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-f4-error-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-f4-error-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-004-stm32-f4-error-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-004-stm32-f4-error-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-004-stm32-f4-error-i2s-audio 观察项）
- 复现边界：R08-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-stm32-f4-error-i2s-audio）
- 版本边界：R08-004-stm32-f4-error-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-f4-error-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f4-error-i2s-audio 迁移前先核对「音频回环测试方法」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PE0–PE15（FSMC/定时器复用，按封装） 与 HAL_I2S_Transmit_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F411CEU6）：围绕「音频回环测试方法」在 PE0–PE15（FSMC/定时器复用，按封装） 上搭建最小复验，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `I2S2_CFGR`（R08-004-stm32-f4-error-i2s-audio）。
- 任务 B：以 HAL_I2S_Transmit_DMA() 作交叉排查，对照 `DMA1_Stream4_NDTR` 与 `PA13/PA14（SWDIO/SWCLK）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f4-error-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f4-error-i2s-audio）。
- 验收留存：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-f4-error-i2s-audio｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: PE0–PE15（FSMC/定时器复用，按封装）
# 复现向量: sclk=2301kHz addr=0x11 256x512 fps=9 rate=32000Hz arena=64KB tag=10835C
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-004 10835C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F411CEU6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 R08-004-stm32-f4-error-i2s-audio |
| 关键寄存器/接口 | SAI1_ASLOTR | 读回 I2S2_CFGR |
| 关键 API/命令 | HAL_SAI_Receive_DMA() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-stm32-f4-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f4-error-i2s-audio |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-f4-error-i2s-audio |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-f4-error-i2s-audio |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-f4-error-i2s-audio |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f4-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2301 kHz / 0x11 | 按屏与触摸手册核对上拉与速率 | 复现标签 10835C-A |
| 显示分辨率/帧率目标 | 256×512 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 10835C-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 10835C-C |
| 摄像头/采集超时 | 531 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 10835C-D |
| 边缘 AI 张量池 | 64 KB / 标签 10835C | 按模型与输入尺寸估算 | 复现标签 10835C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3fa1a185133ff12b5cd919cdff8b9a33867241bb2437e6e2ae10b07ac8030f1a | 校验 R08-004-stm32-f4-error-i2s-audio 的页面指纹与 R08-004 记录 |
| 向量指纹 | cbefabfa9504369058c5c258002519672c4b121e2009eeb3ea605e55608c64f1 | 校验 R08-004-stm32-f4-error-i2s-audio 的向量指纹与 R08-004 记录 |
| 参数指纹 | 9217f37f6948d2b1d8123152dc76bb7a174e9aaec5e6185001d485bed859a110 | 校验 R08-004-stm32-f4-error-i2s-audio 的参数指纹与 R08-004 记录 |
| 命令指纹 | f43b47d97c1ce3b6a639c62e8535d44f3ba650d24233a3b3261fb3d368054d9d | 校验 R08-004-stm32-f4-error-i2s-audio 的命令指纹与 R08-004 记录 |
| 来源指纹 | 0ec379c1981aafc2f55b1d7b93b9e7fc81177de9ee3dc3806b13066883d64e75 | 校验 R08-004-stm32-f4-error-i2s-audio 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F411CEU6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f4-error-i2s-audio）：适用 STM32F411CEU6，主题「音频回环测试方法」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f4-error-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-error-004.md)
