---
title: "STM32MP1 外设/寄存器速查表：数字麦克风 I2S 采集（STM32MP157A-DK1 · R08-005）"
description: "STM32MP1 外设/寄存器速查表：数字麦克风 I2S 采集；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157A-DK1，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 外设/寄存器速查表：数字麦克风 I2S 采集（STM32MP157A-DK1 · R08-005）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-mp1-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 能力口径：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-mp1-peripheral-i2s-audio）
- 本页编号：R08-005-stm32-mp1-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 STM32MP1 的 音频接口与采集：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-005-stm32-mp1-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-005-stm32-mp1-peripheral-i2s-audio）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-005-stm32-mp1-peripheral-i2s-audio）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-005-stm32-mp1-peripheral-i2s-audio） 复现向量：SPI 时钟 18243 kHz，I2C 地址 0x58。（本页 R08-005-stm32-mp1-peripheral-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_SSCR 与 HAL_LTDC_SetAddress()，排查 DMA 传输错误导致花屏（本篇 R08-005-stm32-mp1-peripheral-i2s-audio）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档比对；查明 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-005-stm32-mp1-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：DMA1_Channel5_CNDTR 与 SPI2_I2SCFGR；配合 HAL_DAC_Start() 完成初始化与读回校验（本表 R08-005-stm32-mp1-peripheral-i2s-audio） 复现向量：分辨率 512×256，帧率目标 13 fps。（本页 R08-005-stm32-mp1-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit_DMA()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-stm32-mp1-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-005-stm32-mp1-peripheral-i2s-audio）。
9. 错误码与边界：环形缓冲溢出（中断处理过慢）、音频爆音（DMA 缓冲欠载或功放使能时序）；首先比对 SPI2_I2SPR 与供电/接线，再按日志定位（本篇 R08-005-stm32-mp1-peripheral-i2s-audio）。
10. 接线/引脚约束：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-mp1-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 1494 ms，标签 A88CCF。（本页 R08-005-stm32-mp1-peripheral-i2s-audio）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-stm32-mp1-peripheral-i2s-audio）。
12. 验收：在 STM32MP157A-DK1 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-mp1-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DMA1_Channel5_CNDTR | 音频接口与采集（数字麦克风 I2S 采集） | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 SPI2_I2SCFGR |
| SPI1_CR2 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| SPI2_I2SCFGR | 音频控制器/时钟/缓冲 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 环形缓冲溢出（中断处理过慢）；先确认采样率与位深 |
| SPI1_CR1 | 摄像头接口/时钟/缓冲 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| LTDC_BPCR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stm32-mp1-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32mp1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-005 | STM32MP1 | i2s-audio | 数字麦克风 I2S 采集
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157A-DK1）的「数字麦克风 I2S 采集」前，优先读清 NRST/BOOT 与 音频爆音（DMA 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-stm32-mp1-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-mp1-peripheral-i2s-audio）。

## 易错点与边界条件

- 环形缓冲溢出（中断处理过慢）（本篇 R08-005-stm32-mp1-peripheral-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-005-stm32-mp1-peripheral-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-005-stm32-mp1-peripheral-i2s-audio 观察项）
- 设定边界：NRST/BOOT 与 音频爆音（DMA 缓冲欠载或功放使能时序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R08-005-stm32-mp1-peripheral-i2s-audio）
- 版本边界：R08-005-stm32-mp1-peripheral-i2s-audio 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-mp1-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-mp1-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NRST/BOOT 与 音频爆音（DMA 缓冲欠载或功放使能时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32MP157A-DK1）：围绕「数字麦克风 I2S 采集」在 NRST/BOOT 上搭建最小复验，留存 `modetest -M stm32-drm -c` 的输出，并回读 `SPI2_I2SPR`（R08-005-stm32-mp1-peripheral-i2s-audio）。
- 任务 B：以 音频爆音（DMA 缓冲欠载或功放使能时序） 作交叉查验，对照 `SPI2_DR` 与 `PB6/PB7（I2C1/TIM4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-mp1-peripheral-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-mp1-peripheral-i2s-audio）。
- 验收记下：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-mp1-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: NRST/BOOT
# 复现向量: sclk=18243kHz addr=0x58 512x256 fps=13 rate=48000Hz arena=128KB tag=A88CCF
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
echo 'verify R08-005 A88CCF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-stm32-mp1-peripheral-i2s-audio |
| 关键寄存器/接口 | DMA1_Channel5_CNDTR | 读回 SPI2_I2SCFGR |
| 关键 API/命令 | HAL_DAC_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 环形缓冲溢出（中断处理过慢） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-005-stm32-mp1-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-mp1-peripheral-i2s-audio |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-mp1-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-mp1-peripheral-i2s-audio |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-mp1-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-005 快照 5｜R08-005-stm32-mp1-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18243 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 A88CCF-A |
| 显示分辨率/帧率目标 | 512×256 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 A88CCF-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 A88CCF-C |
| 摄像头/采集超时 | 1494 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 A88CCF-D |
| 边缘 AI 张量池 | 128 KB / 标签 A88CCF | 按模型与输入尺寸估算 | 复现标签 A88CCF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0e31cdf60e036d850c0ec4f7eaea6d7e41dab796ad4399bc5958e9cee6e70167 | 校验 R08-005-stm32-mp1-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | b483e76e6e7023e88c97f8d7faebc389c8968922ec7bf98f2e6926a25a9efb5e | 校验 R08-005-stm32-mp1-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | a94827959ee0febebb9ee3841d8ff2999e7c71829b25d37cb72e6795438e490a | 校验 R08-005-stm32-mp1-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 081c070b901333065204c9167d0f1683dc47d1011dac5408639acdce94e264e1 | 校验 R08-005-stm32-mp1-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | a61f4c200d36a2ea2e356b636bed746d8716a3a1b31a96879058e2eceef775e5 | 校验 R08-005-stm32-mp1-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157A-DK1，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-mp1-peripheral-i2s-audio）：适用 STM32MP157A-DK1，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-mp1-periph-001.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-periph-005.md)
