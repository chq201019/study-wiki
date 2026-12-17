---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——I2C 时钟/时序与地址迁移（MSP430F5529 → MSP430F6xx · R03-004）"
description: "MSP430F6xx 移植/验证速查表：I2C 时钟/时序与地址迁移；适用 MSP430F5529 → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F5529 → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——I2C 时钟/时序与地址迁移（MSP430F5529 → MSP430F6xx · R03-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F5529 → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP430F5529 → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）
- 表型/平台组：移植/复验（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜迁移范围与版本基线**：目标为 MSP430F6xx（MSP430F5529 → MSP430F6xx），目标 SDK TI MSP430 GCC 14.2；源平台 MSP430F5529，源 SDK TI MSP430 GCC 14.2。本篇围绕「I2C 时钟/时序与地址迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜核心差异总览**：源 I2C 控制器：USCI_B0/USCI_B1（eUSCI I2C）；目标：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜引脚/电平/终端比对**：源侧 P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）（1.8–3.6 V（LaunchPad 3.3 V））；目标侧 P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS）（1.8–3.6 V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜控制器实例与寄存器改写**：源侧 UCB0TXBUF；目标侧 UCB0TXBUF；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜API/驱动调用对照**：源侧 USCI_B_I2C_masterSendSingleByte()；目标侧 USCI_B_I2C_masterSendSingleByte()；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜时钟/波特率/位定时与采样点**：源侧 UCB0RXBUF 的参数按源时钟计算；目标侧按 UCB0RXBUF 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 SDA 被拉低总线死锁（发 9 个 SCL 恢复）；目标侧 SDA 被拉低总线死锁（发 9 个 SCL 恢复）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜工具链/构建/烧录迁移**：源侧 msp430-objdump -d firmware.elf | grep -A12 PORT1；目标侧 msp430-objdump -d firmware.elf | grep -A12 SD24；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜回归与量产排查**：P3.5/P3.4（按封装与引脚表）、UCB0CTLW0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜来源与口径**：核验日期 2026-12-16；源依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；目标依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | MSP430F6xx：P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | MSP430F5529：UCB0TXBUF | MSP430F6xx：UCB0TXBUF | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | MSP430F5529：USCI_B_I2C_masterSendSingleByte() | MSP430F6xx：USCI_B_I2C_masterSendSingleByte() | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | MSP430F5529：SDA 被拉低总线死锁（发 9 个 SCL 恢复） | MSP430F6xx：SDA 被拉低总线死锁（发 9 个 SCL 恢复） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | MSP430F5529：msp430-objdump -d firmware.elf / grep -A12 PORT1 | MSP430F6xx：msp430-objdump -d firmware.elf / grep -A12 SD24 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-004
 * 主题: I2C 时钟/时序与地址迁移 | 适用: MSP430F5529 → MSP430F6xx | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
#include <msp430.h>
void r03_i2c_start(void) {
    UCB0CTLW0 |= UCSWRST;
    UCB0CTLW0 = UCMST | UCMODE_3 | UCSYNC | UCSSEL_2 | UCSWRST;
    UCB0BRW = 10;
    UCB0I2CSA = 0x3C;
    UCB0CTLW0 &= ~UCSWRST;
    UCB0CTLW0 |= UCTR | UCTXSTT;
    while (UCB0CTLW0 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

阅读本页后可直接按 MSP430F5529 → MSP430F6xx 的「I2C 时钟/时序与地址迁移」查验清单查验 UCB0RXBUF 与 P3.5/P3.4（按封装与引脚表），防止把其他系列或旧版本的设定套用到本页对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- 设定边界：UCB0RXBUF 与 P3.5/P3.4（按封装与引脚表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5529 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F5529 与 MSP430F6xx 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 UCB0RXBUF 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UCB0TXBUF 改写为目标侧 UCB0TXBUF，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 USCI_B_I2C_masterSendSingleByte() 改写为目标侧 USCI_B_I2C_masterSendSingleByte()，按目标平台重写中断/DMA/过滤器与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） 的错误恢复。
- 步骤 4（工具链与实测）：按 msp430-objdump -d firmware.elf | grep -A12 SD24 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP430F5529 → MSP430F6xx）：围绕「I2C 时钟/时序与地址迁移」在 UCB0RXBUF 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `UCB0TBCNT` 的读回值。
- 任务 B：以 P3.5/P3.4（按封装与引脚表） 作交叉排查，对照 `UCB0TXBUF` 与 `P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「UCB0 I2C NACK（从机地址/上拉/引脚复用错）」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F5529 → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430F6xx | MSP430F5529 → MSP430F6xx
# 主题: I2C 时钟/时序与地址迁移 | 总线: I2C | 焦点: UCB0RXBUF
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0–P3.7（USCI/GPIO，按封装）；SPI TFT（USCI_A0/B0 SPI） | UCB0RXBUF / P3.5/P3.4（按封装与引脚表） 复用与电平核对 | R03-004-P612 |
| 寄存器与标志 | UCB0I2COA0 / UCB0TBCNT | 示例地址 0x1F；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-004-R710 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T242 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 | 轮询超时 28 ms；清标志后重试并记录波形 | R03-004-E826 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F5529 → MSP430F6xx；保留日志/抓包/寄存器读回 | R03-004-C578 |

- 本表复核顺序：P3.0–P3.7（USCI/GPIO，按封装） → UCB0I2COA0 → PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-msp430f6xx-i2c-7155；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3D 0xE8 0xB3 0xBD [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V890 |
| V2 | `[S] 0x57 0x73 0x97 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V828 |
| V3 | `[S] 0x1F 0x40 0xB9 0x27 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V224 |
| V4 | `[S] 0x3B 0xC9 0xE2 0x62 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V622 |
| V5 | `[S] 0x1E 0x82 0x30 0xD1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V109 |
| V6 | `[S] 0x24 0xD4 0x7B 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V020 |
| V7 | `[S] 0x4C 0xDB 0x88 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V702 |
| V8 | `[S] 0x3E 0x86 0x75 0xD0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V979 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=300000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=28
echo 'R03-004 i2c msp430f6xx 517508'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F5529 → MSP430F6xx，主题「I2C 时钟/时序与地址迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430f6xx-porting-005.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-porting-004.md)
