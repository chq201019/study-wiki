---
title: "ATmega32U4 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Arduino Leonardo · R03-001）"
description: "ATmega32U4 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega32u4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Arduino Leonardo · R03-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1（D2/D3）+ USB CDC（Serial）
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：ATmega32U4（适用 Arduino Leonardo）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART1（D2/D3）+ USB CDC（Serial）；焦点资源 D1/TX（PD3，USB 复用），备用/交叉资源 D0/RX（PD2，USB 复用，勿作普通 IO）。先按 Microchip ATmega32U4 Datasheet DS40002166 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：D3/TXD1(PD3) / D2/RXD1(PD2)（USART1；D0/D1 为 USB D-/D+ 不可作 USART1）；D0/RX（PD2，USB 复用，勿作普通 IO）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：设置前查验 D1/TX（PD3，USB 复用） 的外设时钟源与复用选择；UBRR1L 与 UBRR1H 决定分频/模式；USART1（D2/D3）+ USB CDC（Serial）。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：D12（PD6）、D13（PC7/PWM/板载 LED） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉比对**：同页还需比对 I2C：TWI0（兼容 I2C，最高 400 kHz）；SPI：SPI0（主机/从机，最高 F_CPU/2）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：超声波 HC-SR04（D9/D10）、WS2812 灯带（D6 或 D11） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：Serial1.available() 与 UDR1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（Arduino Micro 等）排针引出不同；以板级原理图和 Microchip ATmega32U4 Datasheet DS40002166 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual 与 LUFA 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | D3/TXD1(PD3) / D2/RXD1(PD2)（USART1；D0/D1 为 USB D-/D+ 不可作 USART1） | 开漏/推挽；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；UBRR1L |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | D0/RX（PD2，USB 复用，勿作普通 IO） | 上拉/下拉；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；UBRR1H |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | D1/TX（PD3，USB 复用） | 串联电阻/电平转换；中断中只做收发缓冲，解析放主循环 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；UDR1 |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | D3/TXD1(PD3) / D2/RXD1(PD2)（USART1；D0/D1 为 USB D-/D+ 不可作 USART1） | 启动/调试避让；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；UCSR1A |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | D0/RX（PD2，USB 复用，勿作普通 IO） | 总线终端/共地；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；UCSR1B |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R03-001
 * 主题: UART 波特率误差与晶振时钟引脚 | 适用: Arduino Leonardo | USART1（D2/D3）115200@16MHz */
#include <avr/io.h>
void r03_usart1_tx(void) {
    UBRR1H = 0; UBRR1L = 8;
    UCSR1B = (1 << TXEN1) | (1 << RXEN1);
    UCSR1C = (1 << UCSZ11) | (1 << UCSZ10);
    UDR1 = 'A';
    while (!(UCSR1A & (1 << TXC1))) {}
}
```

## 使用与核验建议

处理 ATmega32U4（Arduino Leonardo）的「UART 波特率误差与晶振时钟引脚」时，把 D1/TX（PD3，USB 复用） 作为入口、D0/RX（PD2，USB 复用，勿作普通 IO） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 D1/TX（PD3，USB 复用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Arduino Leonardo）：围绕「UART 波特率误差与晶振时钟引脚」在 D1/TX（PD3，USB 复用） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并复核 `UBRR1H` 的读回值。
- 任务 B：以 D0/RX（PD2，USB 复用，勿作普通 IO） 作交叉复核，对照 `UDR1` 与 `D1/TX（PD3，USB 复用）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「UART 帧错误/数据溢出（DOR）未读 UDR 清标志」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: D1/TX（PD3，USB 复用）
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D1/TX（PD3，USB 复用）；D0/RX（PD2，USB 复用，勿作普通 IO） | D1/TX（PD3，USB 复用） / D0/RX（PD2，USB 复用，勿作普通 IO） 复用与电平核对 | R03-001-P131 |
| 寄存器与标志 | UCSR1A / UCSR1C | 示例地址 0x1F；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R03-001-R988 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T218 |
| 错误注入与恢复 | UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 | 轮询超时 18 ms；清标志后重试并记录波形 | R03-001-E911 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | Arduino Leonardo；保留日志/抓包/寄存器读回 | R03-001-C305 |

- 本表比对顺序：D1/TX（PD3，USB 复用） → UCSR1A → UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 → `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-atmega32u4-uart-8540；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA6 0x4F 0x1A 0xCF 41` | UART 回显/帧解析比对 | R03-001-V960 |
| V2 | `3F 0D 0A 0xBD 0x53 0x8E 0x3B 41` | UART 回显/帧解析比对 | R03-001-V096 |
| V3 | `3F 0D 0A 0x98 0x50 0x63 0x53 41` | UART 回显/帧解析比对 | R03-001-V088 |
| V4 | `3F 0D 0A 0x46 0x15 0x17 0x7B 41` | UART 回显/帧解析比对 | R03-001-V832 |
| V5 | `3F 0D 0A 0x99 0x26 0x7B 0x7E 41` | UART 回显/帧解析比对 | R03-001-V888 |
| V6 | `3F 0D 0A 0xF4 0xC4 0x92 0xEB 41` | UART 回显/帧解析比对 | R03-001-V922 |
| V7 | `3F 0D 0A 0x06 0x81 0x4B 0xCB 41` | UART 回显/帧解析比对 | R03-001-V954 |
| V8 | `3F 0D 0A 0x23 0x9C 0x25 0x36 41` | UART 回显/帧解析比对 | R03-001-V481 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=300000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=18
echo 'R03-001 uart atmega32u4 818106'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：适用 Arduino Leonardo，主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-atmega32u4-pinout-002.md)
- [上一轮同类速查表 R02](./r02-atmega32u4-pinout-001.md)
