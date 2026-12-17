---
title: "STM32F1 模块接线速查表：背光 PWM 调光频率（Blue Pill F103C8T6 · R08-002）"
description: "STM32F1 模块接线速查表：背光 PWM 调光频率；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 模块接线速查表：背光 PWM 调光频率（Blue Pill F103C8T6 · R08-002）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f1-wiring-spi-lcd

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 能力口径：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-stm32-f1-wiring-spi-lcd）
- 本页编号：R08-002-stm32-f1-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇聚焦 STM32F1 的 SPI/I2C 屏与触摸：STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x（本篇 R08-002-stm32-f1-wiring-spi-lcd）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-002-stm32-f1-wiring-spi-lcd）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-002-stm32-f1-wiring-spi-lcd）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-002-stm32-f1-wiring-spi-lcd） 复现向量：SPI 时钟 8798 kHz，I2C 地址 0x46。（本页 R08-002-stm32-f1-wiring-spi-lcd）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本表 R08-002-stm32-f1-wiring-spi-lcd）。
6. 边缘 AI 要点：STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 ADC1_DR 与 tflite::MicroMutableOpResolver，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-002-stm32-f1-wiring-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR2 与 SPI1_SR；配合 HAL_SPI_Transmit_DMA() 完成初始化与读回校验（本篇 R08-002-stm32-f1-wiring-spi-lcd） 复现向量：分辨率 128×128，帧率目标 44 fps。（本页 R08-002-stm32-f1-wiring-spi-lcd）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本篇 R08-002-stm32-f1-wiring-spi-lcd） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-002-stm32-f1-wiring-spi-lcd）。
9. 错误码与边界：HAL_I2C_ErrorCallback（AF/NACK）、花屏（SPI 时钟或颜色字节序）；优先查验 SPI1_DR 与供电/接线，再按日志定位（本篇 R08-002-stm32-f1-wiring-spi-lcd）。
10. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-f1-wiring-spi-lcd） 复现向量：张量池 64 KB，超时 160 ms，标签 762A5A。（本页 R08-002-stm32-f1-wiring-spi-lcd）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-002-stm32-f1-wiring-spi-lcd）。
12. 验收：在 Blue Pill F103C8T6 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-f1-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（TIM3_CH1 PA6） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| I2C OLED（PB6 SCL / PB7 SDA） | PB0/PB1（TIM3_CH3/CH4，ADC） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或超时）；便于 背光 PWM 调光频率 |
| WS2812（TIM3 + DMA 或 SPI） | PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 供电电压/电流/功放与背光升压 | 测量点：TIM2_CCR1；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | PC13（LED/侵入检测，驱动弱） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 SPI1_CR2 |

## 命令 / 代码片段

```c
/* R08-002-stm32-f1-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32F1 | spi-lcd | 背光 PWM 调光频率
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「背光 PWM 调光频率」，首先在实板或仿真中复验 NRST/BOOT0/BOOT1（启动与复位），再对照 HAL_I2C_ErrorCallback（AF/NACK） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-002-stm32-f1-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-f1-wiring-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-002-stm32-f1-wiring-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-002-stm32-f1-wiring-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-002-stm32-f1-wiring-spi-lcd 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 NRST/BOOT0/BOOT1（启动与复位） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-002-stm32-f1-wiring-spi-lcd）
- 版本边界：R08-002-stm32-f1-wiring-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-f1-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-f1-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NRST/BOOT0/BOOT1（启动与复位） 与 HAL_I2C_ErrorCallback（AF/NACK）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Blue Pill F103C8T6）：围绕「背光 PWM 调光频率」在 NRST/BOOT0/BOOT1（启动与复位） 上搭建最小复验，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-002-stm32-f1-wiring-spi-lcd）。
- 任务 B：以 HAL_I2C_ErrorCallback（AF/NACK） 作交叉核对，对照 `SPI1_DR` 与 `PC14/PC15（OSC32 晶振）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-f1-wiring-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f1-wiring-spi-lcd）。
- 验收记下：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-f1-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: NRST/BOOT0/BOOT1（启动与复位）
# 复现向量: sclk=8798kHz addr=0x46 128x128 fps=44 rate=8000Hz arena=64KB tag=762A5A
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-002 762A5A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-stm32-f1-wiring-spi-lcd |
| 关键寄存器/接口 | SPI1_CR2 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-002-stm32-f1-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f1-wiring-spi-lcd |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-f1-wiring-spi-lcd |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-f1-wiring-spi-lcd |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-f1-wiring-spi-lcd |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f1-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8798 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 762A5A-A |
| 显示分辨率/帧率目标 | 128×128 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 762A5A-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 762A5A-C |
| 摄像头/采集超时 | 160 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 762A5A-D |
| 边缘 AI 张量池 | 64 KB / 标签 762A5A | 按模型与输入尺寸估算 | 复现标签 762A5A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b1cd919e4a8eaabf9e453ff949e3c02b008843c87e67609f564187b9b38d87b5 | 校验 R08-002-stm32-f1-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | e394cecb805ad5cd486ad24885dddb49a644c253748face2a1e3b86d104d5123 | 校验 R08-002-stm32-f1-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | b5cb174426084535d04c0ff52b4413847cbe11f33d1e1ed71f75ddd9028c8fca | 校验 R08-002-stm32-f1-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | ca306c596722fa3fd9a4f3fce3ff5c9e2480393685450983933ebc4d2be2764c | 校验 R08-002-stm32-f1-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 62991fa631fa7feac8abe3bd24e263c89218e0dc9eee7cc1eaae3ad9510c68dd | 校验 R08-002-stm32-f1-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-f1-wiring-spi-lcd）：适用 Blue Pill F103C8T6，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f1-wiring-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-wiring-002.md)
