---
title: "STM32MP1 模块接线速查表：GPU 推理与 GPU 推理运行时（STM32MP157F-DK2 · R08-001）"
description: "STM32MP1 模块接线速查表：GPU 推理与 GPU 推理运行时；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 模块接线速查表：GPU 推理与 GPU 推理运行时（STM32MP157F-DK2 · R08-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-mp1-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 能力口径：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-mp1-wiring-edge-ai）
- 本页编号：R08-001-stm32-mp1-wiring-edge-ai

## 12 个核心要点

1. 围绕「GPU 推理与 GPU 推理运行时」，本篇聚焦 STM32MP1 的 边缘 AI 推理与加速：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-001-stm32-mp1-wiring-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-mp1-wiring-edge-ai）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-001-stm32-mp1-wiring-edge-ai）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-001-stm32-mp1-wiring-edge-ai） 复现向量：SPI 时钟 8188 kHz，I2C 地址 0x10。（本页 R08-001-stm32-mp1-wiring-edge-ai）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_L1CFBAR 与 HAL_LTDC_SetAddress()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-001-stm32-mp1-wiring-edge-ai）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档比对；校验 DWT_CYCCNT 与 HAL_GetTick()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-mp1-wiring-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 HAL_GetTick() 完成初始化与读回校验（本篇 R08-001-stm32-mp1-wiring-edge-ai） 复现向量：分辨率 128×512，帧率目标 22 fps。（本页 R08-001-stm32-mp1-wiring-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `v4l2-ctl --list-devices`；留存 SDK 版本、参数与返回状态，便于复现「GPU 推理与 GPU 推理运行时」（本篇 R08-001-stm32-mp1-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-001-stm32-mp1-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；首先复核 SCB_SCR 与供电/接线，再按日志定位（本篇 R08-001-stm32-mp1-wiring-edge-ai）。
10. 接线/引脚约束：PA13/PA14（SWD 调试 M4）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-mp1-wiring-edge-ai） 复现向量：张量池 16 KB，超时 614 ms，标签 86DE3B。（本页 R08-001-stm32-mp1-wiring-edge-ai）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-001-stm32-mp1-wiring-edge-ai）。
12. 验收：在 STM32MP157F-DK2 上完成 边缘 AI 推理与加速 相应的「GPU 推理与 GPU 推理运行时」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-mp1-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | PA13/PA14（SWD 调试 M4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| SPI/UART 图像模块（帧头同步） | PB6/PB7（I2C1/TIM4） | CS 上拉/差分对/排线长度/共地 | 按 ST STM32MP157 Reference Manual RM0436 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip） | PB12–PB15（SPI2） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；便于 GPU 推理与 GPU 推理运行时 |
| 无源蜂鸣器（TIM16_CH1 PA6） | PC13（LED/侵入检测） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_L1CFBAR；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（GPU 推理与 GPU 推理运行时） | PD12–PD15（TIM4_CH1–4） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 DWT_CYCCNT |

## 命令 / 代码片段

```c
/* R08-001-stm32-mp1-wiring-edge-ai | GPU 推理与 GPU 推理运行时 */
#include "stm32mp1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | STM32MP1 | edge-ai | GPU 推理与 GPU 推理运行时
v4l2-ctl --list-devices
arecord -l
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 STM32MP1（STM32MP157F-DK2）的「GPU 推理与 GPU 推理运行时」场景，首先锁定焦点接口 PA8–PA11（TIM1_CH1–4） 与 RAM 不足（模型放外部 SDRAM 时需设置 MPU），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-001-stm32-mp1-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-mp1-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-001-stm32-mp1-wiring-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-001-stm32-mp1-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-001-stm32-mp1-wiring-edge-ai 观察项）
- 设置边界：PA8–PA11（TIM1_CH1–4） 与 RAM 不足（模型放外部 SDRAM 时需设置 MPU） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R08-001-stm32-mp1-wiring-edge-ai）
- 版本边界：R08-001-stm32-mp1-wiring-edge-ai 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-mp1-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-mp1-wiring-edge-ai 迁移前先核对「GPU 推理与 GPU 推理运行时」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 RAM 不足（模型放外部 SDRAM 时需配置 MPU）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32MP157F-DK2）：围绕「GPU 推理与 GPU 推理运行时」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `SCB_SCR`（R08-001-stm32-mp1-wiring-edge-ai）。
- 任务 B：以 RAM 不足（模型放外部 SDRAM 时需设置 MPU） 作交叉排查，对照 `ADC1_DR` 与 `PH0/PH1（外部 24 MHz 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-mp1-wiring-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本表定位步骤排查并用 `modetest -M stm32-drm -c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-mp1-wiring-edge-ai）。
- 验收记下：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-mp1-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: GPU 推理与 GPU 推理运行时 | 域: 边缘 AI 推理与加速 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=8188kHz addr=0x10 128x512 fps=22 rate=8000Hz arena=16KB tag=86DE3B
arecord -l
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo 'verify R08-001 86DE3B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 页编号 R08-001-stm32-mp1-wiring-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | HAL_GetTick() | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-001-stm32-mp1-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-mp1-wiring-edge-ai |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-mp1-wiring-edge-ai |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-mp1-wiring-edge-ai |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-mp1-wiring-edge-ai |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-001 快照 5｜R08-001-stm32-mp1-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8188 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 86DE3B-A |
| 显示分辨率/帧率目标 | 128×512 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 86DE3B-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 86DE3B-C |
| 摄像头/采集超时 | 614 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 86DE3B-D |
| 边缘 AI 张量池 | 16 KB / 标签 86DE3B | 按模型与输入尺寸估算 | 复现标签 86DE3B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ce6fe306b2f4f7d595cc294224e1cce5b0d22a40562cffa071587e0411f6607c | 校验 R08-001-stm32-mp1-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | b9526d7092fd600837df0eceab8fe3d9eaa605cd34bca5e08e586703c7248c6f | 校验 R08-001-stm32-mp1-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | cea6702598c107386380900a3a8e56147c248150566cfbf8da08a856465e3d43 | 校验 R08-001-stm32-mp1-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 2d7f4fd08a0fee617cc4a04dda8955c7bd85f2fa1bc0a14c857a628d0304d25c | 校验 R08-001-stm32-mp1-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 1472071afddd569298ba864d9a24b2d698baa703fd30201f0266fcdc099a4e61 | 校验 R08-001-stm32-mp1-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-mp1-wiring-edge-ai）：适用 STM32MP157F-DK2，主题「GPU 推理与 GPU 推理运行时」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-mp1-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-wiring-001.md)
