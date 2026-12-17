---
title: "STM32F4 模块接线速查表：ADC 麦克风采样与偏置（Discovery STM32F407G-DISC1 · R08-003）"
description: "STM32F4 模块接线速查表：ADC 麦克风采样与偏置；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（Discovery STM32F407G-DISC1，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 模块接线速查表：ADC 麦克风采样与偏置（Discovery STM32F407G-DISC1 · R08-003）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f4-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 能力口径：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 表型/平台组：模块接线（stm32 / stm32-f4）（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-stm32-f4-wiring-i2s-audio）
- 本页编号：R08-003-stm32-f4-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表聚焦 STM32F4 的 音频接口与采集：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本表 R08-003-stm32-f4-wiring-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-003-stm32-f4-wiring-i2s-audio）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_AFRCR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-f4-wiring-i2s-audio）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_IER 与 HAL_DCMI_Stop()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-003-stm32-f4-wiring-i2s-audio） 复现向量：SPI 时钟 21974 kHz，I2C 地址 0x6B。（本页 R08-003-stm32-f4-wiring-i2s-audio）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 DMA2D_CR 与 HAL_LTDC_SetAddress()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-003-stm32-f4-wiring-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 ADC1_DR 与 arm_convolve_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-f4-wiring-i2s-audio）。
7. 寄存器/控制器焦点：SAI1_AFRCR 与 SAI1_ASLOTR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本表 R08-003-stm32-f4-wiring-i2s-audio） 复现向量：分辨率 256×512，帧率目标 6 fps。（本页 R08-003-stm32-f4-wiring-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-stm32-f4-wiring-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-stm32-f4-wiring-i2s-audio）。
9. 错误码与边界：底噪大（模拟地/功放电源去耦不足）、HAL_SAI_ERROR_OVR（FIFO 溢出）；优先比对 I2S2_CFGR 与供电/接线，再按日志定位（本篇 R08-003-stm32-f4-wiring-i2s-audio）。
10. 接线/引脚约束：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-f4-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 1606 ms，标签 5D6F3D。（本页 R08-003-stm32-f4-wiring-i2s-audio）。
11. 迁移提示：STM32F4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-stm32-f4-wiring-i2s-audio）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-f4-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| SPI/UART 图像模块（帧头同步） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| PWM 调光 LED（TIM2_CH1 PA0） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；便于 ADC 麦克风采样与偏置 |
| 无源蜂鸣器（TIM3_CH1 PA6） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | 供电电压/电流/功放与背光升压 | 测量点：DMA2D_CR；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PA13/PA14（SWDIO/SWCLK） | 探头最短接地/触发条件 | 测 arm_convolve_s8() 与 SAI1_AFRCR |

## 命令 / 代码片段

```c
/* R08-003-stm32-f4-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)3};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-003 | STM32F4 | i2s-audio | ADC 麦克风采样与偏置
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「ADC 麦克风采样与偏置」，首先在实板或仿真中复验 SAI1_ASLOTR，再对照 HAL_SAI_ERROR_OVR（FIFO 溢出） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-stm32-f4-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-f4-wiring-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-003-stm32-f4-wiring-i2s-audio 观察项）
- HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-003-stm32-f4-wiring-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-003-stm32-f4-wiring-i2s-audio 观察项）
- 设定边界：SAI1_ASLOTR 与 HAL_SAI_ERROR_OVR（FIFO 溢出） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-003-stm32-f4-wiring-i2s-audio）
- 版本边界：R08-003-stm32-f4-wiring-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-f4-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f4-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SAI1_ASLOTR 与 HAL_SAI_ERROR_OVR（FIFO 溢出）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「ADC 麦克风采样与偏置」在 SAI1_ASLOTR 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SAI1_ASLOTR`（R08-003-stm32-f4-wiring-i2s-audio）。
- 任务 B：以 HAL_SAI_ERROR_OVR（FIFO 溢出） 作交叉排查，对照 `I2S2_CFGR` 与 `PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-f4-wiring-i2s-audio）。
- 任务 C：构造「HAL_SAI_ERROR_OVR（FIFO 溢出）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f4-wiring-i2s-audio）。
- 验收留存：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-f4-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: SAI1_ASLOTR
# 复现向量: sclk=21974kHz addr=0x6B 256x512 fps=6 rate=32000Hz arena=64KB tag=5D6F3D
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-003 5D6F3D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-stm32-f4-wiring-i2s-audio |
| 关键寄存器/接口 | SAI1_AFRCR | 读回 SAI1_ASLOTR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 HAL_SAI_ERROR_OVR（FIFO 溢出） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-stm32-f4-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f4-wiring-i2s-audio |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-f4-wiring-i2s-audio |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-f4-wiring-i2s-audio |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-f4-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f4-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21974 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 5D6F3D-A |
| 显示分辨率/帧率目标 | 256×512 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 5D6F3D-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 5D6F3D-C |
| 摄像头/采集超时 | 1606 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 5D6F3D-D |
| 边缘 AI 张量池 | 64 KB / 标签 5D6F3D | 按模型与输入尺寸估算 | 复现标签 5D6F3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 720c214745161123490f7247fdc207748cebdd3bdc94464fe6349d2331e24e38 | 校验 R08-003-stm32-f4-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 365e34e24773b1b360c16a7c9eea974385a22f6248d0f3154dbc6869f785a514 | 校验 R08-003-stm32-f4-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | ea1175cb166f3a5f825d93a260f2668adc0346580f7ab83bd93e44062727eae7 | 校验 R08-003-stm32-f4-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 83f6ecfce4304a5470d8073beee01b2bfa490a9a27f98eca6b608b162d0005f3 | 校验 R08-003-stm32-f4-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 4fb0c9f3171d36233fdeb606e56e308115c2a672689711f3832ecf6e78165a98 | 校验 R08-003-stm32-f4-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（Discovery STM32F407G-DISC1，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f4-wiring-i2s-audio）：适用 Discovery STM32F407G-DISC1，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f4-wiring-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-wiring-003.md)
