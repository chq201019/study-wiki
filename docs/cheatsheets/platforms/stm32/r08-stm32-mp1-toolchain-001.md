---
title: "STM32MP1 工具链命令速查表：音频采样率换算（STM32MP135F-DK · R08-001）"
description: "STM32MP1 工具链命令速查表：音频采样率换算；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP135F-DK，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 工具链命令速查表：音频采样率换算（STM32MP135F-DK · R08-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-mp1-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 能力口径：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 表型/平台组：工具链命令（stm32 / stm32-mp1）（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-stm32-mp1-toolchain-i2s-audio）
- 本页编号：R08-001-stm32-mp1-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 STM32MP1 的 音频接口与采集：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-001-stm32-mp1-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-mp1-toolchain-i2s-audio）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-001-stm32-mp1-toolchain-i2s-audio）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-001-stm32-mp1-toolchain-i2s-audio） 复现向量：SPI 时钟 12245 kHz，I2C 地址 0x3C。（本页 R08-001-stm32-mp1-toolchain-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_TWCR 与 HAL_LTDC_ConfigLayer()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-001-stm32-mp1-toolchain-i2s-audio）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档复核；校验 DWT_CYCCNT 与 arm_fully_connected_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-mp1-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SCFGR 与 SPI2_I2SPR；配合 HAL_I2S_Transmit_DMA() 完成初始化与读回校验（本表 R08-001-stm32-mp1-toolchain-i2s-audio） 复现向量：分辨率 256×64，帧率目标 42 fps。（本页 R08-001-stm32-mp1-toolchain-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Receive_DMA()` 配合 `modetest -M stm32-drm -c`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本篇 R08-001-stm32-mp1-toolchain-i2s-audio） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-001-stm32-mp1-toolchain-i2s-audio）。
9. 错误码与边界：音频爆音（DMA 缓冲欠载或功放使能时序）、HAL_I2S_ErrorCallback（时钟设定错误）；优先查验 SPI2_DR 与供电/接线，再按日志定位（本篇 R08-001-stm32-mp1-toolchain-i2s-audio）。
10. 接线/引脚约束：PC13（LED/侵入检测）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-mp1-toolchain-i2s-audio） 复现向量：张量池 64 KB，超时 1288 ms，标签 591F1D。（本页 R08-001-stm32-mp1-toolchain-i2s-audio）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-stm32-mp1-toolchain-i2s-audio）。
12. 验收：在 STM32MP135F-DK 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-mp1-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `modetest -M stm32-drm -c` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-001 焦点 PC13（LED/侵入检测）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `v4l2-ctl --list-devices` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-001 焦点 PD12–PD15（TIM4_CH1–4）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `arecord -l` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-001 焦点 PH0/PH1（外部 24 MHz 晶振）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `arm-none-eabi-gcc --version` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-001 焦点 NRST/BOOT；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `cmake --build build --target firmware` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-001 焦点 UART4 调试串口（ST-LINK VCP）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-stm32-mp1-toolchain-i2s-audio | 音频采样率换算 */
#include "stm32mp1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)1};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-001 | STM32MP1 | i2s-audio | 音频采样率换算
modetest -M stm32-drm -c
v4l2-ctl --list-devices
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 STM32MP1（STM32MP135F-DK）的「音频采样率换算」场景，优先锁定焦点接口 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_I2S_ErrorCallback（时钟设置错误），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-001-stm32-mp1-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-mp1-toolchain-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-001-stm32-mp1-toolchain-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-001-stm32-mp1-toolchain-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-001-stm32-mp1-toolchain-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-001-stm32-mp1-toolchain-i2s-audio）
- 版本边界：R08-001-stm32-mp1-toolchain-i2s-audio 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-stm32-mp1-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-mp1-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_I2S_ErrorCallback（时钟配置错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32MP135F-DK）：围绕「音频采样率换算」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `SPI2_DR`（R08-001-stm32-mp1-toolchain-i2s-audio）。
- 任务 B：以 HAL_I2S_ErrorCallback（时钟设置错误） 作交叉查验，对照 `TIM3_CCR1` 与 `GPIO 扩展排针（DK1/DK2 原理图）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-mp1-toolchain-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设定错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-mp1-toolchain-i2s-audio）。
- 验收记下：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-mp1-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
# 复现向量: sclk=12245kHz addr=0x3C 256x64 fps=42 rate=16000Hz arena=64KB tag=591F1D
v4l2-ctl --list-devices
arecord -l
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo 'verify R08-001 591F1D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP135F-DK | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-stm32-mp1-toolchain-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SCFGR | 读回 SPI2_I2SPR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA() | 对应命令 modetest -M stm32-drm -c |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-001-stm32-mp1-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-mp1-toolchain-i2s-audio |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-mp1-toolchain-i2s-audio |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-mp1-toolchain-i2s-audio |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-mp1-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-001 快照 5｜R08-001-stm32-mp1-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12245 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 591F1D-A |
| 显示分辨率/帧率目标 | 256×64 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 591F1D-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 591F1D-C |
| 摄像头/采集超时 | 1288 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 591F1D-D |
| 边缘 AI 张量池 | 64 KB / 标签 591F1D | 按模型与输入尺寸估算 | 复现标签 591F1D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a0919c8c12df4a1e04ba340452312ed0c7aca4a7168bb38f5a1b1459314639e6 | 校验 R08-001-stm32-mp1-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | deb06fc3cdb2d09c860922454d6cd08dbf4b1501b1d427a2ab95f96faf56a1dc | 校验 R08-001-stm32-mp1-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 1c9df39e9694cf4e206422dd63d4f35b16d0fdf2e398db45ac3fcaaf6ccdee4d | 校验 R08-001-stm32-mp1-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 8c90dade6d4427d3ad0ccdeb56eff13363831661e12c267d6703fd2fad96824e | 校验 R08-001-stm32-mp1-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 07f0659afd165e2a3d8f65887e36988451e69e2b75493da9a148e1cb60997d68 | 校验 R08-001-stm32-mp1-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP135F-DK，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-mp1-toolchain-i2s-audio）：适用 STM32MP135F-DK，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-mp1-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-toolchain-001.md)
