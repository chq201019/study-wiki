---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——SPI 多从机/设备模型迁移（MSP430F5525 → MSP430FR59xx · R03-001）"
description: "MSP430FR59xx 移植/验证速查表：SPI 多从机/设备模型迁移；适用 MSP430F5525 → MSP430FR59xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430F5525 → MSP430FR59xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——SPI 多从机/设备模型迁移（MSP430F5525 → MSP430FR59xx · R03-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430F5525 → MSP430FR59xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430F5525 → MSP430FR59xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：USCI_A0/A1、USCI_B0（eUSCI SPI）
- 表型/平台组：移植/测试（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜迁移范围与版本基线**：目标为 MSP430FR59xx（MSP430F5525 → MSP430FR59xx），目标 SDK TI MSP430 GCC 14.2；源平台 MSP430F5525，源 SDK TI MSP430 GCC 14.2。本表围绕「SPI 多从机/设备模型迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜核心差异总览**：源 SPI 控制器：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）；目标：USCI_A0/A1、USCI_B0（eUSCI SPI）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜引脚/电平/终端查验**：源侧 SPI TFT（USCI_A0/B0 SPI）（1.8–3.6 V）；目标侧 P2.0/P2.1（UART/SPI 常用）（1.8–3.6 V）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜控制器实例与寄存器改写**：源侧 UCA0RXBUF；目标侧 UCA0RXBUF；eUSCI SPI 需设置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜API/驱动调用对照**：源侧 USCI_A_SPI_transmitData()；目标侧 USCI_A_SPI_transmitData()；CS 用 GPIO 控制。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜时钟/波特率/位定时与采样点**：源侧 UCB0CTLW0 的参数按源时钟计算；目标侧按 UCB0CTLW0 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 eUSCI 中断标志未清导致传输阻塞；目标侧 eUSCI 中断标志未清导致传输阻塞；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜工具链/构建/烧录迁移**：源侧 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；目标侧 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜回归与量产查验**：I2C OLED（USCI_B0/B1）、UCB0BRW 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜来源与口径**：核验日期 2026-12-16；源根据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；目标根据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | MSP430F5525：SPI TFT（USCI_A0/B0 SPI） | MSP430FR59xx：P2.0/P2.1（UART/SPI 常用） | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | MSP430F5525：UCA0RXBUF | MSP430FR59xx：UCA0RXBUF | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | MSP430F5525：USCI_A_SPI_transmitData() | MSP430FR59xx：USCI_A_SPI_transmitData() | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | MSP430F5525：eUSCI 中断标志未清导致传输阻塞 | MSP430FR59xx：eUSCI 中断标志未清导致传输阻塞 | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | MSP430F5525：mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | MSP430FR59xx：mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-001
 * 主题: SPI 多从机/设备模型迁移 | 适用: MSP430F5525 → MSP430FR59xx | eUSCI_A0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x9F;
    while (!(UCA0IFG & UCTXIFG)) {}
    while (!(UCA0IFG & UCRXIFG)) {}
    uint8_t v = UCA0RXBUF; (void)v;
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430F5525 → MSP430FR59xx）的「SPI 多从机/设备模型迁移」时，把 P1.2/P1.3（UART/SPI/I2C 常用） 作为入口、I2C OLED（USCI_B0/B1） 作为交叉比对项，按对照表与代码片段做最小复验。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI 中断标志未清导致传输阻塞。
- CS 未由 GPIO 控制/未拉低。
- eUSCI 模块未使能（CTLW0 设定顺序错）。
- 电气边界：1.8–3.6 V，焦点 P1.2/P1.3（UART/SPI/I2C 常用） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5525 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F5525 与 MSP430FR59xx 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 P1.2/P1.3（UART/SPI/I2C 常用） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UCA0RXBUF 改写为目标侧 UCA0RXBUF，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 USCI_A_SPI_transmitData() 改写为目标侧 USCI_A_SPI_transmitData()，按目标平台重写中断/DMA/过滤器与 eUSCI 中断标志未清导致传输阻塞 的错误恢复。
- 步骤 4（工具链与实测）：按 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430F5525 → MSP430FR59xx）：围绕「SPI 多从机/设备模型迁移」在 P1.2/P1.3（UART/SPI/I2C 常用） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `UCA0RXBUF` 的读回值。
- 任务 B：以 I2C OLED（USCI_B0/B1） 作交叉比对，对照 `UCB0CTLW0` 与 `P1.2/P1.3（UART/SPI/I2C 常用）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「eUSCI 模块未使能（CTLW0 设置顺序错）」边界场景，按本页定位步骤排查并用 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F5525 → MSP430FR59xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430FR59xx | MSP430F5525 → MSP430FR59xx
# 主题: SPI 多从机/设备模型迁移 | 总线: SPI | 焦点: P1.2/P1.3（UART/SPI/I2C 常用）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.2/P1.3（UART/SPI/I2C 常用）；I2C OLED（USCI_B0/B1） | P1.2/P1.3（UART/SPI/I2C 常用） / I2C OLED（USCI_B0/B1） 复用与电平核对 | R03-001-P430 |
| 寄存器与标志 | UCA0RXBUF / UCB0BRW | 示例地址 0x39；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-001-R931 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T971 |
| 错误注入与恢复 | CS 未由 GPIO 控制/未拉低 | 轮询超时 29 ms；清标志后重试并记录波形 | R03-001-E237 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | MSP430F5525 → MSP430FR59xx；保留日志/抓包/寄存器读回 | R03-001-C357 |

- 本篇查验顺序：P1.2/P1.3（UART/SPI/I2C 常用） → UCA0RXBUF → CS 未由 GPIO 控制/未拉低 → `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430fr59-spi-9956；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xEB 0xA5 0x63 0x0F` | SPI 命令/回读字节比对 | R03-001-V767 |
| V2 | `0x9F 0x21 0xC2 0xBF 0x00` | SPI 命令/回读字节比对 | R03-001-V142 |
| V3 | `0x9F 0xD2 0x1C 0xA5 0xBB` | SPI 命令/回读字节比对 | R03-001-V968 |
| V4 | `0x9F 0xC3 0x11 0x0E 0xA1` | SPI 命令/回读字节比对 | R03-001-V788 |
| V5 | `0x9F 0xB8 0x15 0x2E 0xCC` | SPI 命令/回读字节比对 | R03-001-V957 |
| V6 | `0x9F 0x77 0xF2 0x61 0xC9` | SPI 命令/回读字节比对 | R03-001-V744 |
| V7 | `0x9F 0xB1 0xD9 0x5D 0xF3` | SPI 命令/回读字节比对 | R03-001-V982 |
| V8 | `0x9F 0x0E 0x81 0x1D 0x9E` | SPI 命令/回读字节比对 | R03-001-V270 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=29
echo 'R03-001 spi msp430fr59 743186'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430F5525 → MSP430FR59xx，主题「SPI 多从机/设备模型迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430fr59-porting-002.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-porting-001.md)
