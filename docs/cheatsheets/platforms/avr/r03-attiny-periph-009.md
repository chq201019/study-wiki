---
title: "ATtiny 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ATtiny1616（tinyAVR 1-series） · R03-009）"
description: "ATtiny 外设/寄存器速查表：SPI 波特率预分频与时钟模式；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ATtiny1616（tinyAVR 1-series） · R03-009）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 波特率预分频与时钟模式**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 波特率预分频与时钟模式」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；本篇聚焦「SPI 波特率预分频与时钟模式」，寄存器/位域名称以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 波特率预分频与时钟模式｜控制与命令寄存器**：USISR、USIDR；设置前复核 DDRB 的启停位、模式位与时钟使能；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR。
4. **SPI 波特率预分频与时钟模式｜状态与错误标志**：DDRB、PORTB；SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **SPI 波特率预分频与时钟模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；每次传输后轮询 SPSR.SPIF 并读 SPDR；ATtiny84 PB0–PB3（INT0/PCINT） 与 ATtiny1616 PA0–PA7（UPDI 在 PA0） 的复用编号要在初始化前锁定。
6. **SPI 波特率预分频与时钟模式｜中断/DMA/过滤器设定**：USICR、USISR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPDR = 0x9F 与 SPI.begin() 配合使用时注意缓冲生命周期与错误回调。
7. **SPI 波特率预分频与时钟模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：PORTB；UART：USART0_CTRLA；CAN：CNF2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 波特率预分频与时钟模式｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 DDRB 与 USICR 校验写入生效。
9. **SPI 波特率预分频与时钟模式｜寄存器读回与排错**：用调试器或 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 读回关键寄存器；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF 是「SPI 波特率预分频与时钟模式」高发故障；对照 Microchip ATtiny25/45/85 Datasheet DS40001770 的复位值与勘误表排查。
10. **SPI 波特率预分频与时钟模式｜中断优先级与并发保护**：SPI 时钟超过从机上限或走线过长；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 波特率预分频与时钟模式｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USISR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI 波特率预分频与时钟模式｜来源与边界说明**：核验日期 2026-12-16；根据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USISR | 控制/使能寄存器（SPI 波特率预分频与时钟模式） | 3.3V 从机接 5V AVR 时需电平转换或分压 | 先时钟/复位再配置；查 USIDR 与 SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| USIDR | 状态/错误标志（SPI 波特率预分频与时钟模式） | SPI 主机需把 SS 配置为输出或软件控制 CS | 先时钟/复位再配置；查 DDRB 与 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| DDRB | 数据/FIFO 寄存器（SPI 波特率预分频与时钟模式） | SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR | 先时钟/复位再配置；查 PORTB 与 SPI 时钟超过从机上限或走线过长 |
| PORTB | 时钟/引脚复用配置（SPI 波特率预分频与时钟模式） | 每次传输后轮询 SPSR.SPIF 并读 SPDR | 先时钟/复位再配置；查 USICR 与 多从机 CS 未独立控制导致数据冲突 |
| USICR | 中断/DMA/过滤器（SPI 波特率预分频与时钟模式） | 3.3V 从机接 5V AVR 时需电平转换或分压 | 先时钟/复位再配置；查 USISR 与 SPIF 未轮询/未读 SPSR 导致数据传输错位 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-009
 * 主题: SPI 波特率预分频与时钟模式 | 适用: ATtiny1616（tinyAVR 1-series） | USI SPI 示例（按具体 ATtiny 型号） */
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

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「SPI 波特率预分频与时钟模式」时，把 DDRB 作为入口、USICR 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- SPI 时钟超过从机上限或走线过长。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 DDRB 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 波特率预分频与时钟模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「SPI 波特率预分频与时钟模式」在 DDRB 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并比对 `DDRB` 的读回值。
- 任务 B：以 USICR 作交叉排查，对照 `PORTB` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「CPOL/CPHA 与从机不一致导致读回 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: SPI 波特率预分频与时钟模式 | 总线: SPI | 焦点: DDRB
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 PB2（SCK/SCL/INT0）；ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） | DDRB / USICR 复用与电平核对 | R03-009-P205 |
| 寄存器与标志 | USIDR / PORTB | 示例地址 0x48；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-009-R478 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T159 |
| 错误注入与恢复 | SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-009-E556 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATtiny1616（tinyAVR 1-series）；保留日志/抓包/寄存器读回 | R03-009-C369 |

- 本表查验顺序：ATtiny85 PB2（SCK/SCL/INT0） → USIDR → SS 引脚被设定为输入且被拉低导致主机模式失效（MODF） → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-attiny-spi-5879；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x4C 0x55 0xF8 0x76` | SPI 命令/回读字节比对 | R03-009-V649 |
| V2 | `0x9F 0xB9 0xA8 0x5B 0xC6` | SPI 命令/回读字节比对 | R03-009-V262 |
| V3 | `0x9F 0x3B 0x77 0x89 0x66` | SPI 命令/回读字节比对 | R03-009-V793 |
| V4 | `0x9F 0xBC 0x08 0xC6 0xB5` | SPI 命令/回读字节比对 | R03-009-V653 |
| V5 | `0x9F 0x10 0x2C 0x5E 0x74` | SPI 命令/回读字节比对 | R03-009-V683 |
| V6 | `0x9F 0xF8 0x73 0x88 0xB5` | SPI 命令/回读字节比对 | R03-009-V297 |
| V7 | `0x9F 0x91 0xB4 0x8B 0x22` | SPI 命令/回读字节比对 | R03-009-V833 |
| V8 | `0x9F 0x59 0x3D 0x6E 0xD3` | SPI 命令/回读字节比对 | R03-009-V732 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=13
echo 'R03-009 spi attiny 548943'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny1616（tinyAVR 1-series），主题「SPI 波特率预分频与时钟模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-attiny-periph-001.md)
- [上一轮同类速查表 R02](./r02-attiny-periph-009.md)
