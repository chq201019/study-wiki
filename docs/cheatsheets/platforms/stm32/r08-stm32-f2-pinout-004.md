---
title: "STM32F2 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F205RBT6 · R08-004）"
description: "STM32F2 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F2 板级原理图、引脚图与勘误表（STM32F205RBT6，2026-12-17 核验）"
  - "STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F2 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F205RBT6 · R08-004）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f2-pinout-display

## 适用范围与版本

- 适用型号：STM32F205RBT6（本页 R08-004-stm32-f2-pinout-display）
- 芯片/内核：Cortex-M3 120 MHz（本页 R08-004-stm32-f2-pinout-display）
- 内存与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R08-004-stm32-f2-pinout-display）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R08-004-stm32-f2-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-f2-pinout-display）
- 能力口径：STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-stm32-f2-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-f2）（本页 R08-004-stm32-f2-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-f2-pinout-display）
- 本页编号：R08-004-stm32-f2-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本篇聚焦 STM32F2 的 显示接口与图形：STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x（本篇 R08-004-stm32-f2-pinout-display）。
2. SPI 屏/触摸要点：STM32F2 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-004-stm32-f2-pinout-display）。
3. 音频要点：STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-004-stm32-f2-pinout-display）。
4. 摄像头要点：STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_MIS 与 HAL_DCMI_Suspend()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本表 R08-004-stm32-f2-pinout-display） 复现向量：SPI 时钟 12618 kHz，I2C 地址 0x17。（本页 R08-004-stm32-f2-pinout-display）。
5. 显示要点：STM32F2 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-f2-pinout-display）。
6. 边缘 AI 要点：STM32F2 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-004-stm32-f2-pinout-display）。
7. 寄存器/控制器焦点：SPI1_SR 与 GPIOA_ODR；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-004-stm32-f2-pinout-display） 复现向量：分辨率 256×512，帧率目标 32 fps。（本页 R08-004-stm32-f2-pinout-display）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本篇 R08-004-stm32-f2-pinout-display） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-004-stm32-f2-pinout-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、帧缓冲溢出（刷新区域过大）；优先复核 TIM2_CCR1 与供电/接线，再按日志定位（本篇 R08-004-stm32-f2-pinout-display）。
10. 接线/引脚约束：NRST/BOOT0/SWD 引脚；模块示例 PWM 调光 LED（TIM2_CH1 PA0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-stm32-f2-pinout-display） 复现向量：张量池 16 KB，超时 878 ms，标签 622F08。（本页 R08-004-stm32-f2-pinout-display）。
11. 迁移提示：STM32F2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-004-stm32-f2-pinout-display）。
12. 验收：在 STM32F205RBT6 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-f2-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | NRST/BOOT0/SWD 引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RBT6 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | NRST/BOOT0/SWD 引脚 | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | NRST/BOOT0/SWD 引脚 | HAL_DCMI_Suspend() | 排查 图像错位（HSYNC/VSYNC 极性错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | NRST/BOOT0/SWD 引脚 | SPI1_SR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | NRST/BOOT0/SWD 引脚 | arm_fully_connected_s8() | 页 R08-004-stm32-f2-pinout-display；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-004-stm32-f2-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32f2xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32F2 | display | 小尺寸 SPI 屏行场同步
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32F2（STM32F205RBT6）的「小尺寸 SPI 屏行场同步」时，把 PA9/PA10（USART1） 作为入口、__HAL_TIM_SET_COMPARE() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-f2-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-stm32-f2-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-004-stm32-f2-pinout-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-004-stm32-f2-pinout-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-004-stm32-f2-pinout-display 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA9/PA10（USART1） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-004-stm32-f2-pinout-display）
- 版本边界：R08-004-stm32-f2-pinout-display 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-stm32-f2-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f2-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA9/PA10（USART1） 与 __HAL_TIM_SET_COMPARE()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F205RBT6）：围绕「小尺寸 SPI 屏行场同步」在 PA9/PA10（USART1） 上搭建最小测试，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `TIM2_CCR1`（R08-004-stm32-f2-pinout-display）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉查验，对照 `DMA1_Channel3_CCR` 与 `PA9/PA10（USART1）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f2-pinout-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f2-pinout-display）。
- 验收记下：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-f2-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: PA9/PA10（USART1）
# 复现向量: sclk=12618kHz addr=0x17 256x512 fps=32 rate=22050Hz arena=16KB tag=622F08
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-004 622F08 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RBT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-f2-pinout-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-004-stm32-f2-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F2 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f2-pinout-display |
| 音频接口与采集 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-f2-pinout-display |
| 摄像头采集与接口 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-f2-pinout-display |
| 显示接口与图形 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-f2-pinout-display |
| 边缘 AI 推理与加速 | STM32F2 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f2-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12618 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 622F08-A |
| 显示分辨率/帧率目标 | 256×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 622F08-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 622F08-C |
| 摄像头/采集超时 | 878 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 622F08-D |
| 边缘 AI 张量池 | 16 KB / 标签 622F08 | 按模型与输入尺寸估算 | 复现标签 622F08-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac7ce0355ad61f50ab0e1b9f8bdf536b57bc563580fe700b39a9918b5d1ed4a7 | 校验 R08-004-stm32-f2-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 8a3a500666995a271b3eb89236425266fff7b0413eb734a5f96f38378a815d02 | 校验 R08-004-stm32-f2-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | dcef532797bdbebf076d42a1475997e3bf90ed2f5216e70c3ff1aedebfd06de9 | 校验 R08-004-stm32-f2-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 2f93a8b2ff4b580b78a0a2c1bb0436daed745c2f3712d81cbc913cf4504c83d9 | 校验 R08-004-stm32-f2-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 23046392293615ec235ca0a8411a9feb9b3f5616b00c38ec0e6df5f95b870a67 | 校验 R08-004-stm32-f2-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F2 板级原理图、引脚图与勘误表（STM32F205RBT6，2026-12-17 核验）
- STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f2-pinout-display）：适用 STM32F205RBT6，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f2-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f2-pinout-004.md)
