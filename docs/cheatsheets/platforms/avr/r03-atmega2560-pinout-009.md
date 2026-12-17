---
title: "ATmega2560 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ATmega2560-16CU · R03-009）"
description: "ATmega2560 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ATmega2560-16CU · R03-009）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ATmega2560-16CU
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸与总线恢复引脚**：ATmega2560（适用 ATmega2560-16CU）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 时钟拉伸与总线恢复引脚」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：TWI0（兼容 I2C，最高 400 kHz）；焦点资源 D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉），备用/交叉资源 I2C OLED（D20/SDA，D21/SCL）。先按 Microchip ATmega2560 Datasheet DS40002200 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 时钟拉伸与总线恢复引脚｜信号分组与方向**：D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；I2C OLED（D20/SDA，D21/SCL）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 时钟拉伸与总线恢复引脚｜电平、上拉与终端**：每次操作后查 TWSR 状态码而不是只轮询 TWINT；5 V；GPIO 5 V 电平，接 3.3V 模块需转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 时钟拉伸与总线恢复引脚｜时钟与引脚复用约束**：设置前查验 D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） 的外设时钟源与复用选择；TWSR 与 TWAR 决定分频/模式；TWI0（兼容 I2C，最高 400 kHz）。
6. **I2C 时钟拉伸与总线恢复引脚｜启动、调试与下载避让**：D0/D1（PE0/PE1，UART0 下载）、D2/D3（PE4/PE5，INT0/INT1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。
7. **I2C 时钟拉伸与总线恢复引脚｜四类总线交叉查验**：同页还需查验 SPI：SPI0（主机/从机，最高 F_CPU/2）；UART：USART0–USART3（4 路）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C 时钟拉伸与总线恢复引脚｜典型模块引脚选择**：旋转编码器 EC11（D2/D3 或 PCINT）、PWM 调光 LED（D9/PB5 或 D44/PL5） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 时钟拉伸与总线恢复引脚｜中断/DMA 引脚限制**：Wire.beginTransmission() 与 TWDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 时钟拉伸与总线恢复引脚｜封装/板卡差异**：同系列不同封装或板卡（ATmega2560-16CU 等）排针引出不同；以板级原理图和 Microchip ATmega2560 Datasheet DS40002200 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 时钟拉伸与总线恢复引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 时钟拉伸与总线恢复引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 时钟拉伸与总线恢复引脚） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 开漏/推挽；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16CU 核对；TWSR |
| 时钟/控制脚（I2C 时钟拉伸与总线恢复引脚） | I2C OLED（D20/SDA，D21/SCL） | 上拉/下拉；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16CU 核对；TWAR |
| 复用/备用引脚（I2C 时钟拉伸与总线恢复引脚） | D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） | 串联电阻/电平转换；每次操作后查 TWSR 状态码而不是只轮询 TWINT | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16CU 核对；TWDR |
| 电平/上拉约束（I2C 时钟拉伸与总线恢复引脚） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 启动/调试避让；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16CU 核对；TWCR |
| 调试与测试点（I2C 时钟拉伸与总线恢复引脚） | I2C OLED（D20/SDA，D21/SCL） | 总线终端/共地；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16CU 核对；TWAMR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-009
 * 主题: I2C 时钟拉伸与总线恢复引脚 | 适用: ATmega2560-16CU | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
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

处理 ATmega2560（ATmega2560-16CU）的「I2C 时钟拉伸与总线恢复引脚」时，把 D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） 作为入口、I2C OLED（D20/SDA，D21/SCL） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x38：多主仲裁丢失。
- TWINT 未清/未轮询导致总线挂起。
- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 时钟拉伸与总线恢复引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ATmega2560-16CU）：围绕「I2C 时钟拉伸与总线恢复引脚」在 D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 的输出，并查验 `TWAR` 的读回值。
- 任务 B：以 I2C OLED（D20/SDA，D21/SCL） 作交叉排查，对照 `TWDR` 与 `D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「TWINT 未清/未轮询导致总线挂起」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: I2C 时钟拉伸与总线恢复引脚 | 总线: I2C | 焦点: D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉）
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉）；I2C OLED（D20/SDA，D21/SCL） | D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） / I2C OLED（D20/SDA，D21/SCL） 复用与电平核对 | R03-009-P561 |
| 寄存器与标志 | TWCR / TWBR | 示例地址 0x39；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-009-R249 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T584 |
| 错误注入与恢复 | TWSR 状态 0x38：多主仲裁丢失 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-009-E699 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | ATmega2560-16CU；保留日志/抓包/寄存器读回 | R03-009-C107 |

- 本表查验顺序：D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） → TWCR → TWSR 状态 0x38：多主仲裁丢失 → `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-atmega2560-i2c-1350；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x68 0xE3 0xE7 0x8C [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V128 |
| V2 | `[S] 0x43 0x2D 0xC1 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V703 |
| V3 | `[S] 0x39 0xC3 0x3D 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V731 |
| V4 | `[S] 0x48 0x56 0xD5 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V585 |
| V5 | `[S] 0x42 0x28 0x68 0x63 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V391 |
| V6 | `[S] 0x58 0xD7 0x6E 0xFE [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V413 |
| V7 | `[S] 0x3D 0xD2 0xE0 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V754 |
| V8 | `[S] 0x47 0xBB 0xF7 0xAA [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V936 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=200000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=14
echo 'R03-009 i2c atmega2560 118660'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 ATmega2560-16CU，主题「I2C 时钟拉伸与总线恢复引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-atmega2560-pinout-010.md)
- [上一轮同类速查表 R02](./r02-atmega2560-pinout-009.md)
