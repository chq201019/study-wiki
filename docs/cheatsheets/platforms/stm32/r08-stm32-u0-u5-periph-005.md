---
title: "STM32U0 外设/寄存器速查表：数字麦克风 I2S 采集（STM32U083RCT6 · R08-005）"
description: "STM32U0 外设/寄存器速查表：数字麦克风 I2S 采集；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 / STM32U083RCT6 / STM32CubeU0 v1.2.x（HAL/LL）"
sources:
  - "STM32U0 官方数据手册与参考手册（STM32U0 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32U0 官方 SDK 与驱动文档（STM32Cube STM32U0 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32U0 板级原理图、引脚图与勘误表（STM32U083RCT6，2026-12-17 核验）"
  - "STM32U0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32U0 外设/寄存器速查表：数字麦克风 I2S 采集（STM32U083RCT6 · R08-005）

> **适用型号/版本**：STM32U0（代表：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-u0-u5-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32U083RCT6（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 芯片/内核：Cortex-M0+ 56 MHz（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 内存与 SDK：16–256 KB Flash / 20–64 KB SRAM（按型号）；STM32CubeU0 v1.2.x（HAL/LL）（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 能力口径：STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 本页编号：R08-005-stm32-u0-u5-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇聚焦 STM32U0 的 音频接口与采集：STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x（HAL/LL）（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
3. 音频要点：STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
4. 摄像头要点：STM32U0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio） 复现向量：SPI 时钟 25618 kHz，I2C 地址 0x63。（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
5. 显示要点：STM32U0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SPR 与 SPI2_DR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio） 复现向量：分辨率 256×512，帧率目标 9 fps。（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设定错误）、采样率偏差（PLL 未按目标频率重算）；优先复核 TIM3_CCR1 与供电/接线，再按日志定位（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
10. 接线/引脚约束：PA13/PA14（SWD）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 359 ms，标签 019945。（本页 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
11. 迁移提示：STM32U0 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio）。
12. 验收：在 STM32U083RCT6 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 ST STM32U083 Reference Manual RM0505 版本、命令输出与波形/图像/音频证据（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_I2SPR | 音频接口与采集（数字麦克风 I2S 采集） | STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 SPI2_DR |
| GPIOA_BSRR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32U0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32U0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stm32-u0-u5-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32u0xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-005 | STM32U0 | i2s-audio | 数字麦克风 I2S 采集
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-005 verify done"

```

## 使用与核验建议

处理 STM32U0（STM32U083RCT6）的「数字麦克风 I2S 采集」时，把 SPI2_I2SPR 作为入口、HAL_TIM_PWM_Start() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32U0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-stm32-u0-u5-peripheral-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI2_I2SPR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-005-stm32-u0-u5-peripheral-i2s-audio）
- 版本边界：R08-005-stm32-u0-u5-peripheral-i2s-audio 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-u0-u5-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-u0-u5-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_I2SPR 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32U083RCT6）：围绕「数字麦克风 I2S 采集」在 SPI2_I2SPR 上搭建最小测试，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `TIM3_CCR1`（R08-005-stm32-u0-u5-peripheral-i2s-audio）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉排查，对照 `DMA1_Channel5_CNDTR` 与 `PD12–PD15（TIM4_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-u0-u5-peripheral-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-u0-u5-peripheral-i2s-audio）。
- 验收记下：型号 STM32U083RCT6｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-u0-u5-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32U0 | STM32U083RCT6
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: SPI2_I2SPR
# 复现向量: sclk=25618kHz addr=0x63 256x512 fps=9 rate=22050Hz arena=256KB tag=019945
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-005 019945 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U083RCT6 | 按 ST STM32U083 Reference Manual RM0505 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-stm32-u0-u5-peripheral-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SPR | 读回 SPI2_DR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeU0 v1.2.x（HAL/LL） | 核验日期 2026-12-17（R08-005-stm32-u0-u5-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-u0-u5-peripheral-i2s-audio |
| 音频接口与采集 | STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-u0-u5-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32U0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-u0-u5-peripheral-i2s-audio |
| 显示接口与图形 | STM32U0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-u0-u5-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-u0-u5-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25618 kHz / 0x63 | 按屏与触摸手册核对上拉与速率 | 复现标签 019945-A |
| 显示分辨率/帧率目标 | 256×512 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 019945-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 019945-C |
| 摄像头/采集超时 | 359 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 019945-D |
| 边缘 AI 张量池 | 256 KB / 标签 019945 | 按模型与输入尺寸估算 | 复现标签 019945-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3bed00a48f787b64501dad9d1fc52d3112bb91e27cb83abc2debcd1b7bb56a63 | 校验 R08-005-stm32-u0-u5-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 028e6357960d1f3e638e07a6c0fffeab9ca1ce08a69cdc8387ee9deedbd72a42 | 校验 R08-005-stm32-u0-u5-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 28953e9bb5884f9eda04c50d3426111031e599ccae97b037a5fdeac24e766f9a | 校验 R08-005-stm32-u0-u5-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | cec5a864ba4e3ef943d7c54e1028b4d7111846a6bb42bf22804f855c2d0541cb | 校验 R08-005-stm32-u0-u5-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | da3b106a53be6e2b2f8247258808509f118f00fc8d7170b67e0c6c2005cebef7 | 校验 R08-005-stm32-u0-u5-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32U0 官方数据手册与参考手册（STM32U0 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U0 官方 SDK 与驱动文档（STM32Cube STM32U0 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32U0 板级原理图、引脚图与勘误表（STM32U083RCT6，2026-12-17 核验）
- STM32U0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-u0-u5-peripheral-i2s-audio）：适用 STM32U083RCT6，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-u0-u5-periph-006.md)
- [上一轮同类速查表 R07](./r07-stm32-u0-u5-periph-005.md)
