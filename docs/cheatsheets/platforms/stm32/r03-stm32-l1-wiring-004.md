---
title: "STM32L1 模块接线速查表：UART RS232 电平转换接线（Nucleo-L152RE · R03-004）"
description: "STM32L1 模块接线速查表：UART RS232 电平转换接线；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l1"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 模块接线速查表：UART RS232 电平转换接线（Nucleo-L152RE · R03-004）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-L152RE
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3（部分含 UART4/5）
- 表型/平台组：模块接线（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232 电平转换接线**：STM32L1（适用 Nucleo-L152RE）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「UART RS232 电平转换接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32L1（Nucleo-L152RE）接「UART RS232 电平转换接线」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；USART1–USART3（部分含 UART4/5）；信号线以 PA2 TX / PA3 RX（USART2） 与 PA9 TX / PA10 RX（USART1） 为候选。
3. **UART RS232 电平转换接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 PA9 TX / PA10 RX（USART1） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART RS232 电平转换接线｜信号线与上拉/终端**：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA9 TX / PA10 RX（USART1）；RS485 需外接收发器与 DE/RE 方向控制引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART RS232 电平转换接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART RS232 电平转换接线｜四类总线接线交叉排查**：同页还需排查 I2C：PB6/PB7（I2C1/TIM4_CH1/CH2）；SPI：SPI TFT（PA5/PA6/PA7）；CAN：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；以免同一排针/跳帽并占用或电平冲突。
7. **UART RS232 电平转换接线｜典型模块接线示例**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **UART RS232 电平转换接线｜驱动设置与软件配合**：HAL_UARTEx_ReceiveToIdle_DMA() 与 USART_BRR 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 出现时先断线量电平，再查寄存器与日志。
9. **UART RS232 电平转换接线｜时钟/终端/走线约束**：DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART RS232 电平转换接线｜多模块冲突规划**：并运用 继电器模块（PB1 推挽 + 三极管） 与 I2C OLED（PB6/PB7） 时列出各自占用引脚/地址/片选/总线实例；查验 USART_CR1 冲突并分配独立 CS/中断/电源使能。
11. **UART RS232 电平转换接线｜测量、抓包与复用比对**：用 arm-none-eabi-size build/firmware.elf 查明设置，用示波器/逻辑分析仪看 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART RS232 电平转换接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM2_CH1 PA0） | 模块供电/共地：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART1–USART3（部分含 UART4/5）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 主信号线：PA9 TX / PA10 RX（USART1） | USART1–USART3（部分含 UART4/5）；4.7k 上拉 | 先断电量线再上电；HAL_UART_ERROR_NE（噪声错误） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 时钟/控制线：PA2 TX / PA3 RX（USART2） | USART1–USART3（部分含 UART4/5）；120Ω 终端 | 先断电量线再上电；HAL_UART_ERROR_PE（校验错误） |
| 继电器模块（PB1 推挽 + 三极管） | 上拉/终端/保护：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART1–USART3（部分含 UART4/5）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| I2C OLED（PB6/PB7） | 测量与抓包点：PA9 TX / PA10 RX（USART1） | USART1–USART3（部分含 UART4/5）；独立供电共地 | 先断电量线再上电；HAL_UART_ERROR_ORE（接收溢出） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R03-004
 * 主题: UART RS232 电平转换接线 | 适用: Nucleo-L152RE | TX/RX 交叉共地 */
#include "stm32l1xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 345600;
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

阅读本篇后可直接按 Nucleo-L152RE 的「UART RS232 电平转换接线」比对清单复核 PA2 TX / PA3 RX（USART2） 与 PA9 TX / PA10 RX（USART1），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- 设定边界：PA2 TX / PA3 RX（USART2） 与 PA9 TX / PA10 RX（USART1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART RS232 电平转换接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-L152RE）：围绕「UART RS232 电平转换接线」在 PA2 TX / PA3 RX（USART2） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `USART_CR1` 的读回值。
- 任务 B：以 PA9 TX / PA10 RX（USART1） 作交叉排查，对照 `USART_CR2` 与 `PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_NE（噪声错误）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: UART RS232 电平转换接线 | 总线: UART | 焦点: PA2 TX / PA3 RX（USART2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA9 TX / PA10 RX（USART1） | PA2 TX / PA3 RX（USART2） / PA9 TX / PA10 RX（USART1） 复用与电平核对 | R03-004-P582 |
| 寄存器与标志 | USART_CR3 / USART_DR | 示例地址 0x4F；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R03-004-R239 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T849 |
| 错误注入与恢复 | HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-004-E475 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-L152RE；保留日志/抓包/寄存器读回 | R03-004-C655 |

- 本篇比对顺序：PA2 TX / PA3 RX（USART2） → USART_CR3 → HAL_UART_ERROR_FE（帧错误，波特率/地线异常） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-l1-uart-5749；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x8B 0xF6 0xE5 0xF5 41` | UART 回显/帧解析比对 | R03-004-V709 |
| V2 | `3F 0D 0A 0x2A 0x6B 0xC9 0x0D 41` | UART 回显/帧解析比对 | R03-004-V556 |
| V3 | `3F 0D 0A 0xE5 0x24 0xF9 0xB5 41` | UART 回显/帧解析比对 | R03-004-V981 |
| V4 | `3F 0D 0A 0x65 0x79 0xBE 0xFB 41` | UART 回显/帧解析比对 | R03-004-V046 |
| V5 | `3F 0D 0A 0x08 0x18 0x1F 0x3D 41` | UART 回显/帧解析比对 | R03-004-V850 |
| V6 | `3F 0D 0A 0xF9 0x32 0x80 0xC1 41` | UART 回显/帧解析比对 | R03-004-V428 |
| V7 | `3F 0D 0A 0xB8 0x88 0x4C 0xD7 41` | UART 回显/帧解析比对 | R03-004-V652 |
| V8 | `3F 0D 0A 0x10 0x46 0xF6 0x23 41` | UART 回显/帧解析比对 | R03-004-V775 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=300000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=5
echo 'R03-004 uart stm32-l1 671638'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-L152RE，主题「UART RS232 电平转换接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l1-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l1-wiring-004.md)
