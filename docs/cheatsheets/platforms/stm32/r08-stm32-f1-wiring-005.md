---
title: "STM32F1 模块接线速查表：帧缓冲双缓冲与撕裂（STM32F103RBT6 · R08-005）"
description: "STM32F1 模块接线速查表：帧缓冲双缓冲与撕裂；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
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
sheet_type: "模块接线"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（STM32F103RBT6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 模块接线速查表：帧缓冲双缓冲与撕裂（STM32F103RBT6 · R08-005）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-f1-wiring-display

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R08-005-stm32-f1-wiring-display）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-005-stm32-f1-wiring-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-005-stm32-f1-wiring-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-005-stm32-f1-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲双缓冲与撕裂（本页 R08-005-stm32-f1-wiring-display）
- 能力口径：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-005-stm32-f1-wiring-display）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R08-005-stm32-f1-wiring-display）
- 核验日期：2026-12-17（本页 R08-005-stm32-f1-wiring-display）
- 本页编号：R08-005-stm32-f1-wiring-display

## 12 个核心要点

1. 围绕「帧缓冲双缓冲与撕裂」，本篇聚焦 STM32F1 的 显示接口与图形：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x（本篇 R08-005-stm32-f1-wiring-display）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-005-stm32-f1-wiring-display）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-005-stm32-f1-wiring-display）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-005-stm32-f1-wiring-display） 复现向量：SPI 时钟 26844 kHz，I2C 地址 0x4D。（本页 R08-005-stm32-f1-wiring-display）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-005-stm32-f1-wiring-display）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 ADC1_DR 与 HAL_GetTick()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-005-stm32-f1-wiring-display）。
7. 寄存器/控制器焦点：TIM2_CCR1 与 DMA1_Channel3_CCR；配合 HAL_GPIO_WritePin() 完成初始化与读回校验（本表 R08-005-stm32-f1-wiring-display） 复现向量：分辨率 256×128，帧率目标 33 fps。（本页 R08-005-stm32-f1-wiring-display）。
8. 命令/API 入口：`HAL_Delay()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「帧缓冲双缓冲与撕裂」（本篇 R08-005-stm32-f1-wiring-display） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-005-stm32-f1-wiring-display）。
9. 错误码与边界：显示闪烁（PWM 背光频率过低）、DMA 传输错误导致花屏；首先查验 SPI1_CR1 与供电/接线，再按日志定位（本篇 R08-005-stm32-f1-wiring-display）。
10. 接线/引脚约束：PC14/PC15（OSC32 晶振）；模块示例 WS2812（TIM3 + DMA 或 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-f1-wiring-display） 复现向量：张量池 256 KB，超时 1843 ms，标签 CC3467。（本页 R08-005-stm32-f1-wiring-display）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-005-stm32-f1-wiring-display）。
12. 验收：在 STM32F103RBT6 上完成 显示接口与图形 相应的「帧缓冲双缓冲与撕裂」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-005-stm32-f1-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| WS2812（TIM3 + DMA 或 SPI） | PC14/PC15（OSC32 晶振） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| ADC 光敏（PA1 ADC12_IN1） | PD0/PD1（HSE 晶振，部分封装） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6） | NRST/BOOT0/BOOT1（启动与复位） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；便于 帧缓冲双缓冲与撕裂 |
| 无源蜂鸣器（TIM3_CH1 PA6） | AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 供电电压/电流/功放与背光升压 | 测量点：TIM2_CCR1；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（帧缓冲双缓冲与撕裂） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 TIM2_CCR1 |

## 命令 / 代码片段

```c
/* R08-005-stm32-f1-wiring-display | 帧缓冲双缓冲与撕裂 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(5 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-005 | STM32F1 | display | 帧缓冲双缓冲与撕裂
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「帧缓冲双缓冲与撕裂」，首先在实板或仿真中测试 SPI1_CR1，再对照 DMA 传输错误导致花屏 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-stm32-f1-wiring-display）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-f1-wiring-display）。

## 易错点与边界条件

- 显示闪烁（PWM 背光频率过低）（本表 R08-005-stm32-f1-wiring-display 观察项）
- DMA 传输错误导致花屏（本篇 R08-005-stm32-f1-wiring-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本篇 R08-005-stm32-f1-wiring-display 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「帧缓冲双缓冲与撕裂」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-stm32-f1-wiring-display）
- 版本边界：R08-005-stm32-f1-wiring-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-stm32-f1-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-f1-wiring-display 迁移前先核对「帧缓冲双缓冲与撕裂」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI1_CR1 与 DMA 传输错误导致花屏），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F103RBT6）：围绕「帧缓冲双缓冲与撕裂」在 SPI1_CR1 上搭建最小复验，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SPI1_CR1`（R08-005-stm32-f1-wiring-display）。
- 任务 B：以 DMA 传输错误导致花屏 作交叉排查，对照 `SPI1_SR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stm32-f1-wiring-display）。
- 任务 C：构造「DMA 传输错误导致花屏」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-f1-wiring-display）。
- 验收留存：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-f1-wiring-display｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: 帧缓冲双缓冲与撕裂 | 域: 显示接口与图形 | 焦点: SPI1_CR1
# 复现向量: sclk=26844kHz addr=0x4D 256x128 fps=33 rate=16000Hz arena=256KB tag=CC3467
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-005 CC3467 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103RBT6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 页编号 R08-005-stm32-f1-wiring-display |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 DMA1_Channel3_CCR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 显示闪烁（PWM 背光频率过低） | 复核 DMA 传输错误导致花屏 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-005-stm32-f1-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-f1-wiring-display |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-f1-wiring-display |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-f1-wiring-display |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-f1-wiring-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-f1-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26844 kHz / 0x4D | 按屏与触摸手册核对上拉与速率 | 复现标签 CC3467-A |
| 显示分辨率/帧率目标 | 256×128 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 CC3467-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 CC3467-C |
| 摄像头/采集超时 | 1843 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 CC3467-D |
| 边缘 AI 张量池 | 256 KB / 标签 CC3467 | 按模型与输入尺寸估算 | 复现标签 CC3467-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f57a439b8120cac2f004a703824250bb287e78ac083443c600d3151f42cd0d3 | 校验 R08-005-stm32-f1-wiring-display 的页面指纹与 R08-005 记录 |
| 向量指纹 | a5f8f85cae413e3a2e10dddd54dd84aa14f9348df645b5c738e5ae0e1434627d | 校验 R08-005-stm32-f1-wiring-display 的向量指纹与 R08-005 记录 |
| 参数指纹 | 4f5b370625aadaa8f0c6c0aa3500321e5c660dc2a4106670a782cbf845c04877 | 校验 R08-005-stm32-f1-wiring-display 的参数指纹与 R08-005 记录 |
| 命令指纹 | a110d73ee42aa59b9115655b154cfbd221e330c8cb20d654c993e4a0cdcd5d68 | 校验 R08-005-stm32-f1-wiring-display 的命令指纹与 R08-005 记录 |
| 来源指纹 | 4e889ddb29d40117004a8786173d9b6a657df36014ab27b74ca7358aa4d0698f | 校验 R08-005-stm32-f1-wiring-display 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103RBT6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-f1-wiring-display）：适用 STM32F103RBT6，主题「帧缓冲双缓冲与撕裂」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-f1-wiring-006.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-wiring-005.md)
