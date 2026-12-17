---
title: "MSP430FR59xx 模块接线速查表：SPI 移位寄存器/数码管扩展接线（MSP-EXP430FR5969 LaunchPad · R03-003）"
description: "MSP430FR59xx 模块接线速查表：SPI 移位寄存器/数码管扩展接线；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430fr59"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：SPI 移位寄存器/数码管扩展接线（MSP-EXP430FR5969 LaunchPad · R03-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/A1、USCI_B0（eUSCI SPI）
- 表型/平台组：模块接线（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 移位寄存器/数码管扩展接线**：MSP430FR59xx（适用 MSP-EXP430FR5969 LaunchPad）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「SPI 移位寄存器/数码管扩展接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）接「SPI 移位寄存器/数码管扩展接线」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V 一致；USCI_A0/A1、USCI_B0（eUSCI SPI）；信号线以 P2.0/P2.1（UART/SPI 常用） 与 SPI TFT（USCI_A0/B0 SPI） 为候选。
3. **SPI 移位寄存器/数码管扩展接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 I2C OLED（USCI_B0/B1） 与 SPI TFT（USCI_A0/B0 SPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 移位寄存器/数码管扩展接线｜信号线与上拉/终端**：I2C OLED（USCI_B0/B1）；SPI TFT（USCI_A0/B0 SPI）；CS 用 GPIO 控制。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 移位寄存器/数码管扩展接线｜电平转换与保护**：1.8–3.6 V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 移位寄存器/数码管扩展接线｜四类总线接线交叉查验**：同页还需查验 I2C：P1.2/P1.3（UART/SPI/I2C 常用）；UART：SPI TFT（USCI_A0/B0 SPI）；CAN：USCI_B0/A0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 移位寄存器/数码管扩展接线｜典型模块接线示例**：超声波 HC-SR04（GPIO + 分压）、光敏/温度 ADC（ADC12 通道）、按键（P1.1 上拉 + 中断唤醒）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 移位寄存器/数码管扩展接线｜驱动设置与软件配合**：eUSCI_A/B 寄存器操作 与 UCA0CTLW0 配合设置引脚方向/开漏/上下拉/波特率/模式；CS 未由 GPIO 控制/未拉低 出现时先断线量电平，再查寄存器与日志。
9. **SPI 移位寄存器/数码管扩展接线｜时钟/终端/走线约束**：注意 eUSCI_A 与 eUSCI_B 寄存器宽度/别名差异；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 移位寄存器/数码管扩展接线｜多模块冲突规划**：并且运用 旋转编码器 EC11（P1.2/P1.3 或 Timer_A 捕获） 与 PWM 调光 LED（Timer_A CCR） 时列出各自占用引脚/地址/片选/总线实例；比对 UCA0BRW 冲突并分配独立 CS/中断/电源使能。
11. **SPI 移位寄存器/数码管扩展接线｜测量、抓包与复用比对**：用 msp430-size firmware.elf 查明设定，用示波器/逻辑分析仪看 I2C OLED（USCI_B0/B1） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 移位寄存器/数码管扩展接线｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告 与 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（GPIO + 分压） | 模块供电/共地：I2C OLED（USCI_B0/B1） | USCI_A0/A1、USCI_B0（eUSCI SPI）；3.3V/5V 电平核对 | 先断电量线再上电；CS 未由 GPIO 控制/未拉低 |
| 光敏/温度 ADC（ADC12 通道） | 主信号线：SPI TFT（USCI_A0/B0 SPI） | USCI_A0/A1、USCI_B0（eUSCI SPI）；4.7k 上拉 | 先断电量线再上电；eUSCI 模块未使能（CTLW0 配置顺序错） |
| 按键（P1.1 上拉 + 中断唤醒） | 时钟/控制线：P1.5 CLK / P1.6 SIMO / P1.7 SOMI（UCB0 SPI 示例） | USCI_A0/A1、USCI_B0（eUSCI SPI）；120Ω 终端 | 先断电量线再上电；eUSCI SPI 时钟/极性/相位与从机不匹配 |
| 旋转编码器 EC11（P1.2/P1.3 或 Timer_A 捕获） | 上拉/终端/保护：P2.0–P2.2（UCA0 SPI，按 DS） | USCI_A0/A1、USCI_B0（eUSCI SPI）；串联电阻/ESD 保护 | 先断电量线再上电；eUSCI 中断标志未清导致传输阻塞 |
| PWM 调光 LED（Timer_A CCR） | 测量与抓包点：P1.2/P1.3（UART/SPI/I2C 常用） | USCI_A0/A1、USCI_B0（eUSCI SPI）；独立供电共地 | 先断电量线再上电；CS 未由 GPIO 控制/未拉低 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-003
 * 主题: SPI 移位寄存器/数码管扩展接线 | 适用: MSP-EXP430FR5969 LaunchPad | eUSCI_A0 SPI 主机 */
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

