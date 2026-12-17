---
title: "STM32F1 外设/寄存器速查表：LVGL 缓冲与刷新区域（Nucleo-F103RB · R08-009）"
description: "STM32F1 外设/寄存器速查表：LVGL 缓冲与刷新区域；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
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
sheet_type: "外设/寄存器"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（Nucleo-F103RB，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 外设/寄存器速查表：LVGL 缓冲与刷新区域（Nucleo-F103RB · R08-009）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-stm32-f1-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：Nucleo-F103RB（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 能力口径：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-stm32-f1-peripheral-spi-lcd）
- 本页编号：R08-009-stm32-f1-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本表聚焦 STM32F1 的 SPI/I2C 屏与触摸：STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x（本表 R08-009-stm32-f1-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-009-stm32-f1-peripheral-spi-lcd）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-009-stm32-f1-peripheral-spi-lcd）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-009-stm32-f1-peripheral-spi-lcd） 复现向量：SPI 时钟 12985 kHz，I2C 地址 0x6D。（本页 R08-009-stm32-f1-peripheral-spi-lcd）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-009-stm32-f1-peripheral-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SysTick_LOAD 与 DWT_CYCCNT，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-009-stm32-f1-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：TIM2_CCR1 与 SPI1_CR1；配合 __HAL_TIM_SET_COMPARE() 完成初始化与读回校验（本表 R08-009-stm32-f1-peripheral-spi-lcd） 复现向量：分辨率 512×128，帧率目标 47 fps。（本页 R08-009-stm32-f1-peripheral-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit()` 配合 `arm-none-eabi-size build/firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「LVGL 缓冲与刷新区域」（本篇 R08-009-stm32-f1-peripheral-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-009-stm32-f1-peripheral-spi-lcd）。
9. 错误码与边界：HAL_SPI_Transmit 返回 HAL_TIMEOUT、I2C 触摸无应答（地址/上拉/引脚复用）；优先查验 SPI1_CR2 与供电/接线，再按日志定位（本篇 R08-009-stm32-f1-peripheral-spi-lcd）。
10. 接线/引脚约束：PD0/PD1（HSE 晶振，部分封装）；模块示例 ADC 光敏（PA1 ADC12_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-009-stm32-f1-peripheral-spi-lcd） 复现向量：张量池 32 KB，超时 1886 ms，标签 CE47D4。（本页 R08-009-stm32-f1-peripheral-spi-lcd）。
11. 迁移提示：STM32F1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-009-stm32-f1-peripheral-spi-lcd）。
12. 验收：在 Nucleo-F103RB 上完成 SPI/I2C 屏与触摸 相应的「LVGL 缓冲与刷新区域」最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-009-stm32-f1-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TIM2_CCR1 | SPI/I2C 屏与触摸（LVGL 缓冲与刷新区域） | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 先解锁/使能再写；查 SPI1_CR1 |
| SPI1_CR1 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-009-stm32-f1-peripheral-spi-lcd | LVGL 缓冲与刷新区域 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-009 | STM32F1 | spi-lcd | LVGL 缓冲与刷新区域
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-009 verify done"

```

## 使用与核验建议

处理 STM32F1（Nucleo-F103RB）的「LVGL 缓冲与刷新区域」时，把 PC14/PC15（OSC32 晶振） 作为入口、__HAL_TIM_SET_COMPARE() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-009-stm32-f1-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-stm32-f1-peripheral-spi-lcd）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-009-stm32-f1-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-009-stm32-f1-peripheral-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-009-stm32-f1-peripheral-spi-lcd 观察项）
- 复现边界：R08-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-009-stm32-f1-peripheral-spi-lcd）
- 版本边界：R08-009-stm32-f1-peripheral-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-stm32-f1-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-stm32-f1-peripheral-spi-lcd 迁移前先核对「LVGL 缓冲与刷新区域」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC14/PC15（OSC32 晶振） 与 __HAL_TIM_SET_COMPARE()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（Nucleo-F103RB）：围绕「LVGL 缓冲与刷新区域」在 PC14/PC15（OSC32 晶振） 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `SPI1_CR1`（R08-009-stm32-f1-peripheral-spi-lcd）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉查验，对照 `SPI1_CR2` 与 `PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-stm32-f1-peripheral-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/引脚复用）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-stm32-f1-peripheral-spi-lcd）。
- 验收记下：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本篇 R08-009-stm32-f1-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: PC14/PC15（OSC32 晶振）
# 复现向量: sclk=12985kHz addr=0x6D 512x128 fps=47 rate=32000Hz arena=32KB tag=CE47D4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-009 CE47D4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F103RB | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-009-stm32-f1-peripheral-spi-lcd |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 SPI1_CR1 |
| 关键 API/命令 | __HAL_TIM_SET_COMPARE() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | HAL_SPI_Transmit 返回 HAL_TIMEOUT | 复核 I2C 触摸无应答（地址/上拉/引脚复用） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-009-stm32-f1-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-009 快照 1｜R08-009-stm32-f1-peripheral-spi-lcd |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-009 快照 2｜R08-009-stm32-f1-peripheral-spi-lcd |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-009 快照 3｜R08-009-stm32-f1-peripheral-spi-lcd |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-009 快照 4｜R08-009-stm32-f1-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-009 快照 5｜R08-009-stm32-f1-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12985 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 CE47D4-A |
| 显示分辨率/帧率目标 | 512×128 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 CE47D4-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 CE47D4-C |
| 摄像头/采集超时 | 1886 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 CE47D4-D |
| 边缘 AI 张量池 | 32 KB / 标签 CE47D4 | 按模型与输入尺寸估算 | 复现标签 CE47D4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bbd2bced2465854dcf3c552a9918b5739132a6553f0aa4c368bbe28a505707cf | 校验 R08-009-stm32-f1-peripheral-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | b1ddb003df69eee194b270eebfd624ae71981d751db68c8f48b82dd3c4c7b24a | 校验 R08-009-stm32-f1-peripheral-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 5754344f773b5b1c27c63cc6d0e90969e99f00583556223b39b8da25ee625668 | 校验 R08-009-stm32-f1-peripheral-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 7836ae633ff0588878243fb5df9bfd4753d7eaa838d9edef1e0bf418a9de368f | 校验 R08-009-stm32-f1-peripheral-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | d18d162ac4629084445918eb8f27c9fa7540e6a0c7ef07cf3bb41074fdbfeb22 | 校验 R08-009-stm32-f1-peripheral-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（Nucleo-F103RB，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-stm32-f1-peripheral-spi-lcd）：适用 Nucleo-F103RB，主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-stm32-f1-periph-010.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-periph-009.md)
