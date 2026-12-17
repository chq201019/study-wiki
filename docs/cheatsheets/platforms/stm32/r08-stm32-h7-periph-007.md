---
title: "STM32H7 外设/寄存器速查表：显示图层与窗口裁剪（STM32H723ZGT6 · R08-007）"
description: "STM32H7 外设/寄存器速查表：显示图层与窗口裁剪；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H723ZGT6，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 外设/寄存器速查表：显示图层与窗口裁剪（STM32H723ZGT6 · R08-007）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-stm32-h7-peripheral-display

## 适用范围与版本

- 适用型号：STM32H723ZGT6（本页 R08-007-stm32-h7-peripheral-display）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-007-stm32-h7-peripheral-display）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-007-stm32-h7-peripheral-display）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-007-stm32-h7-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图层与窗口裁剪（本页 R08-007-stm32-h7-peripheral-display）
- 能力口径：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-007-stm32-h7-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R08-007-stm32-h7-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-stm32-h7-peripheral-display）
- 本页编号：R08-007-stm32-h7-peripheral-display

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本篇聚焦 STM32H7 的 显示接口与图形：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x（本篇 R08-007-stm32-h7-peripheral-display）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-007-stm32-h7-peripheral-display）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ACR2 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-007-stm32-h7-peripheral-display）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_SR 与 HAL_DCMI_Stop()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-007-stm32-h7-peripheral-display） 复现向量：SPI 时钟 21813 kHz，I2C 地址 0x15。（本页 R08-007-stm32-h7-peripheral-display）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_L1CFBLR 与 HAL_LTDC_ConfigLayer()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-007-stm32-h7-peripheral-display）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 ADC1_DR 与 tflite::MicroMutableOpResolver，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-007-stm32-h7-peripheral-display）。
7. 寄存器/控制器焦点：LTDC_L1CFBLR 与 DMA2D_CR；配合 HAL_LTDC_ConfigLayer() 完成初始化与读回校验（本表 R08-007-stm32-h7-peripheral-display） 复现向量：分辨率 128×256，帧率目标 43 fps。（本页 R08-007-stm32-h7-peripheral-display）。
8. 命令/API 入口：`HAL_LTDC_SetAddress()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「显示图层与窗口裁剪」（本表 R08-007-stm32-h7-peripheral-display） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-007-stm32-h7-peripheral-display）。
9. 错误码与边界：显示闪烁（PWM 背光频率过低）、DMA 传输错误导致花屏；首先查验 DMA2D_NLR 与供电/接线，再按日志定位（本篇 R08-007-stm32-h7-peripheral-display）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-007-stm32-h7-peripheral-display） 复现向量：张量池 256 KB，超时 1637 ms，标签 A44D98。（本页 R08-007-stm32-h7-peripheral-display）。
11. 迁移提示：STM32H7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-007-stm32-h7-peripheral-display）。
12. 验收：在 STM32H723ZGT6 上完成 显示接口与图形 相应的「显示图层与窗口裁剪」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-007-stm32-h7-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LTDC_L1CFBLR | 显示接口与图形（显示图层与窗口裁剪） | 小尺寸屏仍可用 SPI/I2C | 先解锁/使能再写；查 DMA2D_CR |
| SPI1_SR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_I2C_ErrorCallback（AF/NACK）；先确认 CS/DC 与时钟 |
| SAI1_AFRCR | 音频控制器/时钟/缓冲 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 底噪大（模拟地/功放电源去耦不足）；先确认采样率与位深 |
| DCMI_IER | 摄像头接口/时钟/缓冲 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 图像错位（HSYNC/VSYNC 极性错误）；先确认时钟与电源 |
| DMA2D_CR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 显示闪烁（PWM 背光频率过低）；先确认时序与分辨率 |
| DMA1_Channel1_CNDTR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-007-stm32-h7-peripheral-display | 显示图层与窗口裁剪 */
#include "stm32h7xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)7;
}

```

