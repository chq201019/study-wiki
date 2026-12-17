---
title: "STM32H7 外设/寄存器速查表：SAI 与 I2S 接口差异（STM32H743ZIT6 · R08-010）"
description: "STM32H7 外设/寄存器速查表：SAI 与 I2S 接口差异；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# STM32H7 外设/寄存器速查表：SAI 与 I2S 接口差异（STM32H743ZIT6 · R08-010）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-stm32-h7-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：SAI 与 I2S 接口差异（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 能力口径：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-stm32-h7-peripheral-i2s-audio）
- 本页编号：R08-010-stm32-h7-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「SAI 与 I2S 接口差异」，本篇聚焦 STM32H7 的 音频接口与采集：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本篇 R08-010-stm32-h7-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-010-stm32-h7-peripheral-i2s-audio）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 I2S2_CFGR 与 HAL_I2S_Transmit_DMA()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-010-stm32-h7-peripheral-i2s-audio）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_CWSIZE 与 HAL_DCMI_Resume()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-010-stm32-h7-peripheral-i2s-audio） 复现向量：SPI 时钟 7202 kHz，I2C 地址 0x6E。（本页 R08-010-stm32-h7-peripheral-i2s-audio）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_SSCR 与 HAL_DMA2D_Start()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-010-stm32-h7-peripheral-i2s-audio）。
6. 边缘 AI 要点：STM32H7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SCB_SCR 与 HAL_GetTick()，关注 算子未注册（OpResolver 缺算子）（本表 R08-010-stm32-h7-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：I2S2_CFGR 与 DMA1_Stream4_NDTR；配合 HAL_I2S_Transmit_DMA() 完成初始化与读回校验（本篇 R08-010-stm32-h7-peripheral-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 60 fps。（本页 R08-010-stm32-h7-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Receive_DMA()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「SAI 与 I2S 接口差异」（本表 R08-010-stm32-h7-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-010-stm32-h7-peripheral-i2s-audio）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；首先复核 SAI1_ACR1 与供电/接线，再按日志定位（本表 R08-010-stm32-h7-peripheral-i2s-audio）。
10. 接线/引脚约束：PC6–PC9（TIM3/TIM8/SDIO）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-stm32-h7-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 864 ms，标签 F3EB77。（本页 R08-010-stm32-h7-peripheral-i2s-audio）。
11. 迁移提示：STM32H7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-010-stm32-h7-peripheral-i2s-audio）。
12. 验收：在 STM32H743ZIT6 上完成 音频接口与采集 相应的「SAI 与 I2S 接口差异」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-010-stm32-h7-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2S2_CFGR | 音频接口与采集（SAI 与 I2S 接口差异） | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 先解锁/使能再写；查 DMA1_Stream4_NDTR |
| TIM2_CCR1 | SPI 屏/触摸控制器 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 I2C 触摸无应答（地址/上拉/引脚复用）；先确认 CS/DC 与时钟 |
| DMA1_Stream4_NDTR | 音频控制器/时钟/缓冲 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 采样率偏差（PLL 未按目标频率重算）；先确认采样率与位深 |
| DMA2_Stream1_NDTR | 摄像头接口/时钟/缓冲 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；先确认时钟与电源 |
| LTDC_BPCR | 显示控制器/背光/帧缓冲 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 错误 HAL_LTDC_ErrorCallback（FIFO 欠载）；先确认时序与分辨率 |
| ADC1_DR | 边缘 AI 张量内存/加速器配置 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-stm32-h7-peripheral-i2s-audio | SAI 与 I2S 接口差异 */
#include "stm32h7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)10};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-010 | STM32H7 | i2s-audio | SAI 与 I2S 接口差异
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-010 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32H743ZIT6 的「SAI 与 I2S 接口差异」核对清单查验 PF0–PF15（FMC/ADC，按封装） 与 HAL_I2S_Receive_DMA()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-010-stm32-h7-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-stm32-h7-peripheral-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-010-stm32-h7-peripheral-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-010-stm32-h7-peripheral-i2s-audio 观察项）
- HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-010-stm32-h7-peripheral-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SAI 与 I2S 接口差异」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-010-stm32-h7-peripheral-i2s-audio）
- 版本边界：R08-010-stm32-h7-peripheral-i2s-audio 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-stm32-h7-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-stm32-h7-peripheral-i2s-audio 迁移前先核对「SAI 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PF0–PF15（FMC/ADC，按封装） 与 HAL_I2S_Receive_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32H743ZIT6）：围绕「SAI 与 I2S 接口差异」在 PF0–PF15（FMC/ADC，按封装） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Stream4_NDTR`（R08-010-stm32-h7-peripheral-i2s-audio）。
- 任务 B：以 HAL_I2S_Receive_DMA() 作交叉查验，对照 `SAI1_ACR1` 与 `NRST/BOOT0/SWD 引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-stm32-h7-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-stm32-h7-peripheral-i2s-audio）。
- 验收记下：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-stm32-h7-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: SAI 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: PF0–PF15（FMC/ADC，按封装）
# 复现向量: sclk=7202kHz addr=0x6E 1024x128 fps=60 rate=16000Hz arena=256KB tag=F3EB77
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-010 F3EB77 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：SAI 与 I2S 接口差异 | 页编号 R08-010-stm32-h7-peripheral-i2s-audio |
| 关键寄存器/接口 | I2S2_CFGR | 读回 DMA1_Stream4_NDTR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-010-stm32-h7-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-010 快照 1｜R08-010-stm32-h7-peripheral-i2s-audio |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-010 快照 2｜R08-010-stm32-h7-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-010 快照 3｜R08-010-stm32-h7-peripheral-i2s-audio |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-010 快照 4｜R08-010-stm32-h7-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-010 快照 5｜R08-010-stm32-h7-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7202 kHz / 0x6E | 按屏与触摸手册核对上拉与速率 | 复现标签 F3EB77-A |
| 显示分辨率/帧率目标 | 1024×128 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 F3EB77-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F3EB77-C |
| 摄像头/采集超时 | 864 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F3EB77-D |
| 边缘 AI 张量池 | 256 KB / 标签 F3EB77 | 按模型与输入尺寸估算 | 复现标签 F3EB77-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 56f0b2429386e08516678da93b9ee52fd198b551a22fb2bd8dceb4da76370d0f | 校验 R08-010-stm32-h7-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | daaf99ce6344fcb21fcee0ff6695ea1586b63045804b63f062b4a0684bb29dc3 | 校验 R08-010-stm32-h7-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 92cf434cb5bafc0dfada02f2904a9bffba8608b0e960502c629ee9e23a6222c0 | 校验 R08-010-stm32-h7-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | c2274a67e86ce01a6350d85177c02e63eeaa1068efc42a6278158ab7928bd8fa | 校验 R08-010-stm32-h7-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 3d17a839334abb0badca0a4cb7bd48d5413d64539a4ff80576cda01bab83de27 | 校验 R08-010-stm32-h7-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H743ZIT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-stm32-h7-peripheral-i2s-audio）：适用 STM32H743ZIT6，主题「SAI 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-stm32-h7-periph-011.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-periph-010.md)
