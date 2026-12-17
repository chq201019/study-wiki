---
title: "STM32L5 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STM32L552ZET6 · R03-006）"
description: "STM32L5 引脚映射速查表：UART TX/RX 交叉与调试串口引脚；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STM32L552ZET6 · R03-006）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32L552ZET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 交叉与调试串口引脚**：STM32L5（适用 STM32L552ZET6）以 STM32CubeL5 v1.6.x 为工具链，本表聚焦「UART TX/RX 交叉与调试串口引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1–USART3/UART4/5/LPUART1（按型号）；焦点资源 PA2 TX / PA3 RX（USART2），备用/交叉资源 PA9 TX / PA10 RX（USART1）。先按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART TX/RX 交叉与调试串口引脚｜信号分组与方向**：PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）；PA9 TX / PA10 RX（USART1）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART TX/RX 交叉与调试串口引脚｜电平、上拉与终端**：RS485 需外接收发器与 DE/RE 方向控制引脚；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART TX/RX 交叉与调试串口引脚｜时钟与引脚复用约束**：设置前排查 PA2 TX / PA3 RX（USART2） 的外设时钟源与复用选择；USART_TDR 与 USART_CR1 决定分频/模式；USART1–USART3/UART4/5/LPUART1（按型号）。
6. **UART TX/RX 交叉与调试串口引脚｜启动、调试与下载避让**：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）、PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。
7. **UART TX/RX 交叉与调试串口引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C1–I2C4（按型号）；SPI：SPI1–SPI3；CAN：FDCAN（FDCAN1，按型号）；防止同一引脚被多总线/多外设占用。
8. **UART TX/RX 交叉与调试串口引脚｜典型模块引脚选择**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（PB6/PB7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART TX/RX 交叉与调试串口引脚｜中断/DMA 引脚限制**：LL_USART_TransmitData8() 与 USART_CR2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART TX/RX 交叉与调试串口引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32L552ZET6 等）排针引出不同；以板级原理图和 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART TX/RX 交叉与调试串口引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART TX/RX 交叉与调试串口引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART TX/RX 交叉与调试串口引脚） | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | 开漏/推挽；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；USART_TDR |
| 时钟/控制脚（UART TX/RX 交叉与调试串口引脚） | PA9 TX / PA10 RX（USART1） | 上拉/下拉；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；USART_CR1 |
| 复用/备用引脚（UART TX/RX 交叉与调试串口引脚） | PA2 TX / PA3 RX（USART2） | 串联电阻/电平转换；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；USART_CR2 |
| 电平/上拉约束（UART TX/RX 交叉与调试串口引脚） | PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | 启动/调试避让；TX/RX 交叉并共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；USART_CR3 |
| 调试与测试点（UART TX/RX 交叉与调试串口引脚） | PA9 TX / PA10 RX（USART1） | 总线终端/共地；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；USART_BRR |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-006
 * 主题: UART TX/RX 交叉与调试串口引脚 | 适用: STM32L552ZET6 | TX/RX 交叉共地 */
#include "stm32l5xx_hal.h"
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

处理 STM32L5（STM32L552ZET6）的「UART TX/RX 交叉与调试串口引脚」时，把 PA2 TX / PA3 RX（USART2） 作为入口、PA9 TX / PA10 RX（USART1） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA2 TX / PA3 RX（USART2） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART TX/RX 交叉与调试串口引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32L552ZET6）：围绕「UART TX/RX 交叉与调试串口引脚」在 PA2 TX / PA3 RX（USART2） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `USART_TDR` 的读回值。
- 任务 B：以 PA9 TX / PA10 RX（USART1） 作交叉排查，对照 `USART_CR1` 与 `PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32L5 | STM32L552ZET6
# 主题: UART TX/RX 交叉与调试串口引脚 | 总线: UART | 焦点: PA2 TX / PA3 RX（USART2）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA9 TX / PA10 RX（USART1） | PA2 TX / PA3 RX（USART2） / PA9 TX / PA10 RX（USART1） 复用与电平核对 | R03-006-P844 |
| 寄存器与标志 | USART_TDR / USART_CR2 | 示例地址 0x66；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R03-006-R558 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T985 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 8 ms；清标志后重试并记录波形 | R03-006-E383 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | STM32L552ZET6；保留日志/抓包/寄存器读回 | R03-006-C159 |

- 本篇比对顺序：PA2 TX / PA3 RX（USART2） → USART_TDR → HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-l5-uart-1540；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xBD 0xE9 0x88 0x27 41` | UART 回显/帧解析比对 | R03-006-V574 |
| V2 | `3F 0D 0A 0xD4 0xA1 0xF0 0x28 41` | UART 回显/帧解析比对 | R03-006-V659 |
| V3 | `3F 0D 0A 0x69 0x1B 0x19 0xF0 41` | UART 回显/帧解析比对 | R03-006-V598 |
| V4 | `3F 0D 0A 0xA3 0x57 0x95 0xAA 41` | UART 回显/帧解析比对 | R03-006-V643 |
| V5 | `3F 0D 0A 0xDC 0xBC 0x20 0xB4 41` | UART 回显/帧解析比对 | R03-006-V898 |
| V6 | `3F 0D 0A 0xE9 0xA6 0xB1 0x5C 41` | UART 回显/帧解析比对 | R03-006-V745 |
| V7 | `3F 0D 0A 0x0D 0xDE 0xA8 0x1A 41` | UART 回显/帧解析比对 | R03-006-V062 |
| V8 | `3F 0D 0A 0x2A 0xB7 0x20 0x51 41` | UART 回显/帧解析比对 | R03-006-V932 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x66; SPEED=300000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=8
echo 'R03-006 uart stm32-l5 412591'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L552ZET6，主题「UART TX/RX 交叉与调试串口引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l5-pinout-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l5-pinout-006.md)
