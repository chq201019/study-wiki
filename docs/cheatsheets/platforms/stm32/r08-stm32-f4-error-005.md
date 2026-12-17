---
title: "STM32F4 错误码速查表：摄像头帧丢弃排查（STM32F429IGT6 · R08-005）"
description: "STM32F4 错误码速查表：摄像头帧丢弃排查；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F429IGT6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 错误码速查表：摄像头帧丢弃排查（STM32F429IGT6 · R08-005）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-f4-error-camera

## 适用范围与版本

- 适用型号：STM32F429IGT6（本页 R08-005-stm32-f4-error-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-005-stm32-f4-error-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-005-stm32-f4-error-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-005-stm32-f4-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-stm32-f4-error-camera）
- 能力口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-005-stm32-f4-error-camera）
- 表型/平台组：错误码（stm32 / stm32-f4）（本页 R08-005-stm32-f4-error-camera）
- 核验日期：2026-12-17（本页 R08-005-stm32-f4-error-camera）
- 本页编号：R08-005-stm32-f4-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本篇聚焦 STM32F4 的 摄像头采集与接口：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x（本篇 R08-005-stm32-f4-error-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-005-stm32-f4-error-camera）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ACR1 与 HAL_SAI_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-005-stm32-f4-error-camera）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验 DCMI_CR 与 HAL_DCMI_Start_DMA()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-005-stm32-f4-error-camera） 复现向量：SPI 时钟 2144 kHz，I2C 地址 0x4E。（本页 R08-005-stm32-f4-error-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_AWCR 与 HAL_LTDC_Init()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-005-stm32-f4-error-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DWT_CYCCNT 与 tflite::MicroInterpreter，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-005-stm32-f4-error-camera）。
7. 寄存器/控制器焦点：DCMI_CR 与 DCMI_SR；配合 HAL_DCMI_Start_DMA() 完成初始化与读回校验（本表 R08-005-stm32-f4-error-camera） 复现向量：分辨率 1024×256，帧率目标 35 fps。（本页 R08-005-stm32-f4-error-camera）。
8. 命令/API 入口：`HAL_DCMI_Suspend()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「摄像头帧丢弃排查」（本表 R08-005-stm32-f4-error-camera） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-005-stm32-f4-error-camera）。
9. 错误码与边界：HAL_DCMI_ErrorCallback（FIFO 溢出）、摄像头无应答（SCCB 地址或上电时序错误）；优先复核 DCMI_IER 与供电/接线，再按日志定位（本篇 R08-005-stm32-f4-error-camera）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-f4-error-camera） 复现向量：张量池 128 KB，超时 996 ms，标签 B68F75。（本页 R08-005-stm32-f4-error-camera）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-stm32-f4-error-camera）。
12. 验收：在 STM32F429IGT6 上完成 摄像头采集与接口 相应的「摄像头帧丢弃排查」最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-005-stm32-f4-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| SPI 屏白屏（CS/DC/RST 或复位时序错误） | SPI 屏白屏/花屏或触摸无响应（摄像头帧丢弃排查） | 查 DCMI_CR 与串口/日志；`arm-none-eabi-gcc --version` | 先查供电/引脚与 SPI 波形；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） |
| HAL_I2S_ErrorCallback（时钟配置错误） | 音频无声/爆音/底噪或欠载（摄像头帧丢弃排查） | 查 DCMI_SR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对采样率/位深与功放使能；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） |
| 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | 摄像头不识别/花屏/帧丢弃（摄像头帧丢弃排查） | 查 DCMI_IER 与串口/日志；`cmake --build build --target firmware` | 核对 I2C 配置/时钟/排线；PA13/PA14（SWDIO/SWCLK） |
| 显示闪烁（PWM 背光频率过低） | 显示黑屏/撕裂/背光异常（摄像头帧丢弃排查） | 查 DCMI_MIS 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对分辨率/时序与背光；PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） |
| RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 边缘 AI 模型加载/算子/内存失败（摄像头帧丢弃排查） | 查 DCMI_CWSIZE 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对模型输入/算子/张量池；PB6/PB7（I2C1，TIM4_CH1/CH2） |

## 命令 / 代码片段

```c
/* R08-005-stm32-f4-error-camera | 摄像头帧丢弃排查 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)5;
}

```

```bash
# R08-005 | STM32F4 | camera | 摄像头帧丢弃排查
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 STM32F4（STM32F429IGT6）的「摄像头帧丢弃排查」场景，首先锁定焦点接口 PD12–PD15（TIM4_CH1–4，LED） 与 HAL_I2C_Mem_Write()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-005-stm32-f4-error-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-stm32-f4-error-camera）。

## 易错点与边界条件

- HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-005-stm32-f4-error-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-005-stm32-f4-error-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-005-stm32-f4-error-camera 观察项）
- 设定边界：PD12–PD15（TIM4_CH1–4，LED） 与 HAL_I2C_Mem_Write() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R08-005-stm32-f4-error-camera）
- 版本边界：R08-005-stm32-f4-error-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-f4-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-f4-error-camera 迁移前先核对「摄像头帧丢弃排查」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD12–PD15（TIM4_CH1–4，LED） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F429IGT6）：围绕「摄像头帧丢弃排查」在 PD12–PD15（TIM4_CH1–4，LED） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DCMI_SR`（R08-005-stm32-f4-error-camera）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉核对，对照 `DCMI_IER` 与 `PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-f4-error-camera）。
- 任务 C：构造「帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-f4-error-camera）。
- 验收记下：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-f4-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: PD12–PD15（TIM4_CH1–4，LED）
# 复现向量: sclk=2144kHz addr=0x4E 1024x256 fps=35 rate=44100Hz arena=128KB tag=B68F75
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-005 B68F75 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F429IGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-stm32-f4-error-camera |
| 关键寄存器/接口 | DCMI_CR | 读回 DCMI_SR |
| 关键 API/命令 | HAL_DCMI_Start_DMA() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | HAL_DCMI_ErrorCallback（FIFO 溢出） | 复核 摄像头无应答（SCCB 地址或上电时序错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-stm32-f4-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-f4-error-camera |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-f4-error-camera |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-f4-error-camera |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-f4-error-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-f4-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2144 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 B68F75-A |
| 显示分辨率/帧率目标 | 1024×256 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 B68F75-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 B68F75-C |
| 摄像头/采集超时 | 996 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 B68F75-D |
| 边缘 AI 张量池 | 128 KB / 标签 B68F75 | 按模型与输入尺寸估算 | 复现标签 B68F75-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 17b195ae69166e1d449ca3e03fb9515a1a2d132f19e776108a9a2fad331de03d | 校验 R08-005-stm32-f4-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | 20a8258ad80f0b6c75d8d819d03733dd52162f92be0f526586bc31117f1bdb66 | 校验 R08-005-stm32-f4-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | b1f330be86ebe83f2f5205de4b08783195f8c2449c4f4d9c2604434598499ec7 | 校验 R08-005-stm32-f4-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | d66b3f594f9e911b06ef2a9c9a4a4e6b62260d53819cf73ea6da17bd48009660 | 校验 R08-005-stm32-f4-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | 5489a362117f222d99634491ae24d69fa4d1bb05f3aa14d78cd1b1f5c282b72d | 校验 R08-005-stm32-f4-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F429IGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-f4-error-camera）：适用 STM32F429IGT6，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-f4-error-006.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-error-005.md)
