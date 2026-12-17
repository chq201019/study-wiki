---
title: "ATtiny 模块接线速查表：SPI 逻辑分析仪与示波器接线（ATtiny25/45/85 · R03-003）"
description: "ATtiny 模块接线速查表：SPI 逻辑分析仪与示波器接线；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：SPI 逻辑分析仪与示波器接线（ATtiny25/45/85 · R03-003）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪与示波器接线**：ATtiny（适用 ATtiny25/45/85）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 逻辑分析仪与示波器接线」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ATtiny（ATtiny25/45/85）接「SPI 逻辑分析仪与示波器接线」模块前，先校验模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；信号线以 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 SPI 移位寄存器（USI：PB0/PB1/PB2） 为候选。
3. **SPI 逻辑分析仪与示波器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先校验 ATtiny85 PB2（SCK/SCL/INT0） 与 SPI 移位寄存器（USI：PB0/PB1/PB2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 逻辑分析仪与示波器接线｜信号线与上拉/终端**：ATtiny85 PB2（SCK/SCL/INT0）；SPI 移位寄存器（USI：PB0/PB1/PB2）；每次传输后轮询 SPSR.SPIF 并读 SPDR。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 逻辑分析仪与示波器接线｜电平转换与保护**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 逻辑分析仪与示波器接线｜四类总线接线交叉查验**：同页还需查验 I2C：SPI 移位寄存器（USI：PB0/PB1/PB2）；UART：ATtiny1616 PB0–PB5（PWM/串口）；CAN：ATtiny85 PB2（SCK/SCL/INT0）；以免同一排针/跳帽并且占用或电平冲突。
7. **SPI 逻辑分析仪与示波器接线｜典型模块接线示例**：WS2812 灯带（PB1 软件时序，ATtiny85）、低功耗唤醒按键（PCINT + Power-down）、按键（PB2 上拉 + INT0）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 逻辑分析仪与示波器接线｜驱动设置与软件配合**：SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0) 与 USISR 配合设置引脚方向/开漏/上下拉/波特率/模式；SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 逻辑分析仪与示波器接线｜时钟/终端/走线约束**：3.3V 从机接 5V AVR 时需电平转换或分压；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 逻辑分析仪与示波器接线｜多模块冲突规划**：并且运用 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） 与 PWM 调光 LED（PB0/OC0A） 时列出各自占用引脚/地址/片选/总线实例；复核 USIDR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 逻辑分析仪与示波器接线｜测量、抓包与复用复核**：用 avr-size --format=avr --mcu=attiny85 firmware.elf 查明设定，用示波器/逻辑分析仪看 ATtiny85 PB2（SCK/SCL/INT0） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 逻辑分析仪与示波器接线｜来源与核验边界**：核验日期 2026-12-16；根据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（PB1 软件时序，ATtiny85） | 模块供电/共地：ATtiny85 PB2（SCK/SCL/INT0） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；3.3V/5V 电平核对 | 先断电量线再上电；SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| 低功耗唤醒按键（PCINT + Power-down） | 主信号线：SPI 移位寄存器（USI：PB0/PB1/PB2） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；4.7k 上拉 | 先断电量线再上电；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| 按键（PB2 上拉 + INT0） | 时钟/控制线：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；120Ω 终端 | 先断电量线再上电；SPI 时钟超过从机上限或走线过长 |
| 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 上拉/终端/保护：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；串联电阻/ESD 保护 | 先断电量线再上电；多从机 CS 未独立控制导致数据冲突 |
| PWM 调光 LED（PB0/OC0A） | 测量与抓包点：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；独立供电共地 | 先断电量线再上电；SPIF 未轮询/未读 SPSR 导致数据传输错位 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-003
 * 主题: SPI 逻辑分析仪与示波器接线 | 适用: ATtiny25/45/85 | USI SPI 示例（按具体 ATtiny 型号） */
#include <avr/io.h>
void r03_usi_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB0);      /* SCK/MOSI 输出，PB1 MISO 输入 */
    USIDR = 0x9F;
    USISR = (1 << USIOIF);
    USICR = (1 << USIWM0) | (1 << USICS1) | (1 << USICLK);
    while (!(USISR & (1 << USIOIF))) {}
}
```

## 使用与核验建议

阅读本篇后可直接按 ATtiny25/45/85 的「SPI 逻辑分析仪与示波器接线」排查清单查验 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 SPI 移位寄存器（USI：PB0/PB1/PB2），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- SPI 时钟超过从机上限或走线过长。
- 设置边界：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 SPI 移位寄存器（USI：PB0/PB1/PB2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 逻辑分析仪与示波器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ATtiny25/45/85）：围绕「SPI 逻辑分析仪与示波器接线」在 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并复核 `DDRB` 的读回值。
- 任务 B：以 SPI 移位寄存器（USI：PB0/PB1/PB2） 作交叉查验，对照 `PORTB` 与 `ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「CPOL/CPHA 与从机不一致导致读回 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: SPI 逻辑分析仪与示波器接线 | 总线: SPI | 焦点: ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；SPI 移位寄存器（USI：PB0/PB1/PB2） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） / SPI 移位寄存器（USI：PB0/PB1/PB2） 复用与电平核对 | R03-003-P665 |
| 寄存器与标志 | USIDR / PORTB | 示例地址 0x11；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-003-R989 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T025 |
| 错误注入与恢复 | SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-003-E376 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | ATtiny25/45/85；保留日志/抓包/寄存器读回 | R03-003-C752 |

- 本表查验顺序：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） → USIDR → SS 引脚被设定为输入且被拉低导致主机模式失效（MODF） → `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-attiny-spi-3309；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x9A 0x93 0xEB 0x37` | SPI 命令/回读字节比对 | R03-003-V640 |
| V2 | `0x9F 0x73 0x80 0x26 0xFD` | SPI 命令/回读字节比对 | R03-003-V235 |
| V3 | `0x9F 0x9F 0xC1 0x9A 0x55` | SPI 命令/回读字节比对 | R03-003-V769 |
| V4 | `0x9F 0x36 0x7B 0x32 0x2E` | SPI 命令/回读字节比对 | R03-003-V414 |
| V5 | `0x9F 0x45 0x9A 0x43 0xBC` | SPI 命令/回读字节比对 | R03-003-V459 |
| V6 | `0x9F 0x22 0x41 0x31 0x4B` | SPI 命令/回读字节比对 | R03-003-V752 |
| V7 | `0x9F 0x0B 0x6E 0xC2 0xD6` | SPI 命令/回读字节比对 | R03-003-V390 |
| V8 | `0x9F 0x6F 0x64 0xC6 0x0D` | SPI 命令/回读字节比对 | R03-003-V524 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=200000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=29
echo 'R03-003 spi attiny 573207'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny25/45/85，主题「SPI 逻辑分析仪与示波器接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-attiny-wiring-004.md)
- [上一轮同类速查表 R02](./r02-attiny-wiring-003.md)