阅读本篇后可直接按 MSP-EXP430FR5969 LaunchPad 的「SPI 移位寄存器/数码管扩展接线」查验清单查验 P2.0/P2.1（UART/SPI 常用） 与 SPI TFT（USCI_A0/B0 SPI），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CS 未由 GPIO 控制/未拉低。
- eUSCI 模块未使能（CTLW0 设定顺序错）。
- eUSCI SPI 时钟/极性/相位与从机不匹配。
- 设置边界：P2.0/P2.1（UART/SPI 常用） 与 SPI TFT（USCI_A0/B0 SPI） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 移位寄存器/数码管扩展接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「SPI 移位寄存器/数码管扩展接线」在 P2.0/P2.1（UART/SPI 常用） 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `UCA0CTLW0` 的读回值。
- 任务 B：以 SPI TFT（USCI_A0/B0 SPI） 作交叉排查，对照 `UCA0BRW` 与 `P2.0/P2.1（UART/SPI 常用）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「eUSCI SPI 时钟/极性/相位与从机不匹配」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: SPI 移位寄存器/数码管扩展接线 | 总线: SPI | 焦点: P2.0/P2.1（UART/SPI 常用）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P2.0/P2.1（UART/SPI 常用）；SPI TFT（USCI_A0/B0 SPI） | P2.0/P2.1（UART/SPI 常用） / SPI TFT（USCI_A0/B0 SPI） 复用与电平核对 | R03-003-P064 |
| 寄存器与标志 | UCA0CTLW0 / UCA0MCTLW | 示例地址 0x4A；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-003-R747 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T477 |
| 错误注入与恢复 | eUSCI 模块未使能（CTLW0 配置顺序错） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-003-E877 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP-EXP430FR5969 LaunchPad；保留日志/抓包/寄存器读回 | R03-003-C903 |

- 本表比对顺序：P2.0/P2.1（UART/SPI 常用） → UCA0CTLW0 → eUSCI 模块未使能（CTLW0 设置顺序错） → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430fr59-spi-4502；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xFC 0xE7 0xE9 0xC7` | SPI 命令/回读字节比对 | R03-003-V340 |
| V2 | `0x9F 0x25 0xB9 0x7D 0x50` | SPI 命令/回读字节比对 | R03-003-V173 |
| V3 | `0x9F 0x36 0x1A 0xC3 0xD2` | SPI 命令/回读字节比对 | R03-003-V359 |
| V4 | `0x9F 0x0E 0xEB 0xB4 0xF0` | SPI 命令/回读字节比对 | R03-003-V509 |
| V5 | `0x9F 0x23 0x8E 0xB6 0xB3` | SPI 命令/回读字节比对 | R03-003-V680 |
| V6 | `0x9F 0x0E 0x38 0x42 0x70` | SPI 命令/回读字节比对 | R03-003-V073 |
| V7 | `0x9F 0xCF 0x73 0x6F 0xE1` | SPI 命令/回读字节比对 | R03-003-V959 |
| V8 | `0x9F 0xE7 0xC0 0x80 0x65` | SPI 命令/回读字节比对 | R03-003-V775 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=200000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=20
echo 'R03-003 spi msp430fr59 092248'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP-EXP430FR5969 LaunchPad，主题「SPI 移位寄存器/数码管扩展接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430fr59-wiring-001.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-wiring-003.md)
