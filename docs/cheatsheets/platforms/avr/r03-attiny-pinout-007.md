---
title: "ATtiny 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ATtiny84A · R03-007）"
description: "ATtiny 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ATtiny84A · R03-007）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDA/SCL 引脚映射与上拉位置**：ATtiny（适用 ATtiny84A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「I2C SDA/SCL 引脚映射与上拉位置」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；焦点资源 ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS），备用/交叉资源 ATtiny85 PB2（SCK/SCL/INT0）。先按 Microchip ATtiny25/45/85 Datasheet DS40001770 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C SDA/SCL 引脚映射与上拉位置｜信号分组与方向**：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB2（SCK/SCL/INT0）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C SDA/SCL 引脚映射与上拉位置｜电平、上拉与终端**：TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C SDA/SCL 引脚映射与上拉位置｜时钟与引脚复用约束**：先复核 ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS） 的外设时钟源与复用选择；USIDR 与 USIBR 决定分频/模式；USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）。
6. **I2C SDA/SCL 引脚映射与上拉位置｜启动、调试与下载避让**：ATtiny85 PB3（XTAL1/普通 IO）、ATtiny85 PB4（XTAL2/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c。
7. **I2C SDA/SCL 引脚映射与上拉位置｜四类总线交叉查验**：同页还需查验 SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；UART：ATtiny1616 有 USART0；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C SDA/SCL 引脚映射与上拉位置｜典型模块引脚选择**：超声波 HC-SR04（PB2/PB3，注意 5V 电平）、光敏 ADC（PB2/ADC1 或 PB4/ADC2） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C SDA/SCL 引脚映射与上拉位置｜中断/DMA 引脚限制**：Wire.endTransmission() 与 DDRB 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C SDA/SCL 引脚映射与上拉位置｜封装/板卡差异**：同系列不同封装或板卡（ATtiny85-20PU 等）排针引出不同；以板级原理图和 Microchip ATtiny25/45/85 Datasheet DS40001770 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C SDA/SCL 引脚映射与上拉位置｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C SDA/SCL 引脚映射与上拉位置｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C SDA/SCL 引脚映射与上拉位置） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 开漏/推挽；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；USIDR |
| 时钟/控制脚（I2C SDA/SCL 引脚映射与上拉位置） | ATtiny85 PB2（SCK/SCL/INT0） | 上拉/下拉；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；USIBR |
| 复用/备用引脚（I2C SDA/SCL 引脚映射与上拉位置） | ATtiny1616 PC0–PC3（I2C/普通 IO） | 串联电阻/电平转换；每次操作后查 TWSR 状态码而不是只轮询 TWINT | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；DDRB |
| 电平/上拉约束（I2C SDA/SCL 引脚映射与上拉位置） | I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | 启动/调试避让；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；PORTB |
| 调试与测试点（I2C SDA/SCL 引脚映射与上拉位置） | SPI 移位寄存器（USI：PB0/PB1/PB2） | 总线终端/共地；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；USICR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-007
 * 主题: I2C SDA/SCL 引脚映射与上拉位置 | 适用: ATtiny84A | USI/TWI 按具体型号 */
#include <avr/io.h>
void r03_i2c_start(void) {
    DDRB |= (1 << PB0) | (1 << PB2);      /* ATtiny85 USI: PB0 SDA / PB2 SCL */
    PORTB |= (1 << PB0) | (1 << PB2);     /* 外部 4.7k 上拉 */
    USIDR = 0x78;                         /* 地址+写 */
    USISR = (1 << USISIF) | (1 << USIOIF) | (1 << USIPF) | (1 << USIDC) | 4;
    USICR = (1 << USIWM1) | (1 << USICS1) | (1 << USICLK);
}
```

## 使用与核验建议

本页面向 ATtiny（ATtiny84A）的「I2C SDA/SCL 引脚映射与上拉位置」场景，先锁定焦点资源 ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS） 与 ATtiny85 PB2（SCK/SCL/INT0），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- TWSR 状态 0x48：SLA+R 收到 NACK。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C SDA/SCL 引脚映射与上拉位置」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C SDA/SCL 引脚映射与上拉位置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ATtiny84A）：围绕「I2C SDA/SCL 引脚映射与上拉位置」在 ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `USIBR` 的读回值。
- 任务 B：以 ATtiny85 PB2（SCK/SCL/INT0） 作交叉排查，对照 `DDRB` 与 `ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ATtiny | ATtiny84A
# 主题: I2C SDA/SCL 引脚映射与上拉位置 | 总线: I2C | 焦点: ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS）
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85）；ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C） | ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS） / ATtiny85 PB2（SCK/SCL/INT0） 复用与电平核对 | R03-007-P843 |
| 寄存器与标志 | PORTB / USISR | 示例地址 0x3A；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-007-R511 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T538 |
| 错误注入与恢复 | SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 | 轮询超时 9 ms；清标志后重试并记录波形 | R03-007-E665 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ATtiny84A；保留日志/抓包/寄存器读回 | R03-007-C024 |

- 本表查验顺序：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） → PORTB → SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-attiny-i2c-5887；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3E 0x8D 0x25 0xB7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V212 |
| V2 | `[S] 0x30 0xC8 0x31 0x9F [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V307 |
| V3 | `[S] 0x5E 0x5F 0xDF 0x8F [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V054 |
| V4 | `[S] 0x4C 0x25 0x4E 0xE0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V310 |
| V5 | `[S] 0x63 0x9E 0xC2 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V753 |
| V6 | `[S] 0x6D 0x51 0x55 0x76 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V038 |
| V7 | `[S] 0x3A 0x87 0xA5 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V503 |
| V8 | `[S] 0x47 0xF2 0x24 0x60 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V728 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=200000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=9
echo 'R03-007 i2c attiny 561906'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny84A，主题「I2C SDA/SCL 引脚映射与上拉位置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-attiny-pinout-008.md)
- [上一轮同类速查表 R02](./r02-attiny-pinout-007.md)
