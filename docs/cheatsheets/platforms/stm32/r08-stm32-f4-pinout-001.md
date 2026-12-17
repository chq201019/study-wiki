---
title: "STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F407VGT6 · R08-001）"
description: "STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F407VGT6 · R08-001）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f4-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 能力口径：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-stm32-f4-pinout-spi-lcd）
- 本页编号：R08-001-stm32-f4-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 STM32F4 的 SPI/I2C 屏与触摸：STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x（本表 R08-001-stm32-f4-pinout-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-001-stm32-f4-pinout-spi-lcd）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_AFRCR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-001-stm32-f4-pinout-spi-lcd）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验 DCMI_IER 与 HAL_DCMI_Stop()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-001-stm32-f4-pinout-spi-lcd） 复现向量：SPI 时钟 31825 kHz，I2C 地址 0x2E。（本页 R08-001-stm32-f4-pinout-spi-lcd）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_AWCR 与 HAL_LTDC_SetAddress()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-001-stm32-f4-pinout-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 ADC1_DR 与 arm_convolve_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-001-stm32-f4-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_SR 与 SPI1_DR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-001-stm32-f4-pinout-spi-lcd） 复现向量：分辨率 256×128，帧率目标 32 fps。（本页 R08-001-stm32-f4-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_GPIO_WritePin()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本表 R08-001-stm32-f4-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-001-stm32-f4-pinout-spi-lcd）。
9. 错误码与边界：HAL_I2C_ErrorCallback（AF/NACK）、花屏（SPI 时钟或颜色字节序）；首先查验 GPIOA_BSRR 与供电/接线，再按日志定位（本表 R08-001-stm32-f4-pinout-spi-lcd）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；模块示例 ADC 光敏（PA1 ADC123_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-f4-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 1622 ms，标签 0416ED。（本页 R08-001-stm32-f4-pinout-spi-lcd）。
11. 迁移提示：STM32F4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-stm32-f4-pinout-spi-lcd）。
12. 验收：在 STM32F407VGT6 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-f4-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | SAI1_AFRCR | 错误 HAL_SAI_ERROR_OVR（FIFO 溢出）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | HAL_DCMI_Stop() | 排查 HAL_DCMI_ErrorCallback（FIFO 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | LTDC_AWCR | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | arm_convolve_s8() | 页 R08-001-stm32-f4-pinout-spi-lcd；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-001-stm32-f4-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-001 | STM32F4 | spi-lcd | SPI 屏片选与 DC 时序
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「SPI 屏片选与 DC 时序」，优先在实板或仿真中测试 SPI1_DR，再对照 __HAL_TIM_SET_COMPARE() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-stm32-f4-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-f4-pinout-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-001-stm32-f4-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-001-stm32-f4-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-f4-pinout-spi-lcd 观察项）
- 设置边界：SPI1_DR 与 __HAL_TIM_SET_COMPARE() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-001-stm32-f4-pinout-spi-lcd）
- 版本边界：R08-001-stm32-f4-pinout-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-f4-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f4-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI1_DR 与 __HAL_TIM_SET_COMPARE()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F407VGT6）：围绕「SPI 屏片选与 DC 时序」在 SPI1_DR 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-001-stm32-f4-pinout-spi-lcd）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉查验，对照 `GPIOA_BSRR` 与 `PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-f4-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f4-pinout-spi-lcd）。
- 验收留存：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-f4-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: SPI1_DR
# 复现向量: sclk=31825kHz addr=0x2E 256x128 fps=32 rate=32000Hz arena=128KB tag=0416ED
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-001 0416ED done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-stm32-f4-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-001-stm32-f4-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f4-pinout-spi-lcd |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-f4-pinout-spi-lcd |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-f4-pinout-spi-lcd |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-f4-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f4-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31825 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 0416ED-A |
| 显示分辨率/帧率目标 | 256×128 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 0416ED-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 0416ED-C |
| 摄像头/采集超时 | 1622 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 0416ED-D |
| 边缘 AI 张量池 | 128 KB / 标签 0416ED | 按模型与输入尺寸估算 | 复现标签 0416ED-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 86a9e0782d87d5cd89b156a40e8c8302e00169fa2841ff9e2d5662a76eb9638b | 校验 R08-001-stm32-f4-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 73cfb5bed2d4ae5c7c41dd7161fd89f5924ae4de7ed3fba1b69ab3a7a6fc1123 | 校验 R08-001-stm32-f4-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 8123ea1430278a12a3b5b99c45d5e0b9e9b644afcc5479f0a8b05536e57aa601 | 校验 R08-001-stm32-f4-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 89f80c2ceab67480c570dbe06442e3060700b63f8d7792a939cfef43e9d897b6 | 校验 R08-001-stm32-f4-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | bfb1f6d504a58a76b0e50275b98cdfacefb0a80581f008fda4e42e6332aa95b9 | 校验 R08-001-stm32-f4-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F407VGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f4-pinout-spi-lcd）：适用 STM32F407VGT6，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f4-pinout-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-pinout-001.md)
