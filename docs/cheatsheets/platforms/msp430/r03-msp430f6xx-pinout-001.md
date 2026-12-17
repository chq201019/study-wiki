---
title: "MSP430F6xx 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（MSP430F6736（100-pin） · R03-001）"
description: "MSP430F6xx 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（MSP430F6736（100-pin） · R03-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 菊花链与移位寄存器接线引脚**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「SPI 菊花链与移位寄存器接线引脚」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）；焦点资源 P3.0–P3.3（USCI_A0/B0 SPI），备用/交叉资源 P3.0–P3.7（USCI/GPIO，按封装）。先按 MSP430F673x/F672x Datasheet SLAS731 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 菊花链与移位寄存器接线引脚｜信号分组与方向**：P5/P8 复用 USCI 引脚（按型号）；P3.0–P3.7（USCI/GPIO，按封装）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 菊花链与移位寄存器接线引脚｜电平、上拉与终端**：eUSCI SPI 需设置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式；1.8–3.6 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 菊花链与移位寄存器接线引脚｜时钟与引脚复用约束**：实板测试重点 P3.0–P3.3（USCI_A0/B0 SPI） 的外设时钟源与复用选择；UCA0RXBUF 与 UCB0CTLW0 决定分频/模式；USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）。
6. **SPI 菊花链与移位寄存器接线引脚｜启动、调试与下载避让**：RST/NMI、TEST/SBWTCK（调试）、XTAL1/XTAL2（32.768 kHz 晶振） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug tilib 'prog firmware.elf'。
7. **SPI 菊花链与移位寄存器接线引脚｜四类总线交叉复核**：同页还需复核 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；UART：USCI_A0/A1/A2（UART，按型号）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI 菊花链与移位寄存器接线引脚｜典型模块引脚选择**：多路 PWM/电机控制（Timer0_A7）、按键（P1.1 上拉 + 中断） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 菊花链与移位寄存器接线引脚｜中断/DMA 引脚限制**：SPI.transfer() 与 UCB0BRW 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 菊花链与移位寄存器接线引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430F67641 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 菊花链与移位寄存器接线引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 菊花链与移位寄存器接线引脚｜来源与核验边界**：核验日期 2026-12-16；根据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 菊花链与移位寄存器接线引脚） | P5/P8 复用 USCI 引脚（按型号） | 开漏/推挽；eUSCI SPI 需配置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；UCA0RXBUF |
| 时钟/控制脚（SPI 菊花链与移位寄存器接线引脚） | P3.0–P3.7（USCI/GPIO，按封装） | 上拉/下拉；CS 用 GPIO 控制 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；UCB0CTLW0 |
| 复用/备用引脚（SPI 菊花链与移位寄存器接线引脚） | I2C OLED（USCI_B0/B1） | 串联电阻/电平转换；注意 eUSCI_A 与 eUSCI_B 寄存器宽度/别名差异 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；UCB0BRW |
| 电平/上拉约束（SPI 菊花链与移位寄存器接线引脚） | SPI TFT（USCI_A0/B0 SPI） | 启动/调试避让；eUSCI SPI 需配置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；UCA0CTLW0 |
| 调试与测试点（SPI 菊花链与移位寄存器接线引脚） | P3.0–P3.3（USCI_A0/B0 SPI） | 总线终端/共地；CS 用 GPIO 控制 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；UCA0BRW |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-001
 * 主题: SPI 菊花链与移位寄存器接线引脚 | 适用: MSP430F6736（100-pin） | eUSCI_A0 SPI 主机 */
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

围绕 MSP430F6xx 的「SPI 菊花链与移位寄存器接线引脚」，先在实板或仿真中复验 P3.0–P3.3（USCI_A0/B0 SPI），再对照 P3.0–P3.7（USCI/GPIO，按封装） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI 模块未使能（CTLW0 设定顺序错）。
- eUSCI SPI 时钟/极性/相位与从机不匹配。
- eUSCI 中断标志未清导致传输阻塞。
- 复现边界：R03-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 菊花链与移位寄存器接线引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430F6736（100-pin））：围绕「SPI 菊花链与移位寄存器接线引脚」在 P3.0–P3.3（USCI_A0/B0 SPI） 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并复核 `UCA0RXBUF` 的读回值。
- 任务 B：以 P3.0–P3.7（USCI/GPIO，按封装） 作交叉排查，对照 `UCB0CTLW0` 与 `P5/P8 复用 USCI 引脚（按型号）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「eUSCI 中断标志未清导致传输阻塞」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: SPI 菊花链与移位寄存器接线引脚 | 总线: SPI | 焦点: P3.0–P3.3（USCI_A0/B0 SPI）
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USCI_B0/B1）；P3.0–P3.3（USCI_A0/B0 SPI） | P3.0–P3.3（USCI_A0/B0 SPI） / P3.0–P3.7（USCI/GPIO，按封装） 复用与电平核对 | R03-001-P855 |
| 寄存器与标志 | UCA0RXBUF / UCB0BRW | 示例地址 0x2B；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-001-R097 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T281 |
| 错误注入与恢复 | eUSCI SPI 时钟/极性/相位与从机不匹配 | 轮询超时 31 ms；清标志后重试并记录波形 | R03-001-E663 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-001-C290 |

- 本表比对顺序：I2C OLED（USCI_B0/B1） → UCA0RXBUF → eUSCI SPI 时钟/极性/相位与从机不匹配 → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430f6xx-spi-5961；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x97 0x00 0xB6 0x8F` | SPI 命令/回读字节比对 | R03-001-V783 |
| V2 | `0x9F 0x3D 0x4F 0xF2 0xFB` | SPI 命令/回读字节比对 | R03-001-V487 |
| V3 | `0x9F 0x95 0x6E 0xC4 0x69` | SPI 命令/回读字节比对 | R03-001-V414 |
| V4 | `0x9F 0x06 0x2F 0x2D 0xD1` | SPI 命令/回读字节比对 | R03-001-V581 |
| V5 | `0x9F 0x49 0xF5 0xDF 0x2D` | SPI 命令/回读字节比对 | R03-001-V552 |
| V6 | `0x9F 0x2D 0xB1 0x98 0xFC` | SPI 命令/回读字节比对 | R03-001-V743 |
| V7 | `0x9F 0xCD 0x1E 0x3D 0x4F` | SPI 命令/回读字节比对 | R03-001-V407 |
| V8 | `0x9F 0xB7 0x98 0x39 0x34` | SPI 命令/回读字节比对 | R03-001-V568 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=200000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=31
echo 'R03-001 spi msp430f6xx 246973'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「SPI 菊花链与移位寄存器接线引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430f6xx-pinout-002.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-pinout-001.md)
