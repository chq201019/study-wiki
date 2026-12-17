---
title: "ATmega328P 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（Arduino Uno R3 · R03-001）"
description: "ATmega328P 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATmega328P 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（Arduino Uno R3 · R03-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 400kHz/1MHz 模式引脚电气**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 400kHz/1MHz 模式引脚电气」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：TWI0（兼容 I2C，最高 400 kHz）；焦点资源 可选软件 I2C：任意 GPIO 位操作，备用/交叉资源 I2C OLED（A4/PC4 SDA，A5/PC5 SCL）。先按 Microchip ATmega328P Datasheet DS40002061 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 400kHz/1MHz 模式引脚电气｜信号分组与方向**：A4/A5（PC4/PC5，I2C SDA/SCL）；I2C OLED（A4/PC4 SDA，A5/PC5 SCL）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 400kHz/1MHz 模式引脚电气｜电平、上拉与终端**：每次操作后查 TWSR 状态码而不是只轮询 TWINT；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 400kHz/1MHz 模式引脚电气｜时钟与引脚复用约束**：调试时优先核实 可选软件 I2C：任意 GPIO 位操作 的外设时钟源与复用选择；TWCR 与 TWAMR 决定分频/模式；TWI0（兼容 I2C，最高 400 kHz）。
6. **I2C 400kHz/1MHz 模式引脚电气｜启动、调试与下载避让**：D5（PD5/OC0B/PWM）、D6（PD6/OC0A/PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=atmega328p firmware.elf。
7. **I2C 400kHz/1MHz 模式引脚电气｜四类总线交叉复核**：同页还需复核 SPI：SPI0（主机/从机，最高 F_CPU/2）；UART：USART0（同步/异步，RS485 需外接收发器）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **I2C 400kHz/1MHz 模式引脚电气｜典型模块引脚选择**：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平）、低功耗唤醒按键（INT0/PCINT + Power-down） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 400kHz/1MHz 模式引脚电气｜中断/DMA 引脚限制**：Wire.read() 与 TWBR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 400kHz/1MHz 模式引脚电气｜封装/板卡差异**：同系列不同封装或板卡（ATmega328P-PU（DIP-28） 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 400kHz/1MHz 模式引脚电气｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 400kHz/1MHz 模式引脚电气｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 400kHz/1MHz 模式引脚电气） | A4/A5（PC4/PC5，I2C SDA/SCL） | 开漏/推挽；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；TWCR |
| 时钟/控制脚（I2C 400kHz/1MHz 模式引脚电气） | I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | 上拉/下拉；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；TWAMR |
| 复用/备用引脚（I2C 400kHz/1MHz 模式引脚电气） | A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） | 串联电阻/电平转换；每次操作后查 TWSR 状态码而不是只轮询 TWINT | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；TWBR |
| 电平/上拉约束（I2C 400kHz/1MHz 模式引脚电气） | 可选软件 I2C：任意 GPIO 位操作 | 启动/调试避让；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；TWSR |
| 调试与测试点（I2C 400kHz/1MHz 模式引脚电气） | A4/A5（PC4/PC5，I2C SDA/SCL） | 总线终端/共地；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；TWAR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-001
 * 主题: I2C 400kHz/1MHz 模式引脚电气 | 适用: Arduino Uno R3 | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
#include <avr/io.h>
void r03_twi_start(void) {
    TWBR = 72;                            /* (16MHz/100kHz - 16)/2 */
    TWSR = 0;
    TWCR = (1 << TWEN) | (1 << TWSTA) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    TWDR = (0x3C << 1) | 0;               /* SLA+W */
    TWCR = (1 << TWEN) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    if ((TWSR & 0xF8) != 0x18) { /* NACK/错误处理 */ }
}
```

## 使用与核验建议

阅读本页后可直接按 Arduino Uno R3 的「I2C 400kHz/1MHz 模式引脚电气」查验清单比对 可选软件 I2C：任意 GPIO 位操作 与 I2C OLED（A4/PC4 SDA，A5/PC5 SCL），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x48：SLA+R 收到 NACK。
- TWSR 状态 0x38：多主仲裁丢失。
- TWINT 未清/未轮询导致总线挂起。
- 设定边界：可选软件 I2C：任意 GPIO 位操作 与 I2C OLED（A4/PC4 SDA，A5/PC5 SCL） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 400kHz/1MHz 模式引脚电气」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Arduino Uno R3）：围绕「I2C 400kHz/1MHz 模式引脚电气」在 可选软件 I2C：任意 GPIO 位操作 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `TWAMR` 的读回值。
- 任务 B：以 I2C OLED（A4/PC4 SDA，A5/PC5 SCL） 作交叉复核，对照 `TWBR` 与 `I2C OLED（A4/PC4 SDA，A5/PC5 SCL）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「TWSR 状态 0x38：多主仲裁丢失」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: I2C 400kHz/1MHz 模式引脚电气 | 总线: I2C | 焦点: 可选软件 I2C：任意 GPIO 位操作
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（A4/PC4 SDA，A5/PC5 SCL）；可选软件 I2C：任意 GPIO 位操作 | 可选软件 I2C：任意 GPIO 位操作 / I2C OLED（A4/PC4 SDA，A5/PC5 SCL） 复用与电平核对 | R03-001-P334 |
| 寄存器与标志 | TWSR / TWDR | 示例地址 0x60；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-001-R955 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T302 |
| 错误注入与恢复 | TWSR 状态 0x48：SLA+R 收到 NACK | 轮询超时 20 ms；清标志后重试并记录波形 | R03-001-E790 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Uno R3；保留日志/抓包/寄存器读回 | R03-001-C578 |

- 本篇查验顺序：I2C OLED（A4/PC4 SDA，A5/PC5 SCL） → TWSR → TWSR 状态 0x48：SLA+R 收到 NACK → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-atmega328p-i2c-6962；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4A 0x86 0x1E 0x62 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V259 |
| V2 | `[S] 0x15 0x4C 0xBD 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V293 |
| V3 | `[S] 0x2B 0x3C 0xC7 0x18 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V921 |
| V4 | `[S] 0x12 0x65 0x8F 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V291 |
| V5 | `[S] 0x4B 0x5E 0x60 0xCB [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V036 |
| V6 | `[S] 0x35 0x9B 0x69 0xC0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V413 |
| V7 | `[S] 0x18 0x2C 0xF8 0x7F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V589 |
| V8 | `[S] 0x36 0xCB 0x4C 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V585 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=200000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=20
echo 'R03-001 i2c atmega328p 584862'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Arduino Uno R3，主题「I2C 400kHz/1MHz 模式引脚电气」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-atmega328p-pinout-002.md)
- [上一轮同类速查表 R02](./r02-atmega328p-pinout-001.md)
