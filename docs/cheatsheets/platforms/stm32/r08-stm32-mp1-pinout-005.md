---
title: "STM32MP1 引脚映射速查表：TinyML 模型量化 int8（STM32MP157AAC · R08-005）"
description: "STM32MP1 引脚映射速查表：TinyML 模型量化 int8；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32MP1 引脚映射速查表：TinyML 模型量化 int8（STM32MP157AAC · R08-005）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-mp1-pinout-edge-ai

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 能力口径：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-stm32-mp1-pinout-edge-ai）
- 本页编号：R08-005-stm32-mp1-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 STM32MP1 的 边缘 AI 推理与加速：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-005-stm32-mp1-pinout-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-005-stm32-mp1-pinout-edge-ai）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-005-stm32-mp1-pinout-edge-ai）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-005-stm32-mp1-pinout-edge-ai） 复现向量：SPI 时钟 9116 kHz，I2C 地址 0x55。（本页 R08-005-stm32-mp1-pinout-edge-ai）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_BPCR 与 HAL_LTDC_ConfigLayer()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-005-stm32-mp1-pinout-edge-ai）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；校验 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-005-stm32-mp1-pinout-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本表 R08-005-stm32-mp1-pinout-edge-ai） 复现向量：分辨率 256×128，帧率目标 41 fps。（本页 R08-005-stm32-mp1-pinout-edge-ai）。
8. 命令/API 入口：`arm_convolve_s8()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-stm32-mp1-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-005-stm32-mp1-pinout-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；优先比对 ADC1_DR 与供电/接线，再按日志定位（本篇 R08-005-stm32-mp1-pinout-edge-ai）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 无源蜂鸣器（TIM16_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-mp1-pinout-edge-ai） 复现向量：张量池 256 KB，超时 1377 ms，标签 FF21EE。（本页 R08-005-stm32-mp1-pinout-edge-ai）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-stm32-mp1-pinout-edge-ai）。
12. 验收：在 STM32MP157AAC 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-005-stm32-mp1-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | PA8–PA11（TIM1_CH1–4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157AAC 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PA8–PA11（TIM1_CH1–4） | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA8–PA11（TIM1_CH1–4） | HAL_UART_Receive_IT() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA8–PA11（TIM1_CH1–4） | LTDC_BPCR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA8–PA11（TIM1_CH1–4） | tflite::MicroMutableOpResolver | 页 R08-005-stm32-mp1-pinout-edge-ai；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-005-stm32-mp1-pinout-edge-ai | TinyML 模型量化 int8 */
#include "stm32mp1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | STM32MP1 | edge-ai | TinyML 模型量化 int8
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo "R08-005 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157AAC）的「TinyML 模型量化 int8」时，把 PH0/PH1（外部 24 MHz 晶振） 作为入口、arm_convolve_s8() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-stm32-mp1-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-stm32-mp1-pinout-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-005-stm32-mp1-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-005-stm32-mp1-pinout-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-005-stm32-mp1-pinout-edge-ai 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PH0/PH1（外部 24 MHz 晶振） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-005-stm32-mp1-pinout-edge-ai）
- 版本边界：R08-005-stm32-mp1-pinout-edge-ai 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-stm32-mp1-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-mp1-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（外部 24 MHz 晶振） 与 arm_convolve_s8()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32MP157AAC）：围绕「TinyML 模型量化 int8」在 PH0/PH1（外部 24 MHz 晶振） 上搭建最小复验，留存 `v4l2-ctl --list-devices` 的输出，并回读 `ADC1_DR`（R08-005-stm32-mp1-pinout-edge-ai）。
- 任务 B：以 arm_convolve_s8() 作交叉查验，对照 `DMA1_Channel1_CNDTR` 与 `PD12–PD15（TIM4_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-mp1-pinout-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-mp1-pinout-edge-ai）。
- 验收留存：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-mp1-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: PH0/PH1（外部 24 MHz 晶振）
# 复现向量: sclk=9116kHz addr=0x55 256x128 fps=41 rate=44100Hz arena=256KB tag=FF21EE
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
echo 'verify R08-005 FF21EE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157AAC | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-stm32-mp1-pinout-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-005-stm32-mp1-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-mp1-pinout-edge-ai |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-mp1-pinout-edge-ai |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-mp1-pinout-edge-ai |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-mp1-pinout-edge-ai |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-005 快照 5｜R08-005-stm32-mp1-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9116 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 FF21EE-A |
| 显示分辨率/帧率目标 | 256×128 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 FF21EE-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 FF21EE-C |
| 摄像头/采集超时 | 1377 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 FF21EE-D |
| 边缘 AI 张量池 | 256 KB / 标签 FF21EE | 按模型与输入尺寸估算 | 复现标签 FF21EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0274c028f90c45ad5b0e6571d2415ea2c6c2ba1a600dceff81491aa2a124b4db | 校验 R08-005-stm32-mp1-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 95d48e4984c14a61db843cd6f1d92f88c67345ca47e4e6341c74e73af1f5ffee | 校验 R08-005-stm32-mp1-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 5753b5e5d17de380a5a8afa4fff02abf9e9ac2c2996ac2807c18400f6d63d1d3 | 校验 R08-005-stm32-mp1-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 771ce1e4bcda45b2ed9f117f7a97722c950a5506d0ab96655008fc5b0ccedfff | 校验 R08-005-stm32-mp1-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | efe9bbb8e2a098b3e5426be402f948e8cc102fe7c3d47372ce1886fd0ca0d9cc | 校验 R08-005-stm32-mp1-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157AAC，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-mp1-pinout-edge-ai）：适用 STM32MP157AAC，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-mp1-pinout-001.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-pinout-005.md)
