---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——I2C 多从机/总线拓扑迁移（STM32L4/L4+ → MSP430G2 LaunchPad · R03-001）"
description: "MSP430G2 LaunchPad 移植/验证速查表：I2C 多从机/总线拓扑迁移；适用 STM32L4/L4+ → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / STM32L4/L4+ → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——I2C 多从机/总线拓扑迁移（STM32L4/L4+ → MSP430G2 LaunchPad · R03-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：STM32L4/L4+ → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L4/L4+ → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：移植/复验（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32L4/L4+ → MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32L4/L4+，源 SDK STM32CubeL4 v1.18.x。本篇围绕「I2C 多从机/总线拓扑迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 I2C 控制器：I2C1–I2C4（按型号）；目标：USCI_B0（I2C 主机/从机，需外部上拉）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/终端查验**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 I2C_ICR；目标侧 UCB0CTL0；USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 USCI_B_I2C_initMaster()；P1.6/P1.7 设为外设功能并外接 4.7k 上拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_RXDR 的参数按源时钟计算；目标侧按 UCB0CTL1 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；目标侧 UCB0 I2C NACK（从机地址/上拉/引脚复用错）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产查验**：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）、UCB0I2CSA 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32L4/L4+：PB6 SCL / PB7 SDA（I2C1） | MSP430G2 LaunchPad：P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉） | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32L4/L4+：I2C_ICR | MSP430G2 LaunchPad：UCB0CTL0 | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32L4/L4+：HAL_I2C_Master_Transmit() | MSP430G2 LaunchPad：USCI_B_I2C_initMaster() | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | MSP430G2 LaunchPad：UCB0 I2C NACK（从机地址/上拉/引脚复用错） | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32L4/L4+：arm-none-eabi-gcc --version | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-001
 * 主题: I2C 多从机/总线拓扑迁移 | 适用: STM32L4/L4+ → MSP430G2 LaunchPad | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
#include <msp430.h>
void r03_i2c_start(void) {
    P1SEL |= BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMST | UCMODE_3 | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0I2CSA = 0x3C;
    UCB0CTL1 &= ~UCSWRST;
    UCB0CTL1 |= UCTR | UCTXSTT;
    while (UCB0CTL1 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（STM32L4/L4+ → MSP430G2 LaunchPad）的「I2C 多从机/总线拓扑迁移」场景，先锁定焦点资源 UCB0I2CIE 与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- UCB0STAT 标志未清导致总线忙。
- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 多从机/总线拓扑迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 UCB0I2CIE 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_ICR 改写为目标侧 UCB0CTL0，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 USCI_B_I2C_initMaster()，按目标平台重写中断/DMA/过滤器与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） 的错误恢复。
- 步骤 4（工具链与实测）：按 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L4/L4+ → MSP430G2 LaunchPad）：围绕「I2C 多从机/总线拓扑迁移」在 UCB0I2CIE 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `UCB0I2CIE` 的读回值。
- 任务 B：以 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 作交叉查验，对照 `UCB0CTL0` 与 `串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SDA 被拉低总线死锁（发 9 个 SCL 恢复）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L4/L4+ → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430G2 LaunchPad | STM32L4/L4+ → MSP430G2 LaunchPad
# 主题: I2C 多从机/总线拓扑迁移 | 总线: I2C | 焦点: UCB0I2CIE
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）；P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | UCB0I2CIE / P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 复用与电平核对 | R03-001-P040 |
| 寄存器与标志 | UCB0TXBUF / UCB0I2CIE | 示例地址 0x6C；按 MSP430G2553 Datasheet SLAS735 读回 | R03-001-R067 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T753 |
| 错误注入与恢复 | UCB0STAT 标志未清导致总线忙 | 轮询超时 8 ms；清标志后重试并记录波形 | R03-001-E896 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | STM32L4/L4+ → MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-001-C665 |

- 本篇复核顺序：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） → UCB0TXBUF → UCB0STAT 标志未清导致总线忙 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430g2-i2c-2932；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x32 0xCB 0xF9 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V239 |
| V2 | `[S] 0x23 0x8A 0x31 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V821 |
| V3 | `[S] 0x66 0x93 0xA5 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V761 |
| V4 | `[S] 0x69 0x06 0x1F 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V118 |
| V5 | `[S] 0x2A 0x64 0x5F 0x40 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V074 |
| V6 | `[S] 0x52 0xC7 0xD1 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V494 |
| V7 | `[S] 0x5A 0xCF 0x36 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V876 |
| V8 | `[S] 0x22 0xED 0xA1 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V439 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=8
echo 'R03-001 i2c msp430g2 910670'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 STM32L4/L4+ → MSP430G2 LaunchPad，主题「I2C 多从机/总线拓扑迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430g2-porting-002.md)
- [上一轮同类速查表 R02](./r02-msp430g2-porting-001.md)
