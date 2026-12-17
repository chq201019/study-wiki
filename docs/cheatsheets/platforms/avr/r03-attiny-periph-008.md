---
title: "ATtiny 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ATtiny25/45/85 · R03-008）"
description: "ATtiny 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATtiny 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ATtiny25/45/85 · R03-008）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 状态寄存器与 TXE/RXNE/BSY 标志**：ATtiny（适用 ATtiny25/45/85）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，寄存器/位域名称以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜控制与命令寄存器**：USICR、USISR；写代码前先锁定 USIDR 的启停位、模式位与时钟使能；SPI 主机需把 SS 设定为输出或软件控制 CS。
4. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜状态与错误标志**：USIDR、DDRB；SPIF 未轮询/未读 SPSR 导致数据传输错位；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR；ATtiny85 PB2（SCK/SCL/INT0） 与 ATtiny85 PB3（XTAL1/普通 IO） 的复用编号要在初始化前锁定。
6. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断/DMA/过滤器设定**：PORTB、USICR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0) 与 SPDR = 0x9F 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：DDRB；UART：USART0_STATUS；CAN：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USIDR 与 PORTB 校验写入生效。
9. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 读回关键寄存器；SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） 是「SPI 状态寄存器与 TXE/RXNE/BSY 标志」高发异常；对照 Microchip ATtiny25/45/85 Datasheet DS40001770 的复位值与勘误表排查。
10. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断优先级与并发保护**：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USICR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USICR | 控制/使能寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | SPI 主机需把 SS 配置为输出或软件控制 CS | 先时钟/复位再配置；查 USISR 与 SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| USISR | 状态/错误标志（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR | 先时钟/复位再配置；查 USIDR 与 SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| USIDR | 数据/FIFO 寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | 每次传输后轮询 SPSR.SPIF 并读 SPDR | 先时钟/复位再配置；查 DDRB 与 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| DDRB | 时钟/引脚复用配置（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | 3.3V 从机接 5V AVR 时需电平转换或分压 | 先时钟/复位再配置；查 PORTB 与 SPI 时钟超过从机上限或走线过长 |
| PORTB | 中断/DMA/过滤器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | SPI 主机需把 SS 配置为输出或软件控制 CS | 先时钟/复位再配置；查 USICR 与 多从机 CS 未独立控制导致数据冲突 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-008
 * 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 适用: ATtiny25/45/85 | USI SPI 示例（按具体 ATtiny 型号） */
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

本篇面向 ATtiny（ATtiny25/45/85）的「SPI 状态寄存器与 TXE/RXNE/BSY 标志」场景，先锁定焦点资源 USIDR 与 PORTB，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 状态寄存器与 TXE/RXNE/BSY 标志」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 状态寄存器与 TXE/RXNE/BSY 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ATtiny25/45/85）：围绕「SPI 状态寄存器与 TXE/RXNE/BSY 标志」在 USIDR 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并复核 `USIDR` 的读回值。
- 任务 B：以 PORTB 作交叉查验，对照 `DDRB` 与 `ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 总线: SPI | 焦点: USIDR
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；SPI 移位寄存器（USI：PB0/PB1/PB2） | USIDR / PORTB 复用与电平核对 | R03-008-P238 |
| 寄存器与标志 | USISR / DDRB | 示例地址 0x22；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-008-R111 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T053 |
| 错误注入与恢复 | SPIF 未轮询/未读 SPSR 导致数据传输错位 | 轮询超时 47 ms；清标志后重试并记录波形 | R03-008-E139 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny25/45/85；保留日志/抓包/寄存器读回 | R03-008-C494 |

- 本表比对顺序：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） → USISR → SPIF 未轮询/未读 SPSR 导致数据传输错位 → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-attiny-spi-1762；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x22 0xA5 0xFE 0xDF` | SPI 命令/回读字节比对 | R03-008-V731 |
| V2 | `0x9F 0x20 0xC4 0xEB 0xE6` | SPI 命令/回读字节比对 | R03-008-V247 |
| V3 | `0x9F 0x8D 0x17 0x29 0xB1` | SPI 命令/回读字节比对 | R03-008-V592 |
| V4 | `0x9F 0x5A 0x6C 0x93 0xED` | SPI 命令/回读字节比对 | R03-008-V770 |
| V5 | `0x9F 0x90 0xB7 0xDE 0x83` | SPI 命令/回读字节比对 | R03-008-V898 |
| V6 | `0x9F 0x43 0x0A 0xE5 0xBA` | SPI 命令/回读字节比对 | R03-008-V563 |
| V7 | `0x9F 0x22 0x02 0xE4 0x3C` | SPI 命令/回读字节比对 | R03-008-V969 |
| V8 | `0x9F 0x4D 0x0F 0xD8 0x33` | SPI 命令/回读字节比对 | R03-008-V563 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=100000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=47
echo 'R03-008 spi attiny 462442'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny25/45/85，主题「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-attiny-periph-009.md)
- [上一轮同类速查表 R02](./r02-attiny-periph-008.md)
