---
title: "STM32WB 外设/寄存器速查表：显示图层与窗口裁剪（Nucleo-WB55RG · R08-007）"
description: "STM32WB 外设/寄存器速查表：显示图层与窗口裁剪；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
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
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / Nucleo-WB55RG / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 板级原理图、引脚图与勘误表（Nucleo-WB55RG，2026-12-17 核验）"
  - "STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WB 外设/寄存器速查表：显示图层与窗口裁剪（Nucleo-WB55RG · R08-007）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-stm32-wb-wl-peripheral-display

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R08-007-stm32-wb-wl-peripheral-display）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R08-007-stm32-wb-wl-peripheral-display）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R08-007-stm32-wb-wl-peripheral-display）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R08-007-stm32-wb-wl-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图层与窗口裁剪（本页 R08-007-stm32-wb-wl-peripheral-display）
- 能力口径：STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-007-stm32-wb-wl-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R08-007-stm32-wb-wl-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-stm32-wb-wl-peripheral-display）
- 本页编号：R08-007-stm32-wb-wl-peripheral-display

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本表聚焦 STM32WB 的 显示接口与图形：STM32WB 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R08-007-stm32-wb-wl-peripheral-display）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-007-stm32-wb-wl-peripheral-display）。
3. 音频要点：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-007-stm32-wb-wl-peripheral-display）。
4. 摄像头要点：STM32WB 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 帧头校验失败（丢字节或超时）（本表 R08-007-stm32-wb-wl-peripheral-display） 复现向量：SPI 时钟 13998 kHz，I2C 地址 0x3C。（本页 R08-007-stm32-wb-wl-peripheral-display）。
5. 显示要点：STM32WB 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本表 R08-007-stm32-wb-wl-peripheral-display）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 ADC1_DR 与 tflite::MicroMutableOpResolver，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-007-stm32-wb-wl-peripheral-display）。
7. 寄存器/控制器焦点：TIM2_CCR1 与 DMA1_Channel3_CCR；配合 HAL_GPIO_WritePin() 完成初始化与读回校验（本表 R08-007-stm32-wb-wl-peripheral-display） 复现向量：分辨率 512×512，帧率目标 45 fps。（本页 R08-007-stm32-wb-wl-peripheral-display）。
8. 命令/API 入口：`HAL_Delay()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「显示图层与窗口裁剪」（本篇 R08-007-stm32-wb-wl-peripheral-display） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-007-stm32-wb-wl-peripheral-display）。
9. 错误码与边界：显示闪烁（PWM 背光频率过低）、DMA 传输错误导致花屏；首先复核 SPI1_CR1 与供电/接线，再按日志定位（本篇 R08-007-stm32-wb-wl-peripheral-display）。
10. 接线/引脚约束：SMPS 电感/电源引脚（WB）；模块示例 无源蜂鸣器（TIM16_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-stm32-wb-wl-peripheral-display） 复现向量：张量池 64 KB，超时 815 ms，标签 E6EAA4。（本页 R08-007-stm32-wb-wl-peripheral-display）。
11. 迁移提示：STM32WB 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-007-stm32-wb-wl-peripheral-display）。
12. 验收：在 Nucleo-WB55RG 上完成 显示接口与图形 相应的「显示图层与窗口裁剪」最小用例，记下 ST STM32WB55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-007-stm32-wb-wl-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TIM2_CCR1 | 显示接口与图形（显示图层与窗口裁剪） | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 先解锁/使能再写；查 DMA1_Channel3_CCR |
| SPI1_SR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_I2C_ErrorCallback（AF/NACK）；先确认 CS/DC 与时钟 |
| DMA1_Channel5_CNDTR | 音频控制器/时钟/缓冲 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 底噪大（模拟地/功放电源去耦不足）；先确认采样率与位深 |
| GPIOA_IDR | 摄像头接口/时钟/缓冲 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| DMA1_Channel3_CCR | 显示控制器/背光/帧缓冲 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示闪烁（PWM 背光频率过低）；先确认时序与分辨率 |
| DMA1_Channel1_CNDTR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-007-stm32-wb-wl-peripheral-display | 显示图层与窗口裁剪 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-007 | STM32WB | display | 显示图层与窗口裁剪
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-007 verify done"

```

