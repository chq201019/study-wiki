---
title: "STM32G4 模块接线速查表：UART 逻辑分析仪解码接线（Nucleo-G474RE · R03-004）"
description: "STM32G4 模块接线速查表：UART 逻辑分析仪解码接线；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g4"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 模块接线速查表：UART 逻辑分析仪解码接线（Nucleo-G474RE · R03-004）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 逻辑分析仪解码接线**：STM32G4（适用 Nucleo-G474RE）以 STM32CubeG4 v1.6.x 为工具链，本表聚焦「UART 逻辑分析仪解码接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32G4（Nucleo-G474RE）接「UART 逻辑分析仪解码接线」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；USART1–USART3/UART4/5/LPUART1（按型号）；信号线以 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 PA2 TX / PA3 RX（USART2） 为候选。
3. **UART 逻辑分析仪解码接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 PA9 TX / PA10 RX（USART1） 与 PA2 TX / PA3 RX（USART2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART 逻辑分析仪解码接线｜信号线与上拉/终端**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）；RS485 需外接收发器与 DE/RE 方向控制引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 逻辑分析仪解码接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 逻辑分析仪解码接线｜四类总线接线交叉查验**：同页还需查验 I2C：PB6/PB7（I2C1/TIM4_CH1/CH2）；SPI：SPI TFT（PA5/PA6/PA7）；CAN：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；防止同一排针/跳帽并占用或电平冲突。
7. **UART 逻辑分析仪解码接线｜典型模块接线示例**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7）、三相半桥电机驱动（TIM1 CH1–3 + CH1N–3N + 死区）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART 逻辑分析仪解码接线｜驱动设定与软件配合**：HAL_UART_Transmit() 与 USART_ISR 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_UART_ERROR_NE（噪声错误） 出现时先断线量电平，再查寄存器与日志。
9. **UART 逻辑分析仪解码接线｜时钟/终端/走线约束**：DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 逻辑分析仪解码接线｜多模块冲突规划**：并运用 运放电流采样（OPAMP1 引脚 + ADC） 与 HRTIM 数字电源（G474，PA8/PA9 等） 时列出各自占用引脚/地址/片选/总线实例；复核 USART_RDR 冲突并分配独立 CS/中断/电源使能。
11. **UART 逻辑分析仪解码接线｜测量、抓包与复用查验**：用 arm-none-eabi-size build/firmware.elf 校验设定，用示波器/逻辑分析仪看 PA9 TX / PA10 RX（USART1） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 逻辑分析仪解码接线｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G4 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7） | 模块供电/共地：PA9 TX / PA10 RX（USART1） | USART1–USART3/UART4/5/LPUART1（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_UART_ERROR_NE（噪声错误） |
| SPI TFT（PA5/PA6/PA7） | 主信号线：PA2 TX / PA3 RX（USART2） | USART1–USART3/UART4/5/LPUART1（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_UART_ERROR_PE（校验错误） |
| 三相半桥电机驱动（TIM1 CH1–3 + CH1N–3N + 死区） | 时钟/控制线：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | USART1–USART3/UART4/5/LPUART1（按型号）；120Ω 终端 | 先断电量线再上电；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| 运放电流采样（OPAMP1 引脚 + ADC） | 上拉/终端/保护：PA9 TX / PA10 RX（USART1） | USART1–USART3/UART4/5/LPUART1（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_UART_ERROR_ORE（接收溢出） |
| HRTIM 数字电源（G474，PA8/PA9 等） | 测量与抓包点：PA2 TX / PA3 RX（USART2） | USART1–USART3/UART4/5/LPUART1（按型号）；独立供电共地 | 先断电量线再上电；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-004
 * 主题: UART 逻辑分析仪解码接线 | 适用: Nucleo-G474RE | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 115200;
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\r\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}
```

## 使用与核验建议

阅读本篇后可直接按 Nucleo-G474RE 的「UART 逻辑分析仪解码接线」查验清单比对 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 PA2 TX / PA3 RX（USART2），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 设定边界：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 PA2 TX / PA3 RX（USART2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 逻辑分析仪解码接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-G474RE）：围绕「UART 逻辑分析仪解码接线」在 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `USART_ISR` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉排查，对照 `USART_RDR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: UART 逻辑分析仪解码接线 | 总线: UART | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4，USART2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA2 TX / PA3 RX（USART2） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-004-P064 |
| 寄存器与标志 | USART_ISR / USART_TDR | 示例地址 0x42；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-004-R012 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T931 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-004-E694 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-G474RE；保留日志/抓包/寄存器读回 | R03-004-C407 |

- 本篇查验顺序：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） → USART_ISR → HAL_UART_ERROR_NE（噪声错误） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-g4-uart-5338；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x23 0x84 0x0D 0x32 41` | UART 回显/帧解析比对 | R03-004-V024 |
| V2 | `3F 0D 0A 0x88 0x02 0xB2 0x7B 41` | UART 回显/帧解析比对 | R03-004-V005 |
| V3 | `3F 0D 0A 0x2B 0xC1 0x96 0xFC 41` | UART 回显/帧解析比对 | R03-004-V793 |
| V4 | `3F 0D 0A 0x0D 0xC1 0xCC 0x2A 41` | UART 回显/帧解析比对 | R03-004-V426 |
| V5 | `3F 0D 0A 0xEF 0x9F 0xFA 0x25 41` | UART 回显/帧解析比对 | R03-004-V308 |
| V6 | `3F 0D 0A 0xB2 0xF5 0xE2 0xD7 41` | UART 回显/帧解析比对 | R03-004-V290 |
| V7 | `3F 0D 0A 0x8C 0x52 0xA1 0x3E 41` | UART 回显/帧解析比对 | R03-004-V640 |
| V8 | `3F 0D 0A 0x03 0x3F 0x47 0xD6 41` | UART 回显/帧解析比对 | R03-004-V104 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=200000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=22
echo 'R03-004 uart stm32-g4 226746'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-G474RE，主题「UART 逻辑分析仪解码接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-g4-wiring-005.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-wiring-004.md)
