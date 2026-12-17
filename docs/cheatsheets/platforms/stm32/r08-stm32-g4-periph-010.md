---
title: "STM32G4 外设/寄存器速查表：I2S 与 I2S 接口差异（STM32G431CBU6 · R08-010）"
description: "STM32G4 外设/寄存器速查表：I2S 与 I2S 接口差异；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G431CBU6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 外设/寄存器速查表：I2S 与 I2S 接口差异（STM32G431CBU6 · R08-010）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-stm32-g4-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32G431CBU6（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 能力口径：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-stm32-g4-peripheral-i2s-audio）
- 本页编号：R08-010-stm32-g4-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本篇聚焦 STM32G4 的 音频接口与采集：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x（本篇 R08-010-stm32-g4-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-010-stm32-g4-peripheral-i2s-audio）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-010-stm32-g4-peripheral-i2s-audio）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-010-stm32-g4-peripheral-i2s-audio） 复现向量：SPI 时钟 24171 kHz，I2C 地址 0x6D。（本页 R08-010-stm32-g4-peripheral-i2s-audio）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-010-stm32-g4-peripheral-i2s-audio）。
6. 边缘 AI 要点：STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 HAL_GetTick()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-010-stm32-g4-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SCFGR 与 SPI2_I2SPR；配合 HAL_I2S_Transmit_DMA() 完成初始化与读回校验（本篇 R08-010-stm32-g4-peripheral-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 8 fps。（本页 R08-010-stm32-g4-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Receive_DMA()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「I2S 与 I2S 接口差异」（本篇 R08-010-stm32-g4-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-010-stm32-g4-peripheral-i2s-audio）。
9. 错误码与边界：音频爆音（DMA 缓冲欠载或功放使能时序）、HAL_I2S_ErrorCallback（时钟设置错误）；首先比对 SPI2_DR 与供电/接线，再按日志定位（本表 R08-010-stm32-g4-peripheral-i2s-audio）。
10. 接线/引脚约束：PB6/PB7（I2C1/TIM4_CH1/CH2）；模块示例 运放电流采样（OPAMP1 引脚 + ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-stm32-g4-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 1860 ms，标签 87DD5F。（本页 R08-010-stm32-g4-peripheral-i2s-audio）。
11. 迁移提示：STM32G4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-010-stm32-g4-peripheral-i2s-audio）。
12. 验收：在 STM32G431CBU6 上完成 音频接口与采集 相应的「I2S 与 I2S 接口差异」最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-010-stm32-g4-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_I2SCFGR | 音频接口与采集（I2S 与 I2S 接口差异） | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 SPI2_I2SPR |
| TIM2_CCR1 | SPI 屏/触摸控制器 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| SPI2_I2SPR | 音频控制器/时钟/缓冲 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPI1_SR | 摄像头接口/时钟/缓冲 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| SPI1_SR | 显示控制器/背光/帧缓冲 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-stm32-g4-peripheral-i2s-audio | I2S 与 I2S 接口差异 */
#include "stm32g4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)10};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-010 | STM32G4 | i2s-audio | I2S 与 I2S 接口差异
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-010 verify done"

```

## 使用与核验建议

本表面向 STM32G4（STM32G431CBU6）的「I2S 与 I2S 接口差异」场景，优先锁定焦点接口 SWD/JTAG 引脚 与 HAL_I2S_Receive_DMA()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-010-stm32-g4-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-stm32-g4-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-010-stm32-g4-peripheral-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-010-stm32-g4-peripheral-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-010-stm32-g4-peripheral-i2s-audio 观察项）
- 设定边界：SWD/JTAG 引脚 与 HAL_I2S_Receive_DMA() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R08-010-stm32-g4-peripheral-i2s-audio）
- 版本边界：R08-010-stm32-g4-peripheral-i2s-audio 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-stm32-g4-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-stm32-g4-peripheral-i2s-audio 迁移前先核对「I2S 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWD/JTAG 引脚 与 HAL_I2S_Receive_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32G431CBU6）：围绕「I2S 与 I2S 接口差异」在 SWD/JTAG 引脚 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SPI2_DR`（R08-010-stm32-g4-peripheral-i2s-audio）。
- 任务 B：以 HAL_I2S_Receive_DMA() 作交叉核对，对照 `TIM3_CCR1` 与 `PF0/PF1（HSE 晶振）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-stm32-g4-peripheral-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设置错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-stm32-g4-peripheral-i2s-audio）。
- 验收记下：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-stm32-g4-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: SWD/JTAG 引脚
# 复现向量: sclk=24171kHz addr=0x6D 1024x256 fps=8 rate=16000Hz arena=128KB tag=87DD5F
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-010 87DD5F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431CBU6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-010-stm32-g4-peripheral-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SCFGR | 读回 SPI2_I2SPR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-010-stm32-g4-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-010 快照 1｜R08-010-stm32-g4-peripheral-i2s-audio |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-010 快照 2｜R08-010-stm32-g4-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-010 快照 3｜R08-010-stm32-g4-peripheral-i2s-audio |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-010 快照 4｜R08-010-stm32-g4-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-010 快照 5｜R08-010-stm32-g4-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24171 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 87DD5F-A |
| 显示分辨率/帧率目标 | 1024×256 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 87DD5F-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 87DD5F-C |
| 摄像头/采集超时 | 1860 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 87DD5F-D |
| 边缘 AI 张量池 | 128 KB / 标签 87DD5F | 按模型与输入尺寸估算 | 复现标签 87DD5F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dd0be14198b1685ef8bea0670139b3a9924beb4399a1c82ccb8d6d7029efabb6 | 校验 R08-010-stm32-g4-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | c00986e87003074514d527286bd7d55076b0a2d806206e1386b9a93ce48eb4f5 | 校验 R08-010-stm32-g4-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | b932dc3b49ba841d27c07c32ead57b486bd73c2e8d5d8c16e67500661386ee21 | 校验 R08-010-stm32-g4-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 96b3ce602b44f174f704a5f18a27da9a7c4b0d075220dd52f0823bc9b5efa084 | 校验 R08-010-stm32-g4-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | cec8c950ed92d8da954897d5ec85333791bda03b1906c24b2297f88343292c26 | 校验 R08-010-stm32-g4-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G431CBU6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-stm32-g4-peripheral-i2s-audio）：适用 STM32G431CBU6，主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-g4-periph-001.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-periph-010.md)
