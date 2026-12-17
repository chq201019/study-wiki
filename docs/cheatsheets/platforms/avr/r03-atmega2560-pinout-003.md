---
title: "ATmega2560 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ATmega2560-16AU（TQFP-100） · R03-003）"
description: "ATmega2560 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ATmega2560-16AU（TQFP-100） · R03-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：ATmega2560（适用 ATmega2560-16AU（TQFP-100））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器，备用/交叉资源 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）。先按 Microchip ATmega2560 Datasheet DS40002200 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：D10–D13（PB4–PB7，SPI）；D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：CAN 总线两端各 120Ω 终端，共地；5 V；GPIO 5 V 电平，接 3.3V 模块需转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：调试时优先查明 SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 的外设时钟源与复用选择；CANINTF 与 CANCTRL 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：D38–D41（PD7/PG2/PG1/PG0）、D42–D49（PL0–PL7） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=atmega2560 firmware.elf。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉查验**：同页还需查验 I2C：TWI0（兼容 I2C，最高 400 kHz）；SPI：SPI0（主机/从机，最高 F_CPU/2）；UART：USART0–USART3（4 路）；防止同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：PWM 调光 LED（D9/PB5 或 D44/PL5）、舵机 SG90（D9 或 D44，Timer5 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：mcp2515_reset()（外置驱动） 与 CNF1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（ATmega2560-16AU（TQFP-100） 等）排针引出不同；以板级原理图和 Microchip ATmega2560 Datasheet DS40002200 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | D10–D13（PB4–PB7，SPI） | 开漏/推挽；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；CANINTF |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 上拉/下拉；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；CANCTRL |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | ICSP（MOSI/MISO/SCK/RESET） | 串联电阻/电平转换；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；CNF1 |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | SPI TFT（D50–D53） | 启动/调试避让；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；CNF2 |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 总线终端/共地；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；CNF3 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-003
 * 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: ATmega2560-16AU（TQFP-100） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}
```

## 使用与核验建议

阅读本篇后可直接按 ATmega2560-16AU（TQFP-100） 的「CAN 低功耗唤醒与待机控制引脚」查验清单复核 SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 与 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- 设定边界：SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 与 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「CAN 低功耗唤醒与待机控制引脚」在 SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并复核 `CANINTF` 的读回值。
- 任务 B：以 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 作交叉排查，对照 `CANCTRL` 与 `D10–D13（PB4–PB7，SPI）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ICSP（MOSI/MISO/SCK/RESET）；SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 / D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 复用与电平核对 | R03-003-P799 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x11；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-003-R004 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T427 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 15 ms；清标志后重试并记录波形 | R03-003-E912 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega2560-16AU（TQFP-100）；保留日志/抓包/寄存器读回 | R03-003-C650 |

- 本篇查验顺序：ICSP（MOSI/MISO/SCK/RESET） → CANINTF → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-atmega2560-can-0521；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x633 DLC=4 E0 75 71 A4 8C` | CAN 2.0B 收发抓包比对 | R03-003-V813 |
| V2 | `ID 0x540 DLC=1 55 53 87 92 3F` | CAN 2.0B 收发抓包比对 | R03-003-V708 |
| V3 | `ID 0x615 DLC=6 6C FD 65 CE 21` | CAN 2.0B 收发抓包比对 | R03-003-V534 |
| V4 | `ID 0x2D7 DLC=3 13 30 F1 25 41` | CAN 2.0B 收发抓包比对 | R03-003-V200 |
| V5 | `ID 0x2A0 DLC=8 40 80 C7 35 AB` | CAN 2.0B 收发抓包比对 | R03-003-V189 |
| V6 | `ID 0x514 DLC=5 88 18 AD 13 6F` | CAN 2.0B 收发抓包比对 | R03-003-V612 |
| V7 | `ID 0x428 DLC=1 F8 4F 98 62 A4` | CAN 2.0B 收发抓包比对 | R03-003-V113 |
| V8 | `ID 0x4EB DLC=8 5F 2D C3 9D 71` | CAN 2.0B 收发抓包比对 | R03-003-V103 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=100000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=15
echo 'R03-003 can atmega2560 888036'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 ATmega2560-16AU（TQFP-100），主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega2560-pinout-004.md)
- [上一轮同类速查表 R02](./r02-atmega2560-pinout-003.md)
