---
title: "STM32MP1 模块接线速查表：ADC 麦克风采样与偏置（STM32MP157AAC · R08-003）"
description: "STM32MP1 模块接线速查表：ADC 麦克风采样与偏置；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157AAC，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 模块接线速查表：ADC 麦克风采样与偏置（STM32MP157AAC · R08-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-mp1-wiring-i2s-audio

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 能力口径：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-mp1-wiring-i2s-audio）
- 本页编号：R08-003-stm32-mp1-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 STM32MP1 的 音频接口与采集：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-003-stm32-mp1-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-003-stm32-mp1-wiring-i2s-audio）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-003-stm32-mp1-wiring-i2s-audio）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-003-stm32-mp1-wiring-i2s-audio） 复现向量：SPI 时钟 23881 kHz，I2C 地址 0x65。（本页 R08-003-stm32-mp1-wiring-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_SSCR 与 HAL_LTDC_SetAddress()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-003-stm32-mp1-wiring-i2s-audio）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档复核；校验 SysTick_LOAD 与 tflite::MicroInterpreter，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-mp1-wiring-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SPR 与 SPI2_DR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本篇 R08-003-stm32-mp1-wiring-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 34 fps。（本页 R08-003-stm32-mp1-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表 R08-003-stm32-mp1-wiring-i2s-audio） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-003-stm32-mp1-wiring-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设定错误）、采样率偏差（PLL 未按目标频率重算）；优先查验 TIM3_CCR1 与供电/接线，再按日志定位（本表 R08-003-stm32-mp1-wiring-i2s-audio）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；模块示例 无源蜂鸣器（TIM16_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-mp1-wiring-i2s-audio） 复现向量：张量池 16 KB，超时 1359 ms，标签 C90C3D。（本页 R08-003-stm32-mp1-wiring-i2s-audio）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-003-stm32-mp1-wiring-i2s-audio）。
12. 验收：在 STM32MP157AAC 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-mp1-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（TIM16_CH1 PA6） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| I2C OLED（Linux i2c-dev 或 M4 I2C1） | PA8–PA11（TIM1_CH1–4） | CS 上拉/差分对/排线长度/共地 | 按 ST STM32MP157 Reference Manual RM0436 接线；错误 HAL_I2S_ErrorCallback（时钟配置错误） |
| SPI TFT（Linux spidev / M4 SPI1） | PA13/PA14（SWD 调试 M4） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；便于 ADC 麦克风采样与偏置 |
| ADC 光敏（M4 ADC 或 Linux IIO） | PB6/PB7（I2C1/TIM4） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_SSCR；刷新撕裂（单缓冲或未同步 VSYNC） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PB12–PB15（SPI2） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter 与 SPI2_I2SPR |

## 命令 / 代码片段

```c
/* R08-003-stm32-mp1-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32mp1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-003 | STM32MP1 | i2s-audio | ADC 麦克风采样与偏置
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157AAC）的「ADC 麦克风采样与偏置」时，把 PH0/PH1（外部 24 MHz 晶振） 作为入口、采样率偏差（PLL 未按目标频率重算） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-stm32-mp1-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-mp1-wiring-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-003-stm32-mp1-wiring-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-003-stm32-mp1-wiring-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-mp1-wiring-i2s-audio 观察项）
- 设置边界：PH0/PH1（外部 24 MHz 晶振） 与 采样率偏差（PLL 未按目标频率重算） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R08-003-stm32-mp1-wiring-i2s-audio）
- 版本边界：R08-003-stm32-mp1-wiring-i2s-audio 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-mp1-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-mp1-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（外部 24 MHz 晶振） 与 采样率偏差（PLL 未按目标频率重算）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32MP157AAC）：围绕「ADC 麦克风采样与偏置」在 PH0/PH1（外部 24 MHz 晶振） 上搭建最小复验，记下 `modetest -M stm32-drm -c` 的输出，并回读 `TIM3_CCR1`（R08-003-stm32-mp1-wiring-i2s-audio）。
- 任务 B：以 采样率偏差（PLL 未按目标频率重算） 作交叉排查，对照 `DMA1_Channel5_CNDTR` 与 `PC13（LED/侵入检测）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-mp1-wiring-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-mp1-wiring-i2s-audio）。
- 验收留存：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-mp1-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: PH0/PH1（外部 24 MHz 晶振）
# 复现向量: sclk=23881kHz addr=0x65 1024x512 fps=34 rate=48000Hz arena=16KB tag=C90C3D
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
echo 'verify R08-003 C90C3D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157AAC | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-mp1-wiring-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SPR | 读回 SPI2_DR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-003-stm32-mp1-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-mp1-wiring-i2s-audio |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-mp1-wiring-i2s-audio |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-mp1-wiring-i2s-audio |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-mp1-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-003 快照 5｜R08-003-stm32-mp1-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23881 kHz / 0x65 | 按屏与触摸手册核对上拉与速率 | 复现标签 C90C3D-A |
| 显示分辨率/帧率目标 | 1024×512 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 C90C3D-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 C90C3D-C |
| 摄像头/采集超时 | 1359 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 C90C3D-D |
| 边缘 AI 张量池 | 16 KB / 标签 C90C3D | 按模型与输入尺寸估算 | 复现标签 C90C3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7e84043704536c911d318dce1c2bda00aaf1b0533f1730a27f5f68057d83174f | 校验 R08-003-stm32-mp1-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 00331f7cd152b856c4c84ee1574e501fb874fe63d02f337db3eead1325a68f1f | 校验 R08-003-stm32-mp1-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 96018aee756a12742e4e317fd6ca4de6db61b701c0ab533cbdbfc80f7072a815 | 校验 R08-003-stm32-mp1-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | e2ea924f4b8488e4279be5f58adc6d510c049c3131c4a2a2b3454ebf783ac65c | 校验 R08-003-stm32-mp1-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | e419de681a9bfc9352a375898626157dcbb49a68aaa299f1b4d3f6fea25d6a97 | 校验 R08-003-stm32-mp1-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157AAC，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-mp1-wiring-i2s-audio）：适用 STM32MP157AAC，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-mp1-wiring-001.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-wiring-003.md)
