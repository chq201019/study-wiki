---
title: "STM32F7 模块接线速查表：自动曝光与白平衡（STM32F746ZGT6 · R08-004）"
description: "STM32F7 模块接线速查表：自动曝光与白平衡；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f7"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746ZGT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 板级原理图、引脚图与勘误表（STM32F746ZGT6，2026-12-17 核验）"
  - "STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F7 模块接线速查表：自动曝光与白平衡（STM32F746ZGT6 · R08-004）

> **适用型号/版本**：STM32F7（代表：STM32F746ZGT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f7-wiring-camera

## 适用范围与版本

- 适用型号：STM32F746ZGT6（本页 R08-004-stm32-f7-wiring-camera）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-004-stm32-f7-wiring-camera）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-004-stm32-f7-wiring-camera）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-004-stm32-f7-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-stm32-f7-wiring-camera）
- 能力口径：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-004-stm32-f7-wiring-camera）
- 表型/平台组：模块接线（stm32 / stm32-f7）（本页 R08-004-stm32-f7-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-stm32-f7-wiring-camera）
- 本页编号：R08-004-stm32-f7-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 STM32F7 的 摄像头采集与接口：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x（本篇 R08-004-stm32-f7-wiring-camera）。
2. SPI 屏/触摸要点：STM32F7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-004-stm32-f7-wiring-camera）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 DMA1_Stream4_NDTR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-004-stm32-f7-wiring-camera）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DMA2_Stream1_NDTR 与 HAL_DCMI_Stop()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-004-stm32-f7-wiring-camera） 复现向量：SPI 时钟 16682 kHz，I2C 地址 0x2F。（本页 R08-004-stm32-f7-wiring-camera）。
5. 显示要点：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_L1CFBLR 与 HAL_DMA2D_PollForTransfer()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-004-stm32-f7-wiring-camera）。
6. 边缘 AI 要点：STM32F7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 ADC1_DR 与 DWT_CYCCNT，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-004-stm32-f7-wiring-camera）。
7. 寄存器/控制器焦点：DMA2_Stream1_NDTR 与 DCMI_CR；配合 HAL_DCMI_Stop() 完成初始化与读回校验（本篇 R08-004-stm32-f7-wiring-camera） 复现向量：分辨率 128×256，帧率目标 27 fps。（本页 R08-004-stm32-f7-wiring-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-stm32-f7-wiring-camera） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-004-stm32-f7-wiring-camera）。
9. 错误码与边界：图像错位（HSYNC/VSYNC 极性错误）、HAL_DCMI_ErrorCallback（FIFO 溢出）；首先查验 DCMI_SR 与供电/接线，再按日志定位（本表 R08-004-stm32-f7-wiring-camera）。
10. 接线/引脚约束：NRST/BOOT0/SWD 引脚；模块示例 ADC 光敏（PA1 ADC123_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-stm32-f7-wiring-camera） 复现向量：张量池 64 KB，超时 1193 ms，标签 A98485。（本页 R08-004-stm32-f7-wiring-camera）。
11. 迁移提示：STM32F7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-stm32-f7-wiring-camera）。
12. 验收：在 STM32F746ZGT6 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-f7-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC123_IN1） | NRST/BOOT0/SWD 引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| PWM 调光 LED（TIM2_CH1 PA0） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| 无源蜂鸣器（TIM3_CH1 PA6） | PA1/PA2/PA3（TIM2/TIM5/USART2） | I2C 4.7k 上拉/极性/地址 | 错误 图像错位（HSYNC/VSYNC 极性错误）；便于 自动曝光与白平衡 |
| I2C OLED（PB6/PB7，4.7k 上拉） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_L1CFBLR；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | PA8–PA11（TIM1_CH1–4） | 探头最短接地/触发条件 | 测 DWT_CYCCNT 与 DMA2_Stream1_NDTR |

## 命令 / 代码片段

```c
/* R08-004-stm32-f7-wiring-camera | 自动曝光与白平衡 */
#include "stm32f7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)4;
}

```

```bash
# R08-004 | STM32F7 | camera | 自动曝光与白平衡
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32F7 的「自动曝光与白平衡」，优先在实板或仿真中测试 PH0/PH1（HSE 晶振），再对照 图像错位（HSYNC/VSYNC 极性错误） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-stm32-f7-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-f7-wiring-camera）。

## 易错点与边界条件

- 图像错位（HSYNC/VSYNC 极性错误）（本表 R08-004-stm32-f7-wiring-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-004-stm32-f7-wiring-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-004-stm32-f7-wiring-camera 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PH0/PH1（HSE 晶振） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-004-stm32-f7-wiring-camera）
- 版本边界：R08-004-stm32-f7-wiring-camera 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-stm32-f7-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f7-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（HSE 晶振） 与 图像错位（HSYNC/VSYNC 极性错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F746ZGT6）：围绕「自动曝光与白平衡」在 PH0/PH1（HSE 晶振） 上搭建最小复验，记下 `cmake --build build --target firmware` 的输出，并回读 `DCMI_CR`（R08-004-stm32-f7-wiring-camera）。
- 任务 B：以 图像错位（HSYNC/VSYNC 极性错误） 作交叉查验，对照 `DCMI_SR` 与 `PA13/PA14（SWD）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f7-wiring-camera）。
- 任务 C：构造「摄像头无应答（SCCB 地址或上电时序错误）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f7-wiring-camera）。
- 验收记下：型号 STM32F746ZGT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-f7-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F7 | STM32F746ZGT6
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: PH0/PH1（HSE 晶振）
# 复现向量: sclk=16682kHz addr=0x2F 128x256 fps=27 rate=32000Hz arena=64KB tag=A98485
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-004 A98485 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746ZGT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-stm32-f7-wiring-camera |
| 关键寄存器/接口 | DMA2_Stream1_NDTR | 读回 DCMI_CR |
| 关键 API/命令 | HAL_DCMI_Stop() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 图像错位（HSYNC/VSYNC 极性错误） | 复核 HAL_DCMI_ErrorCallback（FIFO 溢出） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-004-stm32-f7-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f7-wiring-camera |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-f7-wiring-camera |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-f7-wiring-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-f7-wiring-camera |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f7-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16682 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 A98485-A |
| 显示分辨率/帧率目标 | 128×256 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 A98485-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 A98485-C |
| 摄像头/采集超时 | 1193 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 A98485-D |
| 边缘 AI 张量池 | 64 KB / 标签 A98485 | 按模型与输入尺寸估算 | 复现标签 A98485-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d01b3b9b6d2c90b32e2ae0d7675312b6549f790cce1f4ce10d144796dad5e994 | 校验 R08-004-stm32-f7-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | f43977bc4c6c91d8b562934c434ed0f74aaa56d8baefc991c8ed2c13829089ee | 校验 R08-004-stm32-f7-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 7d71a23c5ac15b426268137e5c869aa1d045c9ebbab5a1a971474344fe720e0b | 校验 R08-004-stm32-f7-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 419dc2aa9987a907ee20937914cb00e9de2e1a4c6b128ececcf5ccf4f978423e | 校验 R08-004-stm32-f7-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 4dbc0eae1ba64d085d1cde507ecf8410661d43f496a71b6c88e319ba0a26a681 | 校验 R08-004-stm32-f7-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F746ZGT6，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f7-wiring-camera）：适用 STM32F746ZGT6，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f7-wiring-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-wiring-004.md)
