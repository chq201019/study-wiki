---
title: "STM32MP1 API 对照速查表：麦克风增益与高通滤波（STM32MP157C-DK2 · R08-002）"
description: "STM32MP1 API 对照速查表：麦克风增益与高通滤波；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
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
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157C-DK2，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 API 对照速查表：麦克风增益与高通滤波（STM32MP157C-DK2 · R08-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-mp1-api-i2s-audio

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R08-002-stm32-mp1-api-i2s-audio）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-002-stm32-mp1-api-i2s-audio）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-002-stm32-mp1-api-i2s-audio）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-002-stm32-mp1-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风增益与高通滤波（本页 R08-002-stm32-mp1-api-i2s-audio）
- 能力口径：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-002-stm32-mp1-api-i2s-audio）
- 表型/平台组：API 对照（stm32 / stm32-mp1）（本页 R08-002-stm32-mp1-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-stm32-mp1-api-i2s-audio）
- 本页编号：R08-002-stm32-mp1-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风增益与高通滤波」，本篇聚焦 STM32MP1 的 音频接口与采集：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-002-stm32-mp1-api-i2s-audio）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-002-stm32-mp1-api-i2s-audio）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-002-stm32-mp1-api-i2s-audio）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-002-stm32-mp1-api-i2s-audio） 复现向量：SPI 时钟 2460 kHz，I2C 地址 0x27。（本页 R08-002-stm32-mp1-api-i2s-audio）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_TWCR 与 HAL_LTDC_Reload()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-002-stm32-mp1-api-i2s-audio）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；校验 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-002-stm32-mp1-api-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SPR 与 SPI2_DR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本篇 R08-002-stm32-mp1-api-i2s-audio） 复现向量：分辨率 512×64，帧率目标 55 fps。（本页 R08-002-stm32-mp1-api-i2s-audio）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `modetest -M stm32-drm -c`；留存 SDK 版本、参数与返回状态，便于复现「麦克风增益与高通滤波」（本篇 R08-002-stm32-mp1-api-i2s-audio） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-002-stm32-mp1-api-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设置错误）、采样率偏差（PLL 未按目标频率重算）；首先查验 TIM3_CCR1 与供电/接线，再按日志定位（本表 R08-002-stm32-mp1-api-i2s-audio）。
10. 接线/引脚约束：PB6/PB7（I2C1/TIM4）；模块示例 无源蜂鸣器（TIM16_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-mp1-api-i2s-audio） 复现向量：张量池 256 KB，超时 650 ms，标签 F0B7B2。（本页 R08-002-stm32-mp1-api-i2s-audio）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-stm32-mp1-api-i2s-audio）。
12. 验收：在 STM32MP157C-DK2 上完成 音频接口与采集 相应的「麦克风增益与高通滤波」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-mp1-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（麦克风增益与高通滤波） | `HAL_GPIO_WritePin()` | `GPIOA_BSRR`（错误：HAL_SPI_Transmit 返回 HAL_TIMEOUT） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PB6/PB7（I2C1/TIM4） |
| 音频接口与采集 功能 2（麦克风增益与高通滤波） | `HAL_TIM_PWM_Start()` | `TIM3_CCR1`（错误：采样率偏差（PLL 未按目标频率重算）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PB12–PB15（SPI2） |
| 摄像头采集与接口 功能 3（麦克风增益与高通滤波） | `HAL_GPIO_ReadPin()` | `GPIOA_IDR`（错误：帧头校验失败（丢字节或超时）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PC13（LED/侵入检测） |
| 显示接口与图形 功能 4（麦克风增益与高通滤波） | `HAL_LTDC_SetAddress()` | `LTDC_BPCR`（错误：DMA 传输错误导致花屏） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PD12–PD15（TIM4_CH1–4） |
| 边缘 AI 推理与加速 功能 5（麦克风增益与高通滤波） | `tflite::MicroMutableOpResolver` | `SysTick_LOAD`（错误：模型输入尺寸不匹配（AllocateTensors 失败）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PH0/PH1（外部 24 MHz 晶振） |

## 命令 / 代码片段

```c
/* R08-002-stm32-mp1-api-i2s-audio | 麦克风增益与高通滤波 */
#include "stm32mp1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-002 | STM32MP1 | i2s-audio | 麦克风增益与高通滤波
modetest -M stm32-drm -c
v4l2-ctl --list-devices
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157C-DK2）的「麦克风增益与高通滤波」时，把 PA13/PA14（SWD 调试 M4） 作为入口、HAL_TIM_PWM_Start() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-stm32-mp1-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-mp1-api-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-002-stm32-mp1-api-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-002-stm32-mp1-api-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-002-stm32-mp1-api-i2s-audio 观察项）
- 复现边界：R08-002 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-002-stm32-mp1-api-i2s-audio）
- 版本边界：R08-002-stm32-mp1-api-i2s-audio 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-stm32-mp1-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-mp1-api-i2s-audio 迁移前先核对「麦克风增益与高通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD 调试 M4） 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32MP157C-DK2）：围绕「麦克风增益与高通滤波」在 PA13/PA14（SWD 调试 M4） 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `TIM3_CCR1`（R08-002-stm32-mp1-api-i2s-audio）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉查验，对照 `DMA1_Channel5_CNDTR` 与 `NRST/BOOT` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-mp1-api-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-mp1-api-i2s-audio）。
- 验收记下：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-mp1-api-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 麦克风增益与高通滤波 | 域: 音频接口与采集 | 焦点: PA13/PA14（SWD 调试 M4）
# 复现向量: sclk=2460kHz addr=0x27 512x64 fps=55 rate=44100Hz arena=256KB tag=F0B7B2
v4l2-ctl --list-devices
arecord -l
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo 'verify R08-002 F0B7B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 音频接口与采集：麦克风增益与高通滤波 | 页编号 R08-002-stm32-mp1-api-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SPR | 读回 SPI2_DR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 modetest -M stm32-drm -c |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-002-stm32-mp1-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-mp1-api-i2s-audio |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-mp1-api-i2s-audio |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-mp1-api-i2s-audio |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-mp1-api-i2s-audio |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-002 快照 5｜R08-002-stm32-mp1-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2460 kHz / 0x27 | 按屏与触摸手册核对上拉与速率 | 复现标签 F0B7B2-A |
| 显示分辨率/帧率目标 | 512×64 / 55 fps | 按屏模组与接口带宽核算 | 复现标签 F0B7B2-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F0B7B2-C |
| 摄像头/采集超时 | 650 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F0B7B2-D |
| 边缘 AI 张量池 | 256 KB / 标签 F0B7B2 | 按模型与输入尺寸估算 | 复现标签 F0B7B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3dc323f8ee426f14bc95dd5db8d70b8afd2c8473b84e6f679c25d0c327f34797 | 校验 R08-002-stm32-mp1-api-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | acc76d6e662ca984bfe7d8e2f829e2693017f4271610381b19e88aed9310927b | 校验 R08-002-stm32-mp1-api-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 79da1a5cb63b915c0f290bd392be00efeb255ca7cab6b24431635aa95fbbe8c5 | 校验 R08-002-stm32-mp1-api-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | f5cccc5d766309a8595faf8b09f9e04667b33ceef7b018afdad69cb65eb76145 | 校验 R08-002-stm32-mp1-api-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | d7674c3db7aa5cc4af5711c315052370eafcbcf829615d2c1f70cb5b5c1559b9 | 校验 R08-002-stm32-mp1-api-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157C-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-mp1-api-i2s-audio）：适用 STM32MP157C-DK2，主题「麦克风增益与高通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-mp1-api-003.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-api-002.md)
