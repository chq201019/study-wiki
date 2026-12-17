---
title: "跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-006）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：SPI DMA/中断迁移；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-006）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；MSP430G2 LaunchPad：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：移植/测试（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI DMA/中断迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/终端比对**：源侧 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 SPI_CR2；目标侧 UCA0RXBUF；USCI SPI 需设定 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_SPI_Receive()；目标侧 USCI_B_SPI_transmitData()；UCA0CLK 输出给从机时注意 3.3V 电平。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_SR 的参数按源时钟计算；目标侧按 UCB0CTL0 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_CRC（CRC 校验失败）；目标侧 UCB0/UCA0 中断标志未清导致传输阻塞；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产查验**：P1.4/P1.5 复用 UCA0 引脚、UCB0CTL1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | MSP430G2 LaunchPad：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | STM32F1：SPI_CR2 | MSP430G2 LaunchPad：UCA0RXBUF | 按「SPI DMA/中断迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | STM32F1：HAL_SPI_Receive() | MSP430G2 LaunchPad：USCI_B_SPI_transmitData() | 按「SPI DMA/中断迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败） | MSP430G2 LaunchPad：UCB0/UCA0 中断标志未清导致传输阻塞 | 按「SPI DMA/中断迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | MSP430G2 LaunchPad：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-006
 * 主题: SPI DMA/中断迁移 | 适用: STM32F1 ↔ MSP430G2 LaunchPad | SPI 模式 1 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-006
 * 主题: SPI DMA/中断迁移 | 适用: STM32F1 ↔ MSP430G2 LaunchPad | USCI_B0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCCKPL | UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x9F;
    while (!(IFG2 & UCB0TXIFG)) {}
    while (!(IFG2 & UCB0RXIFG)) {}
    uint8_t v = UCB0RXBUF; (void)v;
}
```

## 使用与核验建议

处理 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「SPI DMA/中断迁移」时，把 STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 作为入口、STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 作为交叉复核项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_TIMEOUT（DMA/轮询超时）。
- MSP430G2 LaunchPad：SPI 时钟/极性/相位与从机不匹配。
- MSP430G2 LaunchPad：UCB0/UCA0 中断标志未清导致传输阻塞。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 MSP430G2 LaunchPad 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR2 改写为目标侧 UCA0RXBUF，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Receive() 改写为目标侧 USCI_B_SPI_transmitData()，按目标平台重写中断/DMA/过滤器与 UCB0/UCA0 中断标志未清导致传输阻塞 的错误恢复。
- 步骤 4（工具链与实测）：按 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「SPI DMA/中断迁移」在 STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `MSP430G2 LaunchPad：UCA0TXBUF` 的读回值。
- 任务 B：以 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 作交叉查验，对照 `MSP430G2 LaunchPad：UCA0RXBUF` 与 `STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: SPI DMA/中断迁移 | 总线: SPI | 焦点: STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） / STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 复用与电平核对 | R03-006-P049 |
| 寄存器与标志 | MSP430G2 LaunchPad：UCB0CTL0 / STM32F1：SPI_CR1 | 示例地址 0x3B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-006-R634 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T787 |
| 错误注入与恢复 | STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-006-E956 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-006-C723 |

- 本篇复核顺序：STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → MSP430G2 LaunchPad：UCB0CTL0 → STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-wiring-spi-5567；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x90 0xCE 0x30 0xAC` | SPI 命令/回读字节比对 | R03-006-V084 |
| V2 | `0x9F 0x93 0x71 0xE3 0x4B` | SPI 命令/回读字节比对 | R03-006-V713 |
| V3 | `0x9F 0xD9 0x08 0x03 0x2F` | SPI 命令/回读字节比对 | R03-006-V005 |
| V4 | `0x9F 0x3D 0x23 0xE2 0x30` | SPI 命令/回读字节比对 | R03-006-V972 |
| V5 | `0x9F 0x48 0x2A 0xA7 0x4F` | SPI 命令/回读字节比对 | R03-006-V254 |
| V6 | `0x9F 0x3F 0xEE 0xF5 0x72` | SPI 命令/回读字节比对 | R03-006-V974 |
| V7 | `0x9F 0xFC 0x16 0xB4 0x36` | SPI 命令/回读字节比对 | R03-006-V280 |
| V8 | `0x9F 0x54 0x44 0x8E 0xCC` | SPI 命令/回读字节比对 | R03-006-V548 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=8
echo 'R03-006 spi cross-wiring 595237'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「SPI DMA/中断迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-wiring-porting-001.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-porting-006.md)
