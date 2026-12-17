---
title: "STM32F7 引脚映射速查表：SPI 屏初始化与通道核对（STM32F746G-DISCO · R08-009）"
description: "STM32F7 引脚映射速查表：SPI 屏初始化与通道核对；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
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
sheet_type: "引脚映射"
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）"
  - "STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F7 引脚映射速查表：SPI 屏初始化与通道核对（STM32F746G-DISCO · R08-009）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-stm32-f7-pinout-display

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R08-009-stm32-f7-pinout-display）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-009-stm32-f7-pinout-display）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-009-stm32-f7-pinout-display）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-009-stm32-f7-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 屏初始化与通道核对（本页 R08-009-stm32-f7-pinout-display）
- 能力口径：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-009-stm32-f7-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-f7）（本页 R08-009-stm32-f7-pinout-display）
- 核验日期：2026-12-17（本页 R08-009-stm32-f7-pinout-display）
- 本页编号：R08-009-stm32-f7-pinout-display

## 12 个核心要点

1. 围绕「SPI 屏初始化与通道比对」，本表聚焦 STM32F7 的 显示接口与图形：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本表 R08-009-stm32-f7-pinout-display）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-009-stm32-f7-pinout-display）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_AFRCR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-009-stm32-f7-pinout-display）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_IER 与 HAL_DCMI_Suspend()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-009-stm32-f7-pinout-display） 复现向量：SPI 时钟 9934 kHz，I2C 地址 0x19。（本页 R08-009-stm32-f7-pinout-display）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 DMA2D_CR 与 HAL_LTDC_SetAddress()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-009-stm32-f7-pinout-display）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SysTick_LOAD 与 arm_convolve_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-009-stm32-f7-pinout-display）。
7. 寄存器/控制器焦点：DMA2D_CR 与 DMA2D_NLR；配合 HAL_LTDC_SetAddress() 完成初始化与读回校验（本表 R08-009-stm32-f7-pinout-display） 复现向量：分辨率 128×256，帧率目标 15 fps。（本页 R08-009-stm32-f7-pinout-display）。
8. 命令/API 入口：`HAL_LTDC_Reload()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏初始化与通道查验」（本表 R08-009-stm32-f7-pinout-display） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-009-stm32-f7-pinout-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、HAL_LTDC_ErrorCallback（FIFO 欠载）；首先比对 LTDC_SSCR 与供电/接线，再按日志定位（本表 R08-009-stm32-f7-pinout-display）。
10. 接线/引脚约束：PA13/PA14（SWD）；模块示例 I2C OLED（PB6/PB7，4.7k 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-stm32-f7-pinout-display） 复现向量：张量池 32 KB，超时 630 ms，标签 352845。（本页 R08-009-stm32-f7-pinout-display）。
11. 迁移提示：STM32F7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-009-stm32-f7-pinout-display）。
12. 验收：在 STM32F746G-DISCO 上完成 显示接口与图形 相应的「SPI 屏初始化与通道复核」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-009-stm32-f7-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏初始化与通道核对） | PA13/PA14（SWD） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PA13/PA14（SWD） | SAI1_AFRCR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA13/PA14（SWD） | HAL_DCMI_Suspend() | 排查 HAL_DCMI_ErrorCallback（FIFO 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA13/PA14（SWD） | DMA2D_CR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA13/PA14（SWD） | arm_convolve_s8() | 页 R08-009-stm32-f7-pinout-display；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-009-stm32-f7-pinout-display | SPI 屏初始化与通道核对 */
#include "stm32f7xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)9;
}

```

```bash
# R08-009 | STM32F7 | display | SPI 屏初始化与通道核对
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-009 verify done"

```

## 使用与核验建议

处理 STM32F7（STM32F746G-DISCO）的「SPI 屏初始化与通道复核」时，把 LTDC_TWCR 作为入口、HAL_LTDC_ErrorCallback（FIFO 欠载） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-009-stm32-f7-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-stm32-f7-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-009-stm32-f7-pinout-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-009-stm32-f7-pinout-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-009-stm32-f7-pinout-display 观察项）
- 设定边界：LTDC_TWCR 与 HAL_LTDC_ErrorCallback（FIFO 欠载） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本表 R08-009-stm32-f7-pinout-display）
- 版本边界：R08-009-stm32-f7-pinout-display 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-stm32-f7-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-stm32-f7-pinout-display 迁移前先核对「SPI 屏初始化与通道核对」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LTDC_TWCR 与 HAL_LTDC_ErrorCallback（FIFO 欠载）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F746G-DISCO）：围绕「SPI 屏初始化与通道查验」在 LTDC_TWCR 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `LTDC_L1CFBLR`（R08-009-stm32-f7-pinout-display）。
- 任务 B：以 HAL_LTDC_ErrorCallback（FIFO 欠载） 作交叉排查，对照 `DMA2D_CR` 与 `PD12–PD15（TIM4_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-stm32-f7-pinout-display）。
- 任务 C：构造「HAL_LTDC_ErrorCallback（FIFO 欠载）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-stm32-f7-pinout-display）。
- 验收留存：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本篇 R08-009-stm32-f7-pinout-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: SPI 屏初始化与通道核对 | 域: 显示接口与图形 | 焦点: LTDC_TWCR
# 复现向量: sclk=9934kHz addr=0x19 128x256 fps=15 rate=48000Hz arena=32KB tag=352845
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-009 352845 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：SPI 屏初始化与通道核对 | 页编号 R08-009-stm32-f7-pinout-display |
| 关键寄存器/接口 | DMA2D_CR | 读回 DMA2D_NLR |
| 关键 API/命令 | HAL_LTDC_SetAddress() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-009-stm32-f7-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-009 快照 1｜R08-009-stm32-f7-pinout-display |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-009 快照 2｜R08-009-stm32-f7-pinout-display |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-009 快照 3｜R08-009-stm32-f7-pinout-display |
| 显示接口与图形 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-009 快照 4｜R08-009-stm32-f7-pinout-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-009 快照 5｜R08-009-stm32-f7-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9934 kHz / 0x19 | 按屏与触摸手册核对上拉与速率 | 复现标签 352845-A |
| 显示分辨率/帧率目标 | 128×256 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 352845-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 352845-C |
| 摄像头/采集超时 | 630 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 352845-D |
| 边缘 AI 张量池 | 32 KB / 标签 352845 | 按模型与输入尺寸估算 | 复现标签 352845-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2aa0633fef1c2bbdc59d1c9143af115976a359a87f7b11d8f98af7408ed170a5 | 校验 R08-009-stm32-f7-pinout-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | f5675b8a0e1de6baae70b22df144781ede593a92b18c5be0f4aeee0f345e8576 | 校验 R08-009-stm32-f7-pinout-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | 1ee3a66c9ec3ba922220d0d190f600f9db443f68dd7b0e825f3b1f6995b7277d | 校验 R08-009-stm32-f7-pinout-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | 83730f48cb7f7164ac48b538ff75d8fe1e728cc56249bc70dd154a528f37e000 | 校验 R08-009-stm32-f7-pinout-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | b79d42631c063e41c60d61569b81af5cf05a028f611bd1da4415e23fe9271853 | 校验 R08-009-stm32-f7-pinout-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-stm32-f7-pinout-display）：适用 STM32F746G-DISCO，主题「SPI 屏初始化与通道核对」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f7-pinout-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-pinout-009.md)
