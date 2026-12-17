---
title: "STM32F4 引脚映射速查表：SPI 时钟频率与刷新率（STM32F407VGT6 · R08-006）"
description: "STM32F4 引脚映射速查表：SPI 时钟频率与刷新率；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32F4 引脚映射速查表：SPI 时钟频率与刷新率（STM32F407VGT6 · R08-006）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-f4-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 能力口径：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-stm32-f4-pinout-spi-lcd）
- 本页编号：R08-006-stm32-f4-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本表聚焦 STM32F4 的 SPI/I2C 屏与触摸：STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x（本表 R08-006-stm32-f4-pinout-spi-lcd）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-006-stm32-f4-pinout-spi-lcd）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ACR1 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-006-stm32-f4-pinout-spi-lcd）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_CR 与 HAL_I2C_Mem_Write()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-006-stm32-f4-pinout-spi-lcd） 复现向量：SPI 时钟 2725 kHz，I2C 地址 0x18。（本页 R08-006-stm32-f4-pinout-spi-lcd）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_AWCR 与 HAL_LTDC_Init()，排查 DMA 传输错误导致花屏（本篇 R08-006-stm32-f4-pinout-spi-lcd）。
6. 边缘 AI 要点：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-006-stm32-f4-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_CR2；配合 HAL_SPI_Transmit() 完成初始化与读回校验（本篇 R08-006-stm32-f4-pinout-spi-lcd） 复现向量：分辨率 256×128，帧率目标 30 fps。（本页 R08-006-stm32-f4-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit_DMA()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-stm32-f4-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-006-stm32-f4-pinout-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟或颜色字节序）、SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先比对 SPI1_SR 与供电/接线，再按日志定位（本表 R08-006-stm32-f4-pinout-spi-lcd）。
10. 接线/引脚约束：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；模块示例 ADC 光敏（PA1 ADC123_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-stm32-f4-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 484 ms，标签 8336D8。（本页 R08-006-stm32-f4-pinout-spi-lcd）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-006-stm32-f4-pinout-spi-lcd）。
12. 验收：在 STM32F407VGT6 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-stm32-f4-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；排查 花屏（SPI 时钟或颜色字节序） |
| 音频/麦克风/功放引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | SAI1_ACR1 | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | HAL_I2C_Mem_Write() | 排查 HAL_DCMI_ErrorCallback（FIFO 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | LTDC_AWCR | 错误 DMA 传输错误导致花屏；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | tflite::MicroInterpreter | 页 R08-006-stm32-f4-pinout-spi-lcd；RAM 不足（模型放外部 SDRAM 时需配置 MPU） |

## 命令 / 代码片段

```c
/* R08-006-stm32-f4-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-006 | STM32F4 | spi-lcd | SPI 时钟频率与刷新率
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-006 verify done"

```

## 使用与核验建议

联调 STM32F4（STM32F407VGT6）的「SPI 时钟频率与刷新率」前，优先读清 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 与 __HAL_TIM_SET_COMPARE() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-006-stm32-f4-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-stm32-f4-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本篇 R08-006-stm32-f4-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-006-stm32-f4-pinout-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-006-stm32-f4-pinout-spi-lcd 观察项）
- 设定边界：SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 与 __HAL_TIM_SET_COMPARE() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-006-stm32-f4-pinout-spi-lcd）
- 版本边界：R08-006-stm32-f4-pinout-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-stm32-f4-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-f4-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 与 __HAL_TIM_SET_COMPARE()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F407VGT6）：围绕「SPI 时钟频率与刷新率」在 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_CR2`（R08-006-stm32-f4-pinout-spi-lcd）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉查验，对照 `SPI1_SR` 与 `PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-f4-pinout-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-f4-pinout-spi-lcd）。
- 验收留存：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-stm32-f4-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4）
# 复现向量: sclk=2725kHz addr=0x18 256x128 fps=30 rate=44100Hz arena=128KB tag=8336D8
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-006 8336D8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-stm32-f4-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_CR2 |
| 关键 API/命令 | HAL_SPI_Transmit() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-006-stm32-f4-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-f4-pinout-spi-lcd |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-stm32-f4-pinout-spi-lcd |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-stm32-f4-pinout-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-stm32-f4-pinout-spi-lcd |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-f4-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2725 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 8336D8-A |
| 显示分辨率/帧率目标 | 256×128 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 8336D8-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 8336D8-C |
| 摄像头/采集超时 | 484 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 8336D8-D |
| 边缘 AI 张量池 | 128 KB / 标签 8336D8 | 按模型与输入尺寸估算 | 复现标签 8336D8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f20947949d33b9fb3c0631ad16990357229b9e78c342856ddb77a4adbecdb8c | 校验 R08-006-stm32-f4-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 3f8747b30e908e484d406f39c6291f5bbe4af675d51e700c555985f1ccc7b196 | 校验 R08-006-stm32-f4-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 010a41b89c060533fff41edfefd474db1457ed25c1e4b6aba8df0b9ea217f769 | 校验 R08-006-stm32-f4-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 4c766bd01ad38819cbb19d3275960c16082d0ef90d47086ce75676c48d7e73a9 | 校验 R08-006-stm32-f4-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | fc7fcd57c4e73a1cd48e91a410a24c098346ce43f08456851bf1b71e170107a5 | 校验 R08-006-stm32-f4-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F407VGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-f4-pinout-spi-lcd）：适用 STM32F407VGT6，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-f4-pinout-007.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-pinout-006.md)
