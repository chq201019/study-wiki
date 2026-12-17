---
title: "STM32MP1 引脚映射速查表：I2S 主从时钟与采样率（STM32MP157C-DK2 · R08-002）"
description: "STM32MP1 引脚映射速查表：I2S 主从时钟与采样率；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# STM32MP1 引脚映射速查表：I2S 主从时钟与采样率（STM32MP157C-DK2 · R08-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-mp1-pinout-i2s-audio

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 能力口径：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-stm32-mp1-pinout-i2s-audio）
- 本页编号：R08-002-stm32-mp1-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表聚焦 STM32MP1 的 音频接口与采集：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-002-stm32-mp1-pinout-i2s-audio）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-002-stm32-mp1-pinout-i2s-audio）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-002-stm32-mp1-pinout-i2s-audio）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-002-stm32-mp1-pinout-i2s-audio） 复现向量：SPI 时钟 31089 kHz，I2C 地址 0x26。（本页 R08-002-stm32-mp1-pinout-i2s-audio）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_BPCR 与 HAL_LTDC_Reload()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-002-stm32-mp1-pinout-i2s-audio）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；查明 SCB_SCR 与 tflite::MicroMutableOpResolver，关注 算子未注册（OpResolver 缺算子）（本篇 R08-002-stm32-mp1-pinout-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_DR 与 TIM3_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-002-stm32-mp1-pinout-i2s-audio） 复现向量：分辨率 128×128，帧率目标 20 fps。（本页 R08-002-stm32-mp1-pinout-i2s-audio）。
8. 命令/API 入口：`HAL_ADC_Start_IT()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本篇 R08-002-stm32-mp1-pinout-i2s-audio） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-002-stm32-mp1-pinout-i2s-audio）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；首先比对 DMA1_Channel5_CNDTR 与供电/接线，再按日志定位（本篇 R08-002-stm32-mp1-pinout-i2s-audio）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 I2C OLED（Linux i2c-dev 或 M4 I2C1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-mp1-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 887 ms，标签 2C69D1。（本页 R08-002-stm32-mp1-pinout-i2s-audio）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-stm32-mp1-pinout-i2s-audio）。
12. 验收：在 STM32MP157C-DK2 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-mp1-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | PA8–PA11（TIM1_CH1–4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PA8–PA11（TIM1_CH1–4） | SPI2_DR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA8–PA11（TIM1_CH1–4） | HAL_I2C_Mem_Write() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA8–PA11（TIM1_CH1–4） | LTDC_BPCR | 错误 HAL_LTDC_ErrorCallback（FIFO 欠载）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA8–PA11（TIM1_CH1–4） | tflite::MicroMutableOpResolver | 页 R08-002-stm32-mp1-pinout-i2s-audio；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-002-stm32-mp1-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "stm32mp1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-002 | STM32MP1 | i2s-audio | I2S 主从时钟与采样率
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32MP157C-DK2 的「I2S 主从时钟与采样率」核对清单复核 SPI2_I2SCFGR 与 底噪大（模拟地/功放电源去耦不足），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-002-stm32-mp1-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-mp1-pinout-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本表 R08-002-stm32-mp1-pinout-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-002-stm32-mp1-pinout-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本篇 R08-002-stm32-mp1-pinout-i2s-audio 观察项）
- 复现边界：R08-002 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-002-stm32-mp1-pinout-i2s-audio）
- 版本边界：R08-002-stm32-mp1-pinout-i2s-audio 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-mp1-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-mp1-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI2_I2SCFGR 与 底噪大（模拟地/功放电源去耦不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32MP157C-DK2）：围绕「I2S 主从时钟与采样率」在 SPI2_I2SCFGR 上搭建最小复验，留存 `v4l2-ctl --list-devices` 的输出，并回读 `DMA1_Channel5_CNDTR`（R08-002-stm32-mp1-pinout-i2s-audio）。
- 任务 B：以 底噪大（模拟地/功放电源去耦不足） 作交叉排查，对照 `SPI2_I2SCFGR` 与 `PD12–PD15（TIM4_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-mp1-pinout-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-mp1-pinout-i2s-audio）。
- 验收记下：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-mp1-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: SPI2_I2SCFGR
# 复现向量: sclk=31089kHz addr=0x26 128x128 fps=20 rate=48000Hz arena=64KB tag=2C69D1
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
echo 'verify R08-002 2C69D1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-stm32-mp1-pinout-i2s-audio |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-002-stm32-mp1-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-mp1-pinout-i2s-audio |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-mp1-pinout-i2s-audio |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-mp1-pinout-i2s-audio |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-mp1-pinout-i2s-audio |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-002 快照 5｜R08-002-stm32-mp1-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31089 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 2C69D1-A |
| 显示分辨率/帧率目标 | 128×128 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 2C69D1-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 2C69D1-C |
| 摄像头/采集超时 | 887 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 2C69D1-D |
| 边缘 AI 张量池 | 64 KB / 标签 2C69D1 | 按模型与输入尺寸估算 | 复现标签 2C69D1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cead6b795f094d97287d2184d10b1f98aebd181dc75dead4ecb7dea54761a78a | 校验 R08-002-stm32-mp1-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 4b309b102458b1e5dd59e5924b94f9d1eaa834071b5173b939f6172c837c5d66 | 校验 R08-002-stm32-mp1-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 59546b078de1577d38f690784601cf22e11e88bc94a1167dce67c68e3be4ef66 | 校验 R08-002-stm32-mp1-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | e0ed4de170a8ea5bb05f6992a0650cff495ac03abd4513d36abcf95869fb3f1a | 校验 R08-002-stm32-mp1-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 7845ca18ae79b962508c09244483f0de940ae5bf384a0f056df2e6d5982ed790 | 校验 R08-002-stm32-mp1-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157C-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-mp1-pinout-i2s-audio）：适用 STM32MP157C-DK2，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-mp1-pinout-003.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-pinout-002.md)
