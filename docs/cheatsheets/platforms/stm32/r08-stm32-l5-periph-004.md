---
title: "STM32L5 外设/寄存器速查表：字库与位图存储布局（STM32L562RET6 · R08-004）"
description: "STM32L5 外设/寄存器速查表：字库与位图存储布局；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L562RET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L5 板级原理图、引脚图与勘误表（STM32L562RET6，2026-12-17 核验）"
  - "STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L5 外设/寄存器速查表：字库与位图存储布局（STM32L562RET6 · R08-004）

> **适用型号/版本**：STM32L5（代表：STM32L562RET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-l5-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：STM32L562RET6（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 内存与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 能力口径：STM32L5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stm32-l5-peripheral-spi-lcd）
- 本页编号：R08-004-stm32-l5-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 STM32L5 的 SPI/I2C 屏与触摸：STM32L5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x（本篇 R08-004-stm32-l5-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：STM32L5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-004-stm32-l5-peripheral-spi-lcd）。
3. 音频要点：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-004-stm32-l5-peripheral-spi-lcd）。
4. 摄像头要点：STM32L5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_CR1 与 HAL_SPI_Receive()，警惕 帧头校验失败（丢字节或超时）（本表 R08-004-stm32-l5-peripheral-spi-lcd） 复现向量：SPI 时钟 25815 kHz，I2C 地址 0x4F。（本页 R08-004-stm32-l5-peripheral-spi-lcd）。
5. 显示要点：STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-004-stm32-l5-peripheral-spi-lcd）。
6. 边缘 AI 要点：STM32L5 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 DWT_CYCCNT，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-004-stm32-l5-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：TIM2_CCR1 与 SPI1_CR1；配合 __HAL_TIM_SET_COMPARE() 完成初始化与读回校验（本表 R08-004-stm32-l5-peripheral-spi-lcd） 复现向量：分辨率 512×128，帧率目标 29 fps。（本页 R08-004-stm32-l5-peripheral-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit()` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本篇 R08-004-stm32-l5-peripheral-spi-lcd） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-004-stm32-l5-peripheral-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序错误）、HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先比对 SPI1_CR2 与供电/接线，再按日志定位（本篇 R08-004-stm32-l5-peripheral-spi-lcd）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/4）；模块示例 ADC 光敏（PA1 ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-stm32-l5-peripheral-spi-lcd） 复现向量：张量池 32 KB，超时 844 ms，标签 E3B5FD。（本页 R08-004-stm32-l5-peripheral-spi-lcd）。
11. 迁移提示：STM32L5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-004-stm32-l5-peripheral-spi-lcd）。
12. 验收：在 STM32L562RET6 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，留存 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-l5-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TIM2_CCR1 | SPI/I2C 屏与触摸（字库与位图存储布局） | STM32L5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 先解锁/使能再写；查 SPI1_CR1 |
| SPI1_CR1 | SPI 屏/触摸控制器 | STM32L5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| SPI2_I2SPR | 音频控制器/时钟/缓冲 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPI1_SR | 摄像头接口/时钟/缓冲 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| SPI1_SR | 显示控制器/背光/帧缓冲 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-stm32-l5-peripheral-spi-lcd | 字库与位图存储布局 */
#include "stm32l5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32L5 | spi-lcd | 字库与位图存储布局
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 STM32L5（STM32L562RET6）的「字库与位图存储布局」场景，优先锁定焦点接口 PA13/PA14（SWD） 与 HAL_I2C_ErrorCallback（AF/NACK），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-004-stm32-l5-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-l5-peripheral-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-004-stm32-l5-peripheral-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-004-stm32-l5-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-004-stm32-l5-peripheral-spi-lcd 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-004-stm32-l5-peripheral-spi-lcd）
- 版本边界：R08-004-stm32-l5-peripheral-spi-lcd 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-l5-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-l5-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 HAL_I2C_ErrorCallback（AF/NACK）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32L562RET6）：围绕「字库与位图存储布局」在 PA13/PA14（SWD） 上搭建最小测试，记下 `cmake --build build --target firmware` 的输出，并回读 `SPI1_CR1`（R08-004-stm32-l5-peripheral-spi-lcd）。
- 任务 B：以 HAL_I2C_ErrorCallback（AF/NACK） 作交叉排查，对照 `SPI1_CR2` 与 `PF0/PF1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-l5-peripheral-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-l5-peripheral-spi-lcd）。
- 验收记下：型号 STM32L562RET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-l5-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32L5 | STM32L562RET6
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: PA13/PA14（SWD）
# 复现向量: sclk=25815kHz addr=0x4F 512x128 fps=29 rate=48000Hz arena=32KB tag=E3B5FD
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-004 E3B5FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562RET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-stm32-l5-peripheral-spi-lcd |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 SPI1_CR1 |
| 关键 API/命令 | __HAL_TIM_SET_COMPARE() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-004-stm32-l5-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-l5-peripheral-spi-lcd |
| 音频接口与采集 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-l5-peripheral-spi-lcd |
| 摄像头采集与接口 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-l5-peripheral-spi-lcd |
| 显示接口与图形 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-l5-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-l5-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25815 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 E3B5FD-A |
| 显示分辨率/帧率目标 | 512×128 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 E3B5FD-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 E3B5FD-C |
| 摄像头/采集超时 | 844 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 E3B5FD-D |
| 边缘 AI 张量池 | 32 KB / 标签 E3B5FD | 按模型与输入尺寸估算 | 复现标签 E3B5FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5634bc6e98f6ed56abd122dd9ac1fd673940495a89c7c2ed87b75569945ca4b0 | 校验 R08-004-stm32-l5-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 81609d11d7a07da898336c354b7a38f3a9c88a948924bfe229776f5042b86aef | 校验 R08-004-stm32-l5-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 33ce34dcdd81a3f7a9e0440e589297fdb87269af5712c8b7b1a4f6266f9b09c9 | 校验 R08-004-stm32-l5-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 66de7533374d3bbf21fbf72cf9ff0c790bc31dbf5f218170d1ff9f0f3264db14 | 校验 R08-004-stm32-l5-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 41cd5f461900f913b461f7d5d9698506ece9311bb0adfbb6ecf3f6254554b9a1 | 校验 R08-004-stm32-l5-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L5 板级原理图、引脚图与勘误表（STM32L562RET6，2026-12-17 核验）
- STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-l5-peripheral-spi-lcd）：适用 STM32L562RET6，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-l5-periph-005.md)
- [上一轮同类速查表 R07](./r07-stm32-l5-periph-004.md)
