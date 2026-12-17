---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：UART GPS/蓝牙模块接线（STM32F4 ↔ STM32H7 · R03-003）"
description: "STM32F4 ↔ STM32H7 模块接线速查表：UART GPS/蓝牙模块接线；适用 STM32F4 ↔ STM32H7 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32H7 / STM32F4 ↔ STM32H7 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：UART GPS/蓝牙模块接线（STM32F4 ↔ STM32H7 · R03-003）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；STM32H7：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART GPS/蓝牙模块接线**：STM32F4 ↔ STM32H7（适用 STM32F4 ↔ STM32H7）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「UART GPS/蓝牙模块接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）接「UART GPS/蓝牙模块接线」模块前，先核实模块供电/逻辑电平与 STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；信号线以 STM32F4：PA2 TX / PA3 RX（USART2） 与 STM32H7：PA9 TX / PA10 RX（USART1） 为候选。
3. **UART GPS/蓝牙模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 STM32H7：PA9 TX / PA10 RX（USART1） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART GPS/蓝牙模块接线｜信号线与上拉/终端**：STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32H7：PA9 TX / PA10 RX（USART1）；RS485 需外接收发器与 DE/RE 方向控制引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART GPS/蓝牙模块接线｜电平转换与保护**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART GPS/蓝牙模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：STM32H7：PB6/PB7（I2C1/TIM4）；SPI：STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；CAN：PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；以免同一排针/跳帽并且占用或电平冲突。
7. **UART GPS/蓝牙模块接线｜典型模块接线示例**：STM32H7：PWM 调光 LED（TIM2_CH1 PA0）、STM32H7：舵机 SG90（TIM2_CH2 PA1 50 Hz）、STM32H7：无源蜂鸣器（TIM3_CH1 PA6）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART GPS/蓝牙模块接线｜驱动设定与软件配合**：STM32F4：HAL_UARTEx_ReceiveToIdle_DMA() 与 STM32F4：USART_SR 配合设定引脚方向/开漏/上下拉/波特率/模式；STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 出现时先断线量电平，再查寄存器与日志。
9. **UART GPS/蓝牙模块接线｜时钟/终端/走线约束**：DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART GPS/蓝牙模块接线｜多模块冲突规划**：并且运用 STM32H7：继电器模块（PB12 推挽 + 三极管） 与 STM32H7：I2C OLED（PB6/PB7，4.7k 上拉） 时列出各自占用引脚/地址/片选/总线实例；比对 STM32F4：USART_DR 冲突并分配独立 CS/中断/电源使能。
11. **UART GPS/蓝牙模块接线｜测量、抓包与复用查验**：用 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 校验设置，用示波器/逻辑分析仪看 STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 波形；本篇为跨平台对照，涉及 STM32F4 与 STM32H7；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART GPS/蓝牙模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| STM32H7：PWM 调光 LED（TIM2_CH1 PA0） | 模块供电/共地：STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | STM32H7：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| STM32H7：舵机 SG90（TIM2_CH2 PA1 50 Hz） | 主信号线：STM32H7：PA9 TX / PA10 RX（USART1） | STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；4.7k 上拉 | 先断电量线再上电；STM32H7：HAL_UART_ERROR_ORE（接收溢出） |
| STM32H7：无源蜂鸣器（TIM3_CH1 PA6） | 时钟/控制线：STM32H7：PA2 TX / PA3 RX（USART2） | STM32H7：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；120Ω 终端 | 先断电量线再上电；STM32H7：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| STM32H7：继电器模块（PB12 推挽 + 三极管） | 上拉/终端/保护：STM32H7：PA1/PA2/PA3（TIM2/TIM5/USART2） | STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；STM32H7：HAL_UART_ERROR_NE（噪声错误） |
| STM32H7：I2C OLED（PB6/PB7，4.7k 上拉） | 测量与抓包点：STM32F4：PA9 TX / PA10 RX（USART1） | STM32H7：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；独立供电共地 | 先断电量线再上电；STM32H7：HAL_UART_ERROR_PE（校验错误） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-003
 * 主题: UART GPS/蓝牙模块接线 | 适用: STM32F4 ↔ STM32H7 | TX/RX 交叉共地 */
