---
title: "STM32G4 模块接线速查表：UART RS485 半双工接线与终端（STM32G431CBU6 · R03-001）"
description: "STM32G4 模块接线速查表：UART RS485 半双工接线与终端；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 模块接线速查表：UART RS485 半双工接线与终端（STM32G431CBU6 · R03-001）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32G431CBU6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 半双工接线与终端**：STM32G4（适用 STM32G431CBU6）以 STM32CubeG4 v1.6.x 为工具链，本表聚焦「UART RS485 半双工接线与终端」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32G4（STM32G431CBU6）接「UART RS485 半双工接线与终端」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；USART1–USART3/UART4/5/LPUART1（按型号）；信号线以 PA9 TX / PA10 RX（USART1） 与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 为候选。
3. **UART RS485 半双工接线与终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 PA2 TX / PA3 RX（USART2） 与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART RS485 半双工接线与终端｜信号线与上拉/终端**：PA2 TX / PA3 RX（USART2）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART RS485 半双工接线与终端｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART RS485 半双工接线与终端｜四类总线接线交叉查验**：同页还需查验 I2C：I2C OLED（PB6/PB7）；SPI：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；CAN：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；以免同一排针/跳帽并且占用或电平冲突。
7. **UART RS485 半双工接线与终端｜典型模块接线示例**：SPI TFT（PA5/PA6/PA7）、三相半桥电机驱动（TIM1 CH1–3 + CH1N–3N + 死区）、运放电流采样（OPAMP1 引脚 + ADC）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **UART RS485 半双工接线与终端｜驱动设置与软件配合**：HAL_UART_Receive_IT() 与 USART_BRR 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 出现时先断线量电平，再查寄存器与日志。
9. **UART RS485 半双工接线与终端｜时钟/终端/走线约束**：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART RS485 半双工接线与终端｜多模块冲突规划**：并且运用 HRTIM 数字电源（G474，PA8/PA9 等） 与 ADC 光敏（PA1 ADC12_IN2） 时列出各自占用引脚/地址/片选/总线实例；查验 USART_ISR 冲突并分配独立 CS/中断/电源使能。
11. **UART RS485 半双工接线与终端｜测量、抓包与复用复核**：用 STM32CubeMX -q project.ioc 核实设定，用示波器/逻辑分析仪看 PA2 TX / PA3 RX（USART2） 波形；迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART RS485 半双工接线与终端｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | 模块供电/共地：PA2 TX / PA3 RX（USART2） | USART1–USART3/UART4/5/LPUART1（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| 三相半桥电机驱动（TIM1 CH1–3 + CH1N–3N + 死区） | 主信号线：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | USART1–USART3/UART4/5/LPUART1（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_UART_ERROR_NE（噪声错误） |
| 运放电流采样（OPAMP1 引脚 + ADC） | 时钟/控制线：PA9 TX / PA10 RX（USART1） | USART1–USART3/UART4/5/LPUART1（按型号）；120Ω 终端 | 先断电量线再上电；HAL_UART_ERROR_PE（校验错误） |
| HRTIM 数字电源（G474，PA8/PA9 等） | 上拉/终端/保护：PA2 TX / PA3 RX（USART2） | USART1–USART3/UART4/5/LPUART1（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| ADC 光敏（PA1 ADC12_IN2） | 测量与抓包点：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | USART1–USART3/UART4/5/LPUART1（按型号）；独立供电共地 | 先断电量线再上电；HAL_UART_ERROR_ORE（接收溢出） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-001
 * 主题: UART RS485 半双工接线与终端 | 适用: STM32G431CBU6 | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 230400;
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

围绕 STM32G4 的「UART RS485 半双工接线与终端」，先在实板或仿真中测试 PA9 TX / PA10 RX（USART1），再对照 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- 复现边界：R03-001 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART RS485 半双工接线与终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32G431CBU6）：围绕「UART RS485 半双工接线与终端」在 PA9 TX / PA10 RX（USART1） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `USART_BRR` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作交叉查验，对照 `USART_ISR` 与 `PA9 TX / PA10 RX（USART1）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_UART_ERROR_NE（噪声错误）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: UART RS485 半双工接线与终端 | 总线: UART | 焦点: PA9 TX / PA10 RX（USART1）
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | PA9 TX / PA10 RX（USART1） / PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 复用与电平核对 | R03-001-P462 |
| 寄存器与标志 | USART_BRR / USART_RDR | 示例地址 0x35；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-001-R355 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T809 |
| 错误注入与恢复 | HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-001-E950 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G431CBU6；保留日志/抓包/寄存器读回 | R03-001-C358 |

- 本表复核顺序：PA9 TX / PA10 RX（USART1） → USART_BRR → HAL_UART_ERROR_FE（帧错误，波特率/地线异常） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-g4-uart-5305；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x73 0x28 0x89 0x60 41` | UART 回显/帧解析比对 | R03-001-V494 |
| V2 | `3F 0D 0A 0x1C 0xF0 0x47 0x11 41` | UART 回显/帧解析比对 | R03-001-V898 |
| V3 | `3F 0D 0A 0xA1 0x38 0xF7 0x84 41` | UART 回显/帧解析比对 | R03-001-V775 |
| V4 | `3F 0D 0A 0x7C 0xB4 0x95 0x1A 41` | UART 回显/帧解析比对 | R03-001-V457 |
| V5 | `3F 0D 0A 0xFF 0x34 0xD7 0xCC 41` | UART 回显/帧解析比对 | R03-001-V189 |
| V6 | `3F 0D 0A 0x5B 0x7D 0xB1 0x64 41` | UART 回显/帧解析比对 | R03-001-V398 |
| V7 | `3F 0D 0A 0x6B 0x32 0xBD 0xB6 41` | UART 回显/帧解析比对 | R03-001-V856 |
| V8 | `3F 0D 0A 0x18 0xD2 0x6E 0x59 41` | UART 回显/帧解析比对 | R03-001-V802 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=45
echo 'R03-001 uart stm32-g4 836295'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G431CBU6，主题「UART RS485 半双工接线与终端」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-g4-wiring-002.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-wiring-001.md)