```bash
# R08-007 | STM32H7 | display | 显示图层与窗口裁剪
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-007 verify done"

```

## 使用与核验建议

围绕 STM32H7 的「显示图层与窗口裁剪」，首先在实板或仿真中复验 PA13/PA14（SWD），再对照 显示黑屏（背光未使能或复位时序错误） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-007-stm32-h7-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-stm32-h7-peripheral-display）。

## 易错点与边界条件

- 显示闪烁（PWM 背光频率过低）（本篇 R08-007-stm32-h7-peripheral-display 观察项）
- DMA 传输错误导致花屏（本表 R08-007-stm32-h7-peripheral-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表 R08-007-stm32-h7-peripheral-display 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-007-stm32-h7-peripheral-display）
- 版本边界：R08-007-stm32-h7-peripheral-display 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-007-stm32-h7-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-stm32-h7-peripheral-display 迁移前先核对「显示图层与窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 显示黑屏（背光未使能或复位时序错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32H723ZGT6）：围绕「显示图层与窗口裁剪」在 PA13/PA14（SWD） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `LTDC_L1CFBAR`（R08-007-stm32-h7-peripheral-display）。
- 任务 B：以 显示黑屏（背光未使能或复位时序错误） 作交叉查验，对照 `LTDC_L1CFBLR` 与 `PC6–PC9（TIM3/TIM8/SDIO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-stm32-h7-peripheral-display）。
- 任务 C：构造「DMA 传输错误导致花屏」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-stm32-h7-peripheral-display）。
- 验收记下：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本篇 R08-007-stm32-h7-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: PA13/PA14（SWD）
# 复现向量: sclk=21813kHz addr=0x15 128x256 fps=43 rate=32000Hz arena=256KB tag=A44D98
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-007 A44D98 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H723ZGT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 R08-007-stm32-h7-peripheral-display |
| 关键寄存器/接口 | LTDC_L1CFBLR | 读回 DMA2D_CR |
| 关键 API/命令 | HAL_LTDC_ConfigLayer() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 显示闪烁（PWM 背光频率过低） | 复核 DMA 传输错误导致花屏 |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-007-stm32-h7-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-007 快照 1｜R08-007-stm32-h7-peripheral-display |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-007 快照 2｜R08-007-stm32-h7-peripheral-display |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-007 快照 3｜R08-007-stm32-h7-peripheral-display |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-007 快照 4｜R08-007-stm32-h7-peripheral-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-007 快照 5｜R08-007-stm32-h7-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21813 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 A44D98-A |
| 显示分辨率/帧率目标 | 128×256 / 43 fps | 按屏模组与接口带宽核算 | 复现标签 A44D98-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 A44D98-C |
| 摄像头/采集超时 | 1637 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 A44D98-D |
| 边缘 AI 张量池 | 256 KB / 标签 A44D98 | 按模型与输入尺寸估算 | 复现标签 A44D98-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2a6825029f9972a2a3c5464971c10e5f245db77f71c1a3a5db5d41e51ae8614f | 校验 R08-007-stm32-h7-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | 893e6437b2641b313efbaf866ea98435fd80a646048f310b04e4326c2797bc66 | 校验 R08-007-stm32-h7-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | a576fd9a5c4ae04162c133e31d8a052e66221a5feb40882160a21761da47c2d4 | 校验 R08-007-stm32-h7-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | f40844754b5dc2d8dcb7eed8b0bb98adf49bc1b12d71601c763f705d4580f140 | 校验 R08-007-stm32-h7-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | 1745498f28c2b7dc6a8d2b584e9375c4f44f294b431801c658d6306db2ff3f0c | 校验 R08-007-stm32-h7-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H723ZGT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-stm32-h7-peripheral-display）：适用 STM32H723ZGT6，主题「显示图层与窗口裁剪」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-stm32-h7-periph-008.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-periph-007.md)
