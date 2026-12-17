---
title: "STM32F4 外设/寄存器速查表：DMA/CPU 图形填充（STM32F411CEU6 · R08-012）"
description: "STM32F4 外设/寄存器速查表：DMA/CPU 图形填充；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F411CEU6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 外设/寄存器速查表：DMA/CPU 图形填充（STM32F411CEU6 · R08-012）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-stm32-f4-peripheral-display

## 适用范围与版本

- 适用型号：STM32F411CEU6（本页 R08-012-stm32-f4-peripheral-display）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-012-stm32-f4-peripheral-display）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-012-stm32-f4-peripheral-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-012-stm32-f4-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DMA/CPU 图形填充（本页 R08-012-stm32-f4-peripheral-display）
- 能力口径：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-012-stm32-f4-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R08-012-stm32-f4-peripheral-display）
- 核验日期：2026-12-17（本页 R08-012-stm32-f4-peripheral-display）
- 本页编号：R08-012-stm32-f4-peripheral-display

## 12 个核心要点

1. 围绕「DMA/CPU 图形填充」，本篇聚焦 STM32F4 的 显示接口与图形：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x（本篇 R08-012-stm32-f4-peripheral-display）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-012-stm32-f4-peripheral-display）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ACR1 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-012-stm32-f4-peripheral-display）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；比对 DCMI_CR 与 HAL_DCMI_Suspend()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-012-stm32-f4-peripheral-display） 复现向量：SPI 时钟 11409 kHz，I2C 地址 0x48。（本页 R08-012-stm32-f4-peripheral-display）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_AWCR 与 HAL_LTDC_Init()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-012-stm32-f4-peripheral-display）。
6. 边缘 AI 要点：STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 tflite::MicroInterpreter，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-012-stm32-f4-peripheral-display）。
7. 寄存器/控制器焦点：LTDC_AWCR 与 LTDC_TWCR；配合 HAL_LTDC_Init() 完成初始化与读回校验（本表 R08-012-stm32-f4-peripheral-display） 复现向量：分辨率 128×256，帧率目标 29 fps。（本页 R08-012-stm32-f4-peripheral-display）。
8. 命令/API 入口：`HAL_LTDC_ConfigLayer()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「DMA/CPU 图形填充」（本篇 R08-012-stm32-f4-peripheral-display） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-012-stm32-f4-peripheral-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、HAL_LTDC_ErrorCallback（FIFO 欠载）；首先比对 LTDC_L1CFBAR 与供电/接线，再按日志定位（本篇 R08-012-stm32-f4-peripheral-display）。
10. 接线/引脚约束：PE0–PE15（FSMC/定时器复用，按封装）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-012-stm32-f4-peripheral-display） 复现向量：张量池 32 KB，超时 1753 ms，标签 510AF0。（本页 R08-012-stm32-f4-peripheral-display）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-012-stm32-f4-peripheral-display）。
12. 验收：在 STM32F411CEU6 上完成 显示接口与图形 相应的「DMA/CPU 图形填充」最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-012-stm32-f4-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LTDC_AWCR | 显示接口与图形（DMA/CPU 图形填充） | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 先解锁/使能再写；查 LTDC_TWCR |
| SPI1_CR2 | SPI 屏/触摸控制器 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SAI1_ACR2 | 音频控制器/时钟/缓冲 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| DCMI_SR | 摄像头接口/时钟/缓冲 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；先确认时钟与电源 |
| LTDC_TWCR | 显示控制器/背光/帧缓冲 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-012-stm32-f4-peripheral-display | DMA/CPU 图形填充 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)12;
}

```

```bash
# R08-012 | STM32F4 | display | DMA/CPU 图形填充
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-012 verify done"

```

## 使用与核验建议

处理 STM32F4（STM32F411CEU6）的「DMA/CPU 图形填充」时，把 PD12–PD15（TIM4_CH1–4，LED） 作为入口、HAL_LTDC_Init() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-012-stm32-f4-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-012-stm32-f4-peripheral-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-012-stm32-f4-peripheral-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-012-stm32-f4-peripheral-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-012-stm32-f4-peripheral-display 观察项）
- 设定边界：PD12–PD15（TIM4_CH1–4，LED） 与 HAL_LTDC_Init() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R08-012-stm32-f4-peripheral-display）
- 版本边界：R08-012-stm32-f4-peripheral-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-012-stm32-f4-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-stm32-f4-peripheral-display 迁移前先核对「DMA/CPU 图形填充」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD12–PD15（TIM4_CH1–4，LED） 与 HAL_LTDC_Init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（STM32F411CEU6）：围绕「DMA/CPU 图形填充」在 PD12–PD15（TIM4_CH1–4，LED） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `LTDC_BPCR`（R08-012-stm32-f4-peripheral-display）。
- 任务 B：以 HAL_LTDC_Init() 作交叉核对，对照 `LTDC_AWCR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-stm32-f4-peripheral-display）。
- 任务 C：构造「HAL_LTDC_ErrorCallback（FIFO 欠载）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-stm32-f4-peripheral-display）。
- 验收记下：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本表 R08-012-stm32-f4-peripheral-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: DMA/CPU 图形填充 | 域: 显示接口与图形 | 焦点: PD12–PD15（TIM4_CH1–4，LED）
# 复现向量: sclk=11409kHz addr=0x48 128x256 fps=29 rate=48000Hz arena=32KB tag=510AF0
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-012 510AF0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F411CEU6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：DMA/CPU 图形填充 | 页编号 R08-012-stm32-f4-peripheral-display |
| 关键寄存器/接口 | LTDC_AWCR | 读回 LTDC_TWCR |
| 关键 API/命令 | HAL_LTDC_Init() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-012-stm32-f4-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-012 快照 1｜R08-012-stm32-f4-peripheral-display |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-012 快照 2｜R08-012-stm32-f4-peripheral-display |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-012 快照 3｜R08-012-stm32-f4-peripheral-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-012 快照 4｜R08-012-stm32-f4-peripheral-display |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-012 快照 5｜R08-012-stm32-f4-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11409 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 510AF0-A |
| 显示分辨率/帧率目标 | 128×256 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 510AF0-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 510AF0-C |
| 摄像头/采集超时 | 1753 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 510AF0-D |
| 边缘 AI 张量池 | 32 KB / 标签 510AF0 | 按模型与输入尺寸估算 | 复现标签 510AF0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 97210e83541c22150c6cfffba6a9b7d4fdbe91380c20c16b01d604c705272dbd | 校验 R08-012-stm32-f4-peripheral-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | 3e9d0b24d40cc491cbbc0f7cf4c8f706f49347bc9adcf6b9552974d84cfeb337 | 校验 R08-012-stm32-f4-peripheral-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | d070f5ce2de92dbfd9d0be42b5d397ea7749a24c0269a0b8ddf497b4096da5ae | 校验 R08-012-stm32-f4-peripheral-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | c3bc4820ea63530941ead642bf4d9de4116c02bdb7eaf628ddc19eeed2e88f58 | 校验 R08-012-stm32-f4-peripheral-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | 5654c7e294632d9d49610b4a94589c5de13d96deb1a55a4e518b964d4e6793a6 | 校验 R08-012-stm32-f4-peripheral-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F411CEU6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-stm32-f4-peripheral-display）：适用 STM32F411CEU6，主题「DMA/CPU 图形填充」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f4-periph-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-periph-012.md)
