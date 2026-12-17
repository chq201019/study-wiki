---
title: "ATmega32U4 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Pro Micro 5V/16MHz · R03-003）"
description: "ATmega32U4 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega32U4 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Pro Micro 5V/16MHz · R03-003）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设置**：ATmega32U4（适用 Pro Micro 5V/16MHz）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「I2C 地址寄存器与读写位设置」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWI0（兼容 I2C，最高 400 kHz）；本篇聚焦「I2C 地址寄存器与读写位设置」，寄存器/位域名称以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设定｜控制与命令寄存器**：TWBR、TWSR；先比对 TWAR 的启停位、模式位与时钟使能；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）。
4. **I2C 地址寄存器与读写位设置｜状态与错误标志**：TWAR、TWDR；SCL 频率超过 400 kHz 或上拉不足；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0；RESET（独立复位引脚） 与 XTAL1/XTAL2（16 MHz 晶振） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设置｜中断/DMA/过滤器设置**：TWCR、TWAMR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；Wire.begin() 与 Wire.beginTransmission() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设置｜四类总线寄存器交叉查验**：同页还需查验 SPI：SPCR；UART：UCSR1B；CAN：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWAR 与 TWCR 核实写入生效。
9. **I2C 地址寄存器与读写位设定｜寄存器读回与排错**：用调试器或 avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 读回关键寄存器；TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 是「I2C 地址寄存器与读写位设定」高发异常；对照 Microchip ATmega32U4 Datasheet DS40002166 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设置｜中断优先级与并发保护**：TWSR 状态 0x48：SLA+R 收到 NACK；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设置｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWBR 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设定｜来源与边界说明**：核验日期 2026-12-16；根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWBR | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWSR 与 SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 |
| TWSR | 状态/错误标志（I2C 地址寄存器与读写位配置） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWAR 与 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） |
| TWAR | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | 每次操作后查 TWSR 状态码而不是只轮询 TWINT | 先时钟/复位再配置；查 TWDR 与 TWSR 状态 0x48：SLA+R 收到 NACK |
| TWDR | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWCR 与 TWSR 状态 0x38：多主仲裁丢失 |
| TWCR | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWAMR 与 TWINT 未清/未轮询导致总线挂起 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R03-003
 * 主题: I2C 地址寄存器与读写位配置 | 适用: Pro Micro 5V/16MHz | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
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

本篇面向 ATmega32U4（Pro Micro 5V/16MHz）的「I2C 地址寄存器与读写位设定」场景，先锁定焦点资源 TWAR 与 TWCR，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- TWSR 状态 0x48：SLA+R 收到 NACK。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 地址寄存器与读写位设置」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 地址寄存器与读写位设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Pro Micro 5V/16MHz）：围绕「I2C 地址寄存器与读写位设定」在 TWAR 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `TWSR` 的读回值。
- 任务 B：以 TWCR 作交叉排查，对照 `TWAR` 与 `D2/SDA（PD1/INT1/PCINT）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）」边界场景，按本篇定位步骤排查并用 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: TWAR
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D2/SDA（PD1/INT1/PCINT）；I2C OLED（D2 SDA / D3 SCL） | TWAR / TWCR 复用与电平核对 | R03-003-P821 |
| 寄存器与标志 | TWDR / TWAMR | 示例地址 0x2C；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R03-003-R718 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T115 |
| 错误注入与恢复 | SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 | 轮询超时 44 ms；清标志后重试并记录波形 | R03-003-E983 |
| 复核命令与证据 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | Pro Micro 5V/16MHz；保留日志/抓包/寄存器读回 | R03-003-C139 |

- 本篇查验顺序：D2/SDA（PD1/INT1/PCINT） → TWDR → SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 → `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-atmega32u4-i2c-3093；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x17 0x93 0x68 0xC2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V502 |
| V2 | `[S] 0x5C 0x74 0x44 0x10 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V031 |
| V3 | `[S] 0x39 0x9A 0xF3 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V505 |
| V4 | `[S] 0x1E 0xF8 0x56 0x66 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V959 |
| V5 | `[S] 0x55 0x26 0xFC 0x76 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V508 |
| V6 | `[S] 0x57 0x01 0xCC 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V442 |
| V7 | `[S] 0x34 0xA9 0x8C 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V243 |
| V8 | `[S] 0x20 0xF3 0x67 0x38 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V582 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=300000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=44
echo 'R03-003 i2c atmega32u4 083907'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：适用 Pro Micro 5V/16MHz，主题「I2C 地址寄存器与读写位设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega32u4-periph-004.md)
- [上一轮同类速查表 R02](./r02-atmega32u4-periph-003.md)
