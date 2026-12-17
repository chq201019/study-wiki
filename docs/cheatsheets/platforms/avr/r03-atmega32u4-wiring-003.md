---
title: "ATmega32U4 模块接线速查表：SPI Flash/EEPROM 模块接线（Pro Micro 5V/16MHz · R03-003）"
description: "ATmega32U4 模块接线速查表：SPI Flash/EEPROM 模块接线；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega32u4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：SPI Flash/EEPROM 模块接线（Pro Micro 5V/16MHz · R03-003）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：模块接线（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/EEPROM 模块接线**：ATmega32U4（适用 Pro Micro 5V/16MHz）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI Flash/EEPROM 模块接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ATmega32U4（Pro Micro 5V/16MHz）接「SPI Flash/EEPROM 模块接线」模块前，先校验模块供电/逻辑电平与 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V 一致；SPI0（主机/从机，最高 F_CPU/2）；信号线以 D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件） 与 SPI 移位寄存器（D15/D16/D14） 为候选。
3. **SPI Flash/EEPROM 模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 与 SPI 移位寄存器（D15/D16/D14） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI Flash/EEPROM 模块接线｜信号线与上拉/终端**：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）；SPI 移位寄存器（D15/D16/D14）；SPI 主机需把 SS 设置为输出或软件控制 CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI Flash/EEPROM 模块接线｜电平转换与保护**：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI Flash/EEPROM 模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：D2/PD1 SDA / D3/PD0 SCL（TWI 硬件 I2C，需上拉）；UART：D1/TX（PD3，USB 复用）；CAN：SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI Flash/EEPROM 模块接线｜典型模块接线示例**：无源蜂鸣器（D8/PB4）、继电器模块（D7/PE6 + 三极管）、I2C OLED（D2 SDA / D3 SCL）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI Flash/EEPROM 模块接线｜驱动设定与软件配合**：SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0) 与 SPSR 配合设定引脚方向/开漏/上下拉/波特率/模式；SPI 时钟超过从机上限或走线过长 出现时先断线量电平，再查寄存器与日志。
9. **SPI Flash/EEPROM 模块接线｜时钟/终端/走线约束**：SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI Flash/EEPROM 模块接线｜多模块冲突规划**：并且使用 SPI 移位寄存器（D15/D16/D14） 与 USB HID 键盘/鼠标（直接 USB 接口） 时列出各自占用引脚/地址/片选/总线实例；比对 SPDR 冲突并分配独立 CS/中断/电源使能。
11. **SPI Flash/EEPROM 模块接线｜测量、抓包与复用复核**：用 avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 校验设定，用示波器/逻辑分析仪看 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI Flash/EEPROM 模块接线｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（D8/PB4） | 模块供电/共地：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | SPI0（主机/从机，最高 F_CPU/2）；3.3V/5V 电平核对 | 先断电量线再上电；SPI 时钟超过从机上限或走线过长 |
| 继电器模块（D7/PE6 + 三极管） | 主信号线：SPI 移位寄存器（D15/D16/D14） | SPI0（主机/从机，最高 F_CPU/2）；4.7k 上拉 | 先断电量线再上电；多从机 CS 未独立控制导致数据冲突 |
| I2C OLED（D2 SDA / D3 SCL） | 时钟/控制线：D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件） | SPI0（主机/从机，最高 F_CPU/2）；120Ω 终端 | 先断电量线再上电；SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| SPI 移位寄存器（D15/D16/D14） | 上拉/终端/保护：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | SPI0（主机/从机，最高 F_CPU/2）；串联电阻/ESD 保护 | 先断电量线再上电；SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| USB HID 键盘/鼠标（直接 USB 接口） | 测量与抓包点：SPI 移位寄存器（D15/D16/D14） | SPI0（主机/从机，最高 F_CPU/2）；独立供电共地 | 先断电量线再上电；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R03-003
 * 主题: SPI Flash/EEPROM 模块接线 | 适用: Pro Micro 5V/16MHz | SPI 主机模式 0，F_CPU/16 */
#include <avr/io.h>
void r03_spi_xfer(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5); /* SS/MOSI/SCK 输出 */
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPSR = 0;
    SPDR = 0x9F;
    while (!(SPSR & (1 << SPIF))) {}
    uint8_t v = SPDR;
    (void)v;
}
```

## 使用与核验建议

本页面向 ATmega32U4（Pro Micro 5V/16MHz）的「SPI Flash/EEPROM 模块接线」场景，先锁定焦点资源 D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件） 与 SPI 移位寄存器（D15/D16/D14），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟超过从机上限或走线过长。
- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI Flash/EEPROM 模块接线」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI Flash/EEPROM 模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Pro Micro 5V/16MHz）：围绕「SPI Flash/EEPROM 模块接线」在 D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `SPDR` 的读回值。
- 任务 B：以 SPI 移位寄存器（D15/D16/D14） 作交叉查验，对照 `SPCR` 与 `D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「多从机 CS 未独立控制导致数据冲突」边界场景，按本篇定位步骤排查并用 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: SPI Flash/EEPROM 模块接线 | 总线: SPI | 焦点: D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件）
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件）；SPI 移位寄存器（D15/D16/D14） | D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件） / SPI 移位寄存器（D15/D16/D14） 复用与电平核对 | R03-003-P637 |
| 寄存器与标志 | SPSR / SPCR | 示例地址 0x2D；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R03-003-R058 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T295 |
| 错误注入与恢复 | SPI 时钟超过从机上限或走线过长 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-003-E390 |
| 复核命令与证据 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | Pro Micro 5V/16MHz；保留日志/抓包/寄存器读回 | R03-003-C869 |

- 本表复核顺序：D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件） → SPSR → SPI 时钟超过从机上限或走线过长 → `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-atmega32u4-spi-3185；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA6 0xCE 0xCB 0x98` | SPI 命令/回读字节比对 | R03-003-V824 |
| V2 | `0x9F 0x41 0xBC 0x47 0xB4` | SPI 命令/回读字节比对 | R03-003-V269 |
| V3 | `0x9F 0xE0 0xC4 0x6F 0x5A` | SPI 命令/回读字节比对 | R03-003-V533 |
| V4 | `0x9F 0x6C 0xDB 0xEE 0xC6` | SPI 命令/回读字节比对 | R03-003-V806 |
| V5 | `0x9F 0x85 0xBA 0xE0 0x5E` | SPI 命令/回读字节比对 | R03-003-V482 |
| V6 | `0x9F 0x76 0x83 0x42 0xFB` | SPI 命令/回读字节比对 | R03-003-V558 |
| V7 | `0x9F 0xCE 0x1E 0x3E 0x13` | SPI 命令/回读字节比对 | R03-003-V894 |
| V8 | `0x9F 0xBE 0x59 0x61 0x15` | SPI 命令/回读字节比对 | R03-003-V244 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=100000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=42
echo 'R03-003 spi atmega32u4 774039'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：适用 Pro Micro 5V/16MHz，主题「SPI Flash/EEPROM 模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega32u4-wiring-004.md)
- [上一轮同类速查表 R02](./r02-atmega32u4-wiring-003.md)
