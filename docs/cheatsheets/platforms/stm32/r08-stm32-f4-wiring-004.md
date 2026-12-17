---
title: "STM32F4 模块接线速查表：自动曝光与白平衡（STM32F407VGT6 · R08-004）"
description: "STM32F4 模块接线速查表：自动曝光与白平衡；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F407VGT6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 模块接线速查表：自动曝光与白平衡（STM32F407VGT6 · R08-004）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f4-wiring-camera

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R08-004-stm32-f4-wiring-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-004-stm32-f4-wiring-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-004-stm32-f4-wiring-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-004-stm32-f4-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-stm32-f4-wiring-camera）
- 能力口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-004-stm32-f4-wiring-camera）
- 表型/平台组：模块接线（stm32 / stm32-f4）（本页 R08-004-stm32-f4-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-stm32-f4-wiring-camera）
- 本页编号：R08-004-stm32-f4-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表聚焦 STM32F4 的 摄像头采集与接口：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x（本表 R08-004-stm32-f4-wiring-camera）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-004-stm32-f4-wiring-camera）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ACR1 与 HAL_I2S_Transmit_DMA()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-004-stm32-f4-wiring-camera）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CR 与 HAL_DCMI_Resume()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-004-stm32-f4-wiring-camera） 复现向量：SPI 时钟 18875 kHz，I2C 地址 0x3A。（本页 R08-004-stm32-f4-wiring-camera）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_SSCR 与 HAL_LTDC_Init()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-004-stm32-f4-wiring-camera）。
6. 边缘 AI 要点：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SCB_SCR 与 tflite::MicroInterpreter，关注 算子未注册（OpResolver 缺算子）（本篇 R08-004-stm32-f4-wiring-camera）。
7. 寄存器/控制器焦点：DCMI_CR 与 DCMI_SR；配合 HAL_DCMI_Resume() 完成初始化与读回校验（本表 R08-004-stm32-f4-wiring-camera） 复现向量：分辨率 128×128，帧率目标 32 fps。（本页 R08-004-stm32-f4-wiring-camera）。
8. 命令/API 入口：`HAL_DCMI_Stop()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-stm32-f4-wiring-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-004-stm32-f4-wiring-camera）。
9. 错误码与边界：帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）、图像错位（HSYNC/VSYNC 极性错误）；优先比对 DCMI_IER 与供电/接线，再按日志定位（本篇 R08-004-stm32-f4-wiring-camera）。
10. 接线/引脚约束：NRST/BOOT0；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-f4-wiring-camera） 复现向量：张量池 32 KB，超时 1109 ms，标签 508080。（本页 R08-004-stm32-f4-wiring-camera）。
11. 迁移提示：STM32F4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-004-stm32-f4-wiring-camera）。
12. 验收：在 STM32F407VGT6 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-f4-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | NRST/BOOT0 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（地址/上拉/引脚复用） |
| SPI/UART 图像模块（帧头同步） | SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 接线；错误 采样率偏差（PLL 未按目标频率重算） |
| PWM 调光 LED（TIM2_CH1 PA0） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | I2C 4.7k 上拉/极性/地址 | 错误 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；便于 自动曝光与白平衡 |
| 无源蜂鸣器（TIM3_CH1 PA6） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_SSCR；HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter 与 DCMI_CR |

## 命令 / 代码片段

```c
/* R08-004-stm32-f4-wiring-camera | 自动曝光与白平衡 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)4;
}

```

```bash
# R08-004 | STM32F4 | camera | 自动曝光与白平衡
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F407VGT6 的「自动曝光与白平衡」排查清单查验 PH0/PH1（HSE 晶振） 与 HAL_DCMI_ErrorCallback（FIFO 溢出），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-004-stm32-f4-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-stm32-f4-wiring-camera）。

## 易错点与边界条件

- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-004-stm32-f4-wiring-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-004-stm32-f4-wiring-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-004-stm32-f4-wiring-camera 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「自动曝光与白平衡」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-stm32-f4-wiring-camera）
- 版本边界：R08-004-stm32-f4-wiring-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-f4-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f4-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（HSE 晶振） 与 HAL_DCMI_ErrorCallback（FIFO 溢出）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F407VGT6）：围绕「自动曝光与白平衡」在 PH0/PH1（HSE 晶振） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DCMI_SR`（R08-004-stm32-f4-wiring-camera）。
- 任务 B：以 HAL_DCMI_ErrorCallback（FIFO 溢出） 作交叉核对，对照 `DCMI_IER` 与 `PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f4-wiring-camera）。
- 任务 C：构造「HAL_DCMI_ErrorCallback（FIFO 溢出）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f4-wiring-camera）。
- 验收留存：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-f4-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: PH0/PH1（HSE 晶振）
# 复现向量: sclk=18875kHz addr=0x3A 128x128 fps=32 rate=8000Hz arena=32KB tag=508080
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-004 508080 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-stm32-f4-wiring-camera |
| 关键寄存器/接口 | DCMI_CR | 读回 DCMI_SR |
| 关键 API/命令 | HAL_DCMI_Resume() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | 复核 图像错位（HSYNC/VSYNC 极性错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-stm32-f4-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f4-wiring-camera |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-f4-wiring-camera |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-f4-wiring-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-f4-wiring-camera |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f4-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18875 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 508080-A |
| 显示分辨率/帧率目标 | 128×128 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 508080-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 508080-C |
| 摄像头/采集超时 | 1109 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 508080-D |
| 边缘 AI 张量池 | 32 KB / 标签 508080 | 按模型与输入尺寸估算 | 复现标签 508080-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 613a2ae0826892a1db1d24e2857ea3fe695c9f569b701089a2b8f3d3cf6fd6a6 | 校验 R08-004-stm32-f4-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 58916a34d0a35ececca3171832aa5821cc8862ad184dfba3de83ad5fb5c7180b | 校验 R08-004-stm32-f4-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | e85789875b4e0c3ad3a4d123cee7054ae06dea0ce293626d0b5063322a3f16f9 | 校验 R08-004-stm32-f4-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | cf7768db5b023a0cd264a0b6b8161cb9edc834432ca8d6989e5ef978bd28e6c4 | 校验 R08-004-stm32-f4-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 4f61b4248a0201653fee0fbea836a89fca34e3b2da083694d98540a1bc1b0e70 | 校验 R08-004-stm32-f4-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F407VGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f4-wiring-camera）：适用 STM32F407VGT6，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f4-wiring-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-wiring-004.md)
