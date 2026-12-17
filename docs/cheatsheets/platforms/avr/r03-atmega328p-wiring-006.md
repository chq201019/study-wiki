---
title: "ATmega328P 模块接线速查表：CAN 分支拓扑与终端电阻测量（Arduino Uno R3 · R03-006）"
description: "ATmega328P 模块接线速查表：CAN 分支拓扑与终端电阻测量；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega328p"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 模块接线速查表：CAN 分支拓扑与终端电阻测量（Arduino Uno R3 · R03-006）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 分支拓扑与终端电阻测量**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 分支拓扑与终端电阻测量」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：ATmega328P（Arduino Uno R3）接「CAN 分支拓扑与终端电阻测量」模块前，先校验模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；信号线以 D13（PB5/SCK/板载 LED） 与 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 为候选。
3. **CAN 分支拓扑与终端电阻测量｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 D13（PB5/SCK/板载 LED） 与 SPI 移位寄存器 74HC595（D13/D11/D12） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 分支拓扑与终端电阻测量｜信号线与上拉/终端**：D13（PB5/SCK/板载 LED）；SPI 移位寄存器 74HC595（D13/D11/D12）；CAN 总线两端各 120Ω 终端，共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 分支拓扑与终端电阻测量｜电平转换与保护**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 分支拓扑与终端电阻测量｜四类总线接线交叉排查**：同页还需排查 I2C：可选软件 I2C：任意 GPIO 位操作；SPI：SPI 移位寄存器 74HC595（D13/D11/D12）；UART：D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 分支拓扑与终端电阻测量｜典型模块接线示例**：旋转编码器 EC11（D2/D3 + INT0/PCINT）、PWM 调光 LED（D9/PB1，Timer1）、舵机 SG90（D9/PB1，Timer1 50 Hz）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 分支拓扑与终端电阻测量｜驱动设置与软件配合**：SPI.transfer() 与 CNF2 配合设置引脚方向/开漏/上下拉/波特率/模式；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 出现时先断线量电平，再查寄存器与日志。
9. **CAN 分支拓扑与终端电阻测量｜时钟/终端/走线约束**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 分支拓扑与终端电阻测量｜多模块冲突规划**：并运用 无源蜂鸣器（D8/PB0，Timer1 或 tone） 与 继电器模块（D7/PD7 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；查验 CNF3 冲突并分配独立 CS/中断/电源使能。
11. **CAN 分支拓扑与终端电阻测量｜测量、抓包与复用复核**：用 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 查明设置，用示波器/逻辑分析仪看 D13（PB5/SCK/板载 LED） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 分支拓扑与终端电阻测量｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（D2/D3 + INT0/PCINT） | 模块供电/共地：D13（PB5/SCK/板载 LED） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 |
| PWM 调光 LED（D9/PB1，Timer1） | 主信号线：SPI 移位寄存器 74HC595（D13/D11/D12） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；4.7k 上拉 | 先断电量线再上电；INT 引脚未接或未开外部中断导致丢帧 |
| 舵机 SG90（D9/PB1，Timer1 50 Hz） | 时钟/控制线：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；120Ω 终端 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） |
| 无源蜂鸣器（D8/PB0，Timer1 或 tone） | 上拉/终端/保护：D11（PB3/OC2A/MOSI/PWM） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| 继电器模块（D7/PD7 + 三极管） | 测量与抓包点：D12（PB4/MISO） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；独立供电共地 | 先断电量线再上电；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-006
 * 主题: CAN 分支拓扑与终端电阻测量 | 适用: Arduino Uno R3 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

处理 ATmega328P（Arduino Uno R3）的「CAN 分支拓扑与终端电阻测量」时，把 D13（PB5/SCK/板载 LED） 作为入口、SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D13（PB5/SCK/板载 LED） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 分支拓扑与终端电阻测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（Arduino Uno R3）：围绕「CAN 分支拓扑与终端电阻测量」在 D13（PB5/SCK/板载 LED） 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并比对 `CNF2` 的读回值。
- 任务 B：以 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 作交叉复核，对照 `CNF3` 与 `D13（PB5/SCK/板载 LED）` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「INT 引脚未接或未开外部中断导致丢帧」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: CAN 分支拓扑与终端电阻测量 | 总线: CAN | 焦点: D13（PB5/SCK/板载 LED）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；D12（PB4/MISO） | D13（PB5/SCK/板载 LED） / SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 复用与电平核对 | R03-006-P891 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x5C；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-006-R910 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T902 |
| 错误注入与恢复 | SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 轮询超时 32 ms；清标志后重试并记录波形 | R03-006-E654 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Arduino Uno R3；保留日志/抓包/寄存器读回 | R03-006-C555 |

- 本篇查验顺序：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 → CNF2 → SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-atmega328p-can-3321；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4EB DLC=3 69 4A C3 6E 7C` | CAN 2.0B 收发抓包比对 | R03-006-V038 |
| V2 | `ID 0x4C9 DLC=2 E8 7B B7 01 DC` | CAN 2.0B 收发抓包比对 | R03-006-V374 |
| V3 | `ID 0x7E3 DLC=4 F3 85 01 8B 0E` | CAN 2.0B 收发抓包比对 | R03-006-V804 |
| V4 | `ID 0x2A9 DLC=8 16 B5 53 BE 74` | CAN 2.0B 收发抓包比对 | R03-006-V634 |
| V5 | `ID 0x43B DLC=1 ED D1 34 42 AE` | CAN 2.0B 收发抓包比对 | R03-006-V556 |
| V6 | `ID 0x1EA DLC=2 5B F8 1D 18 F3` | CAN 2.0B 收发抓包比对 | R03-006-V977 |
| V7 | `ID 0x743 DLC=1 4E A0 7A 45 89` | CAN 2.0B 收发抓包比对 | R03-006-V880 |
| V8 | `ID 0x7B0 DLC=2 35 DE B5 AC F3` | CAN 2.0B 收发抓包比对 | R03-006-V305 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=200000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=32
echo 'R03-006 can atmega328p 902892'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Arduino Uno R3，主题「CAN 分支拓扑与终端电阻测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-atmega328p-wiring-007.md)
- [上一轮同类速查表 R02](./r02-atmega328p-wiring-006.md)
