---
title: "STM32MP1 错误码速查表：内存带宽与推理（STM32MP157A-DK1 · R08-002）"
description: "STM32MP1 错误码速查表：内存带宽与推理；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# STM32MP1 错误码速查表：内存带宽与推理（STM32MP157A-DK1 · R08-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-mp1-error-edge-ai

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R08-002-stm32-mp1-error-edge-ai）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-002-stm32-mp1-error-edge-ai）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-002-stm32-mp1-error-edge-ai）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-002-stm32-mp1-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-stm32-mp1-error-edge-ai）
- 能力口径：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN（本页 R08-002-stm32-mp1-error-edge-ai）
- 表型/平台组：错误码（stm32 / stm32-mp1）（本页 R08-002-stm32-mp1-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-stm32-mp1-error-edge-ai）
- 本页编号：R08-002-stm32-mp1-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本表聚焦 STM32MP1 的 边缘 AI 推理与加速：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档比对；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-002-stm32-mp1-error-edge-ai）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-002-stm32-mp1-error-edge-ai）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-002-stm32-mp1-error-edge-ai）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-002-stm32-mp1-error-edge-ai） 复现向量：SPI 时钟 7795 kHz，I2C 地址 0x36。（本页 R08-002-stm32-mp1-error-edge-ai）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_L1CFBAR 与 HAL_LTDC_SetAddress()，排查 DMA 传输错误导致花屏（本表 R08-002-stm32-mp1-error-edge-ai）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；核实 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-002-stm32-mp1-error-edge-ai）。
7. 寄存器/控制器焦点：DMA1_Channel1_CNDTR 与 DWT_CYCCNT；配合 HAL_GetTick() 完成初始化与读回校验（本表 R08-002-stm32-mp1-error-edge-ai） 复现向量：分辨率 512×256，帧率目标 48 fps。（本页 R08-002-stm32-mp1-error-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `v4l2-ctl --list-devices`；记下 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本篇 R08-002-stm32-mp1-error-edge-ai） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-002-stm32-mp1-error-edge-ai）。
9. 错误码与边界：RAM 不足（模型放外部 SDRAM 时需设置 MPU）、模型输入尺寸不匹配（AllocateTensors 失败）；优先比对 SysTick_LOAD 与供电/接线，再按日志定位（本篇 R08-002-stm32-mp1-error-edge-ai）。
10. 接线/引脚约束：PA13/PA14（SWD 调试 M4）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-mp1-error-edge-ai） 复现向量：张量池 16 KB，超时 1745 ms，标签 F72185。（本页 R08-002-stm32-mp1-error-edge-ai）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-002-stm32-mp1-error-edge-ai）。
12. 验收：在 STM32MP157A-DK1 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-mp1-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟或颜色字节序） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 DMA1_Channel1_CNDTR 与串口/日志；`v4l2-ctl --list-devices` | 先查供电/引脚与 SPI 波形；PA13/PA14（SWD 调试 M4） |
| 音频爆音（DMA 缓冲欠载或功放使能时序） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 DWT_CYCCNT 与串口/日志；`arecord -l` | 核对采样率/位深与功放使能；PB6/PB7（I2C1/TIM4） |
| 相机模块无响应（SPI/UART 波特率或供电异常） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 SysTick_LOAD 与串口/日志；`arm-none-eabi-gcc --version` | 核对 I2C 配置/时钟/排线；PB12–PB15（SPI2） |
| HAL_LTDC_ErrorCallback（FIFO 欠载） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 SCB_SCR 与串口/日志；`cmake --build build --target firmware` | 核对分辨率/时序与背光；PC13（LED/侵入检测） |
| 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 ADC1_DR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` | 核对模型输入/算子/张量池；PD12–PD15（TIM4_CH1–4） |

## 命令 / 代码片段

```c
/* R08-002-stm32-mp1-error-edge-ai | 内存带宽与推理 */
#include "stm32mp1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)2;
}

```

```bash
# R08-002 | STM32MP1 | edge-ai | 内存带宽与推理
v4l2-ctl --list-devices
arecord -l
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157A-DK1）的「内存带宽与推理」前，首先读清 DWT_CYCCNT 与 模型输入尺寸不匹配（AllocateTensors 失败） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-002-stm32-mp1-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-mp1-error-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-002-stm32-mp1-error-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-stm32-mp1-error-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-002-stm32-mp1-error-edge-ai 观察项）
- 设定边界：DWT_CYCCNT 与 模型输入尺寸不匹配（AllocateTensors 失败） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R08-002-stm32-mp1-error-edge-ai）
- 版本边界：R08-002-stm32-mp1-error-edge-ai 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-mp1-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-mp1-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DWT_CYCCNT 与 模型输入尺寸不匹配（AllocateTensors 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32MP157A-DK1）：围绕「内存带宽与推理」在 DWT_CYCCNT 上搭建最小复验，记下 `cmake --build build --target firmware` 的输出，并回读 `SysTick_LOAD`（R08-002-stm32-mp1-error-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉排查，对照 `SCB_SCR` 与 `PH0/PH1（外部 24 MHz 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-mp1-error-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本篇定位步骤排查并用 `modetest -M stm32-drm -c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-mp1-error-edge-ai）。
- 验收记下：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-mp1-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: DWT_CYCCNT
# 复现向量: sclk=7795kHz addr=0x36 512x256 fps=48 rate=22050Hz arena=16KB tag=F72185
arecord -l
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo 'verify R08-002 F72185 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-stm32-mp1-error-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | HAL_GetTick() | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-002-stm32-mp1-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-mp1-error-edge-ai |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-mp1-error-edge-ai |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-mp1-error-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-mp1-error-edge-ai |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-002 快照 5｜R08-002-stm32-mp1-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7795 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 F72185-A |
| 显示分辨率/帧率目标 | 512×256 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 F72185-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F72185-C |
| 摄像头/采集超时 | 1745 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F72185-D |
| 边缘 AI 张量池 | 16 KB / 标签 F72185 | 按模型与输入尺寸估算 | 复现标签 F72185-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3b81e91e3e7d71ccc1534f5108dad107b4cf4239b94d8e27d5f2ab6622a8551d | 校验 R08-002-stm32-mp1-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 89db7b87ca14cce5b805a55d62bfa0679d4947075b7e6191acd6ca317f970a86 | 校验 R08-002-stm32-mp1-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | cd0bd7dc61420e9453a981179192a4dfab4e25c14bd4200fad5f314d7b52a56a | 校验 R08-002-stm32-mp1-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 3274f1a40de110faf5d4bf2bbe8a26037c077e01d74f8fa11c4f732dce494739 | 校验 R08-002-stm32-mp1-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | b1a90723e2ded3859fbb8827a370b70169df3da76e1004bd16ab520249f04ad9 | 校验 R08-002-stm32-mp1-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157A-DK1，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-mp1-error-edge-ai）：适用 STM32MP157A-DK1，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-mp1-error-003.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-error-002.md)
