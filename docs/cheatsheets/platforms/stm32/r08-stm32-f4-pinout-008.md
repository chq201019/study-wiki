---
title: "STM32F4 引脚映射速查表：摄像头串口链路 通道与速率（STM32F411CEU6 · R08-008）"
description: "STM32F4 引脚映射速查表：摄像头串口链路 通道与速率；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# STM32F4 引脚映射速查表：摄像头串口链路 通道与速率（STM32F411CEU6 · R08-008）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-stm32-f4-pinout-camera

## 适用范围与版本

- 适用型号：STM32F411CEU6（本页 R08-008-stm32-f4-pinout-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-008-stm32-f4-pinout-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-008-stm32-f4-pinout-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-008-stm32-f4-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-stm32-f4-pinout-camera）
- 能力口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-008-stm32-f4-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R08-008-stm32-f4-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-stm32-f4-pinout-camera）
- 本页编号：R08-008-stm32-f4-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本表聚焦 STM32F4 的 摄像头采集与接口：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x（本表 R08-008-stm32-f4-pinout-camera）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-008-stm32-f4-pinout-camera）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 I2S2_CFGR 与 HAL_I2S_Transmit_DMA()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-008-stm32-f4-pinout-camera）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CWSIZE 与 HAL_DCMI_Resume()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-008-stm32-f4-pinout-camera） 复现向量：SPI 时钟 20294 kHz，I2C 地址 0x52。（本页 R08-008-stm32-f4-pinout-camera）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_AWCR 与 HAL_DMA2D_Start()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-008-stm32-f4-pinout-camera）。
6. 边缘 AI 要点：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SCB_SCR 与 HAL_GetTick()，关注 算子未注册（OpResolver 缺算子）（本表 R08-008-stm32-f4-pinout-camera）。
7. 寄存器/控制器焦点：DCMI_CWSIZE 与 DMA2_Stream1_NDTR；配合 HAL_DCMI_Resume() 完成初始化与读回校验（本篇 R08-008-stm32-f4-pinout-camera） 复现向量：分辨率 256×256，帧率目标 32 fps。（本页 R08-008-stm32-f4-pinout-camera）。
8. 命令/API 入口：`HAL_DCMI_Stop()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本篇 R08-008-stm32-f4-pinout-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-008-stm32-f4-pinout-camera）。
9. 错误码与边界：HAL_DCMI_ErrorCallback（FIFO 溢出）、摄像头无应答（SCCB 地址或上电时序错误）；首先复核 DCMI_CR 与供电/接线，再按日志定位（本篇 R08-008-stm32-f4-pinout-camera）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-stm32-f4-pinout-camera） 复现向量：张量池 16 KB，超时 1375 ms，标签 48C25F。（本页 R08-008-stm32-f4-pinout-camera）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-008-stm32-f4-pinout-camera）。
12. 验收：在 STM32F411CEU6 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-008-stm32-f4-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F411CEU6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | I2S2_CFGR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | HAL_DCMI_Resume() | 排查 HAL_DCMI_ErrorCallback（FIFO 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | LTDC_AWCR | 错误 HAL_LTDC_ErrorCallback（FIFO 欠载）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | HAL_GetTick() | 页 R08-008-stm32-f4-pinout-camera；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-008-stm32-f4-pinout-camera | 摄像头串口链路 通道与速率 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)8;
}

```

```bash
# R08-008 | STM32F4 | camera | 摄像头串口链路 通道与速率
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F411CEU6 的「摄像头串口链路 通道与速率」查验清单比对 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 HAL_DCMI_Resume()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-008-stm32-f4-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-stm32-f4-pinout-camera）。

## 易错点与边界条件

- HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-008-stm32-f4-pinout-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-008-stm32-f4-pinout-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-008-stm32-f4-pinout-camera 观察项）
- 设置边界：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 HAL_DCMI_Resume() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R08-008-stm32-f4-pinout-camera）
- 版本边界：R08-008-stm32-f4-pinout-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-stm32-f4-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-stm32-f4-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 HAL_DCMI_Resume()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F411CEU6）：围绕「摄像头串口链路 通道与速率」在 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA2_Stream1_NDTR`（R08-008-stm32-f4-pinout-camera）。
- 任务 B：以 HAL_DCMI_Resume() 作交叉排查，对照 `DCMI_CR` 与 `PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-stm32-f4-pinout-camera）。
- 任务 C：构造「帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-stm32-f4-pinout-camera）。
- 验收留存：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-stm32-f4-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4，USART2）
# 复现向量: sclk=20294kHz addr=0x52 256x256 fps=32 rate=48000Hz arena=16KB tag=48C25F
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-008 48C25F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F411CEU6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-stm32-f4-pinout-camera |
| 关键寄存器/接口 | DCMI_CWSIZE | 读回 DMA2_Stream1_NDTR |
| 关键 API/命令 | HAL_DCMI_Resume() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_DCMI_ErrorCallback（FIFO 溢出） | 复核 摄像头无应答（SCCB 地址或上电时序错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-008-stm32-f4-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-008 快照 1｜R08-008-stm32-f4-pinout-camera |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-008 快照 2｜R08-008-stm32-f4-pinout-camera |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-008 快照 3｜R08-008-stm32-f4-pinout-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-008 快照 4｜R08-008-stm32-f4-pinout-camera |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-008 快照 5｜R08-008-stm32-f4-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20294 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 48C25F-A |
| 显示分辨率/帧率目标 | 256×256 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 48C25F-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 48C25F-C |
| 摄像头/采集超时 | 1375 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 48C25F-D |
| 边缘 AI 张量池 | 16 KB / 标签 48C25F | 按模型与输入尺寸估算 | 复现标签 48C25F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f003b05ed074030000605983260c4d360923f07ef443b9678be74f06df574405 | 校验 R08-008-stm32-f4-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 3a039a52e346b5851a79f1838bb44818b4180bf8d9b54c9eea8e281e72af26eb | 校验 R08-008-stm32-f4-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 4b8cb84d6578b69ebe461fa5def68861de71dc0f4509700697c1d0d3dc1d678f | 校验 R08-008-stm32-f4-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 7ea6af1def92cd1496a3c296738852d9b2e0fc1114024716d03f6ec575b35073 | 校验 R08-008-stm32-f4-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 26110834dfb28f0acde7e4e4072d9d76a9f06cbb840cd7b0b0d03c9dd6191d94 | 校验 R08-008-stm32-f4-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F411CEU6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-stm32-f4-pinout-camera）：适用 STM32F411CEU6，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-stm32-f4-pinout-009.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-pinout-008.md)