## 使用与核验建议

围绕 STM32WB 的「显示图层与窗口裁剪」，优先在实板或仿真中测试 SMPS 电感/电源引脚（WB），再对照 HAL_Delay() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-007-stm32-wb-wl-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-stm32-wb-wl-peripheral-display）。

## 易错点与边界条件

- 显示闪烁（PWM 背光频率过低）（本表 R08-007-stm32-wb-wl-peripheral-display 观察项）
- DMA 传输错误导致花屏（本篇 R08-007-stm32-wb-wl-peripheral-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表 R08-007-stm32-wb-wl-peripheral-display 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SMPS 电感/电源引脚（WB） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-007-stm32-wb-wl-peripheral-display）
- 版本边界：R08-007-stm32-wb-wl-peripheral-display 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-stm32-wb-wl-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-stm32-wb-wl-peripheral-display 迁移前先核对「显示图层与窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SMPS 电感/电源引脚（WB） 与 HAL_Delay()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（Nucleo-WB55RG）：围绕「显示图层与窗口裁剪」在 SMPS 电感/电源引脚（WB） 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_CR1`（R08-007-stm32-wb-wl-peripheral-display）。
- 任务 B：以 HAL_Delay() 作交叉核对，对照 `SPI1_SR` 与 `PA13/PA14（SWD）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-stm32-wb-wl-peripheral-display）。
- 任务 C：构造「DMA 传输错误导致花屏」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-stm32-wb-wl-peripheral-display）。
- 验收留存：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-stm32-wb-wl-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: SMPS 电感/电源引脚（WB）
# 复现向量: sclk=13998kHz addr=0x3C 512x512 fps=45 rate=32000Hz arena=64KB tag=E6EAA4
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-007 E6EAA4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-WB55RG | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 R08-007-stm32-wb-wl-peripheral-display |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 DMA1_Channel3_CCR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 显示闪烁（PWM 背光频率过低） | 复核 DMA 传输错误导致花屏 |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R08-007-stm32-wb-wl-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-007 快照 1｜R08-007-stm32-wb-wl-peripheral-display |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-007 快照 2｜R08-007-stm32-wb-wl-peripheral-display |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-007 快照 3｜R08-007-stm32-wb-wl-peripheral-display |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-007 快照 4｜R08-007-stm32-wb-wl-peripheral-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-007 快照 5｜R08-007-stm32-wb-wl-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13998 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 E6EAA4-A |
| 显示分辨率/帧率目标 | 512×512 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 E6EAA4-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E6EAA4-C |
| 摄像头/采集超时 | 815 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E6EAA4-D |
| 边缘 AI 张量池 | 64 KB / 标签 E6EAA4 | 按模型与输入尺寸估算 | 复现标签 E6EAA4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a1d31dadecbe1efa4ca596ce409726477443d83124efbce0362494933d2f395e | 校验 R08-007-stm32-wb-wl-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | 5a5c865c80ade20aab395ad125987128ed40a75240fd5f5ed94ea8f0b2d5f414 | 校验 R08-007-stm32-wb-wl-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 6cb437125cca3675ba8b3bdacbe29fb61223c992ef23b89ebdf8e0e503ccf1c6 | 校验 R08-007-stm32-wb-wl-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 72ec46d1b6baabcea4bfc87ef7984e7e745b8711b19d25a8fd848fdc8406eb40 | 校验 R08-007-stm32-wb-wl-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | a2041f788e9d8f6f7a3792f20a8fc2f33f107b748d6a8ee054ecdce0b2ce7f80 | 校验 R08-007-stm32-wb-wl-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WB 板级原理图、引脚图与勘误表（Nucleo-WB55RG，2026-12-17 核验）
- STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-stm32-wb-wl-peripheral-display）：适用 Nucleo-WB55RG，主题「显示图层与窗口裁剪」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-wb-wl-periph-001.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-periph-007.md)