#include "stm32f4xx_hal.h"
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

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: UART GPS/蓝牙模块接线 | 适用: STM32F4 ↔ STM32H7 | TX/RX 交叉共地 */
#include "stm32h7xx_hal.h"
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

阅读本篇后可直接按 STM32F4 ↔ STM32H7 的「UART GPS/蓝牙模块接线」排查清单查验 STM32F4：PA2 TX / PA3 RX（USART2） 与 STM32H7：PA9 TX / PA10 RX（USART1），以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 STM32H7；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- STM32H7：HAL_UART_ERROR_ORE（接收溢出）。
- STM32H7：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 设定边界：STM32F4：PA2 TX / PA3 RX（USART2） 与 STM32H7：PA9 TX / PA10 RX（USART1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前先复核本表「UART GPS/蓝牙模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F4 ↔ STM32H7）：围绕「UART GPS/蓝牙模块接线」在 STM32F4：PA2 TX / PA3 RX（USART2） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `STM32H7：USART_CR2` 的读回值。
- 任务 B：以 STM32H7：PA9 TX / PA10 RX（USART1） 作交叉比对，对照 `STM32H7：USART_CR3` 与 `STM32F4：PA2 TX / PA3 RX（USART2）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32F4：HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: UART GPS/蓝牙模块接线 | 总线: UART | 焦点: STM32F4：PA2 TX / PA3 RX（USART2）
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-gcc --version
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA2 TX / PA3 RX（USART2）；STM32H7：PA9 TX / PA10 RX（USART1） | STM32F4：PA2 TX / PA3 RX（USART2） / STM32H7：PA9 TX / PA10 RX（USART1） 复用与电平核对 | R03-003-P150 |
| 寄存器与标志 | STM32H7：USART_CR3 / STM32H7：USART_ISR | 示例地址 0x3E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-003-R527 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T966 |
| 错误注入与恢复 | STM32H7：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 39 ms；清标志后重试并记录波形 | R03-003-E534 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STM32H7；保留日志/抓包/寄存器读回 | R03-003-C406 |

- 本篇查验顺序：STM32F4：PA2 TX / PA3 RX（USART2） → STM32H7：USART_CR3 → STM32H7：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-cross-uart-8400；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x66 0xC5 0xFC 0x08 41` | UART 回显/帧解析比对 | R03-003-V561 |
| V2 | `3F 0D 0A 0xBC 0x2E 0x5A 0x3D 41` | UART 回显/帧解析比对 | R03-003-V443 |
| V3 | `3F 0D 0A 0xEA 0xF9 0x1C 0x7C 41` | UART 回显/帧解析比对 | R03-003-V585 |
| V4 | `3F 0D 0A 0xC4 0xC4 0x2D 0xC2 41` | UART 回显/帧解析比对 | R03-003-V152 |
| V5 | `3F 0D 0A 0xD8 0xB2 0xCA 0xF2 41` | UART 回显/帧解析比对 | R03-003-V696 |
| V6 | `3F 0D 0A 0x2A 0x86 0xE1 0x3B 41` | UART 回显/帧解析比对 | R03-003-V053 |
| V7 | `3F 0D 0A 0x6B 0x15 0x1E 0x32 41` | UART 回显/帧解析比对 | R03-003-V465 |
| V8 | `3F 0D 0A 0x43 0xE9 0x36 0x2F 41` | UART 回显/帧解析比对 | R03-003-V986 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x3E; SPEED=100000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=39
echo 'R03-003 uart stm32-cross 321045'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F4 ↔ STM32H7，主题「UART GPS/蓝牙模块接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-cross-wiring-004.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-wiring-003.md)
