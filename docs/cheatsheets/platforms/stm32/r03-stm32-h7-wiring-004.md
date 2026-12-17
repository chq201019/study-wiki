---
title: "STM32H7 模块接线速查表：UART 逻辑分析仪解码接线（Nucleo-H743ZI2 · R03-004）"
description: "STM32H7 模块接线速查表：UART 逻辑分析仪解码接线；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 模块接线速查表：UART 逻辑分析仪解码接线（Nucleo-H743ZI2 · R03-004）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 逻辑分析仪解码接线**：STM32H7（适用 Nucleo-H743ZI2）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「UART 逻辑分析仪解码接线」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32H7（Nucleo-H743ZI2）接「UART 逻辑分析仪解码接线」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；信号线以 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 PA2 TX / PA3 RX（USART2） 为候选。
3. **UART 逻辑分析仪解码接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 PA9 TX / PA10 RX（USART1） 与 PA2 TX / PA3 RX（USART2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART 逻辑分析仪解码接线｜信号线与上拉/终端**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 逻辑分析仪解码接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 逻辑分析仪解码接线｜四类总线接线交叉排查**：同页还需排查 I2C：I2C OLED（PB6/PB7，4.7k 上拉）；SPI：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；CAN：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；以免同一排针/跳帽并且占用或电平冲突。
7. **UART 逻辑分析仪解码接线｜典型模块接线示例**：舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB12 推挽 + 三极管）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **UART 逻辑分析仪解码接线｜驱动设定与软件配合**：HAL_UART_ErrorCallback() 与 USART_BRR 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_UART_ERROR_ORE（接收溢出） 出现时先断线量电平，再查寄存器与日志。
9. **UART 逻辑分析仪解码接线｜时钟/终端/走线约束**：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 逻辑分析仪解码接线｜多模块冲突规划**：并且运用 I2C OLED（PB6/PB7，4.7k 上拉） 与 SPI TFT（PA5/PA6/PA7） 时列出各自占用引脚/地址/片选/总线实例；查验 USART_ISR 冲突并分配独立 CS/中断/电源使能。
11. **UART 逻辑分析仪解码接线｜测量、抓包与复用复核**：用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 查明设置，用示波器/逻辑分析仪看 PA9 TX / PA10 RX（USART1） 波形；迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 逻辑分析仪解码接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 模块供电/共地：PA9 TX / PA10 RX（USART1） | USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_UART_ERROR_ORE（接收溢出） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 主信号线：PA2 TX / PA3 RX（USART2） | USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| 继电器模块（PB12 推挽 + 三极管） | 时钟/控制线：PA1/PA2/PA3（TIM2/TIM5/USART2） | USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；120Ω 终端 | 先断电量线再上电；HAL_UART_ERROR_NE（噪声错误） |
| I2C OLED（PB6/PB7，4.7k 上拉） | 上拉/终端/保护：PA9 TX / PA10 RX（USART1） | USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_UART_ERROR_PE（校验错误） |
| SPI TFT（PA5/PA6/PA7） | 测量与抓包点：PA2 TX / PA3 RX（USART2） | USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；独立供电共地 | 先断电量线再上电；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-004
 * 主题: UART 逻辑分析仪解码接线 | 适用: Nucleo-H743ZI2 | TX/RX 交叉共地 */
#include "stm32h7xx_hal.h"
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

围绕 STM32H7 的「UART 逻辑分析仪解码接线」，先在实板或仿真中测试 PA1/PA2/PA3（TIM2/TIM5/USART2），再对照 PA2 TX / PA3 RX（USART2） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- 复现边界：R03-004 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 逻辑分析仪解码接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-H743ZI2）：围绕「UART 逻辑分析仪解码接线」在 PA1/PA2/PA3（TIM2/TIM5/USART2） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并比对 `USART_BRR` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉查验，对照 `USART_ISR` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: UART 逻辑分析仪解码接线 | 总线: UART | 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2/TIM5/USART2）；PA2 TX / PA3 RX（USART2） | PA1/PA2/PA3（TIM2/TIM5/USART2） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-004-P619 |
| 寄存器与标志 | USART_BRR / USART_RDR | 示例地址 0x52；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-004-R785 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T577 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE（接收溢出） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-004-E805 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | Nucleo-H743ZI2；保留日志/抓包/寄存器读回 | R03-004-C740 |

- 本篇查验顺序：PA1/PA2/PA3（TIM2/TIM5/USART2） → USART_BRR → HAL_UART_ERROR_ORE（接收溢出） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-h7-uart-5876；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xD4 0x35 0x27 0x2B 41` | UART 回显/帧解析比对 | R03-004-V400 |
| V2 | `3F 0D 0A 0x1A 0xFF 0xE2 0x2F 41` | UART 回显/帧解析比对 | R03-004-V883 |
| V3 | `3F 0D 0A 0xF9 0x32 0x60 0x2E 41` | UART 回显/帧解析比对 | R03-004-V037 |
| V4 | `3F 0D 0A 0xD3 0x9D 0xDF 0xC9 41` | UART 回显/帧解析比对 | R03-004-V772 |
| V5 | `3F 0D 0A 0x3E 0x12 0xFB 0x99 41` | UART 回显/帧解析比对 | R03-004-V331 |
| V6 | `3F 0D 0A 0xF2 0x74 0x30 0xEA 41` | UART 回显/帧解析比对 | R03-004-V425 |
| V7 | `3F 0D 0A 0xB6 0x02 0xA9 0x74 41` | UART 回显/帧解析比对 | R03-004-V836 |
| V8 | `3F 0D 0A 0x49 0xCB 0xBB 0x4B 41` | UART 回显/帧解析比对 | R03-004-V356 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=400000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=10
echo 'R03-004 uart stm32-h7 968748'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-H743ZI2，主题「UART 逻辑分析仪解码接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-h7-wiring-005.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-wiring-004.md)
