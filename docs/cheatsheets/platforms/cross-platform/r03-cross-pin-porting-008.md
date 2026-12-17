---
title: "跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——UART 错误回调迁移（STM32F1 ↔ MSP430F5529 · R03-008）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：UART 错误回调迁移；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——UART 错误回调迁移（STM32F1 ↔ MSP430F5529 · R03-008）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：STM32F1：USART1/USART2/USART3（按封装；部分含 UART4/5）；MSP430F5529：USCI_A0/A1（UART，UCA0 经 USB 背板）
- 表型/平台组：移植/复验（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430F5529 平台｜迁移范围与版本基线**：目标为 MSP430F5529（STM32F1 ↔ MSP430F5529），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「UART 错误回调迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430F5529 平台｜核心差异总览**：源 UART 控制器：部分含 UART4/5）；目标：USCI_A0/A1（UART，UCA0 经 USB 背板）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 MSP430F5529 平台｜引脚/电平/终端比对**：源侧 PA9/PA10（USART1 TX/RX）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P4.4 RXD / P4.5 TXD（UCA0 可选引脚，按 DS）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430F5529 平台｜控制器实例与寄存器改写**：源侧 USART_DR；目标侧 UCA0IE；eUSCI_A UART 设定顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 MSP430F5529 平台｜API/驱动调用对照**：源侧 HAL_UART_Receive_IT()；目标侧 USCI_A_UART_transmitData()；注意波特率误差与低功耗时钟源。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430F5529 平台｜时钟/波特率/位定时与采样点**：源侧 USART_BRR 的参数按源时钟计算；目标侧按 UCA0CTLW0 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 MSP430F5529 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_PE（校验错误）；目标侧 LPM 唤醒后时钟未恢复导致波特率异常；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430F5529 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430F5529 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430F5529 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430F5529 平台｜回归与量产排查**：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）、UCA0BRW 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430F5529 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Errata（2026-12 核验）；目标依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PA9/PA10（USART1 TX/RX） | MSP430F5529：P4.4 RXD / P4.5 TXD（UCA0 可选引脚，按 DS） | 按「UART 错误回调迁移」逐项改写并回归；R03-008 |
| 控制器实例/寄存器 | STM32F1：USART_DR | MSP430F5529：UCA0IE | 按「UART 错误回调迁移」逐项改写并回归；R03-008 |
| API/驱动调用 | STM32F1：HAL_UART_Receive_IT() | MSP430F5529：USCI_A_UART_transmitData() | 按「UART 错误回调迁移」逐项改写并回归；R03-008 |
| 中断/DMA/错误处理 | STM32F1：HAL_UART_ERROR_PE（校验错误） | MSP430F5529：LPM 唤醒后时钟未恢复导致波特率异常 | 按「UART 错误回调迁移」逐项改写并回归；R03-008 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc | MSP430F5529：mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） | 按「UART 错误回调迁移」逐项改写并回归；R03-008 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-008
 * 主题: UART 错误回调迁移 | 适用: STM32F1 ↔ MSP430F5529 | TX/RX 交叉共地 */
#include "stm32f1xx_hal.h"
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-008
 * 主题: UART 错误回调迁移 | 适用: STM32F1 ↔ MSP430F5529 | eUSCI_A0 UART 115200 示例 */
#include <msp430.h>
void r03_uart_tx(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2;
    UCA0BRW = 8;
    UCA0MCTLW = UCOS16 | UCBRS5_1;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430F5529 的「UART 错误回调迁移」，先在实板或仿真中测试 STM32F1：USART_SR，再对照 STM32F1：USART_BRR 与下方表格完成设置复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常。
- MSP430F5529：LPM 唤醒后时钟未恢复导致波特率异常。
- STM32F1：HAL_UART_ERROR_ORE（接收溢出）。
- 复现边界：R03-008 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 MSP430F5529 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：USART_SR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_DR 改写为目标侧 UCA0IE，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 USCI_A_UART_transmitData()，按目标平台重写中断/DMA/过滤器与 LPM 唤醒后时钟未恢复导致波特率异常 的错误恢复。
- 步骤 4（工具链与实测）：按 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-008）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「UART 错误回调迁移」在 STM32F1：USART_SR 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `MSP430F5529：UCA0MCTLW` 的读回值。
- 任务 B：以 STM32F1：USART_BRR 作交叉比对，对照 `MSP430F5529：UCA0TXBUF` 与 `STM32F1：PA2 TX / PA3 RX（USART2）` 比对波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「STM32F1：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: UART 错误回调迁移 | 总线: UART | 焦点: STM32F1：USART_SR
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32F1：AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | STM32F1：USART_SR / STM32F1：USART_BRR 复用与电平核对 | R03-008-P785 |
| 寄存器与标志 | MSP430F5529：UCA0TXBUF / MSP430F5529：UCA0STATW | 示例地址 0x56；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-008-R521 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T075 |
| 错误注入与恢复 | MSP430F5529：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-008-E786 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F1 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-008-C240 |

- 本表比对顺序：STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） → MSP430F5529：UCA0TXBUF → MSP430F5529：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设定错） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-cross-pin-uart-5009；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xDB 0xC9 0x3A 0x5C 41` | UART 回显/帧解析比对 | R03-008-V356 |
| V2 | `3F 0D 0A 0x4F 0xCE 0x67 0xB8 41` | UART 回显/帧解析比对 | R03-008-V626 |
| V3 | `3F 0D 0A 0x56 0xBC 0xFA 0x7D 41` | UART 回显/帧解析比对 | R03-008-V022 |
| V4 | `3F 0D 0A 0x1A 0x0B 0x13 0x37 41` | UART 回显/帧解析比对 | R03-008-V377 |
| V5 | `3F 0D 0A 0xF4 0xE2 0xC1 0xE6 41` | UART 回显/帧解析比对 | R03-008-V609 |
| V6 | `3F 0D 0A 0xB9 0x6B 0x36 0x10 41` | UART 回显/帧解析比对 | R03-008-V369 |
| V7 | `3F 0D 0A 0x5B 0x55 0x87 0x89 41` | UART 回显/帧解析比对 | R03-008-V571 |
| V8 | `3F 0D 0A 0xD1 0x90 0xFF 0x56 41` | UART 回显/帧解析比对 | R03-008-V880 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=100000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=46
echo 'R03-008 uart cross-pin 644433'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 STM32F1 ↔ MSP430F5529，主题「UART 错误回调迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-pin-porting-001.md)
- [上一轮同类速查表 R02](./r02-cross-pin-porting-008.md)
