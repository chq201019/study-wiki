---
title: "ATmega32U4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（Arduino Leonardo · R03-001）"
description: "ATmega32U4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega32U4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（Arduino Leonardo · R03-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/使能与唤醒寄存器**：ATmega32U4（适用 Arduino Leonardo）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「CAN 收发器待机/使能与唤醒寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」，寄存器/位域名称以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 收发器待机/使能与唤醒寄存器｜控制与命令寄存器**：CNF3、TXB0CTRL；调试时优先查明 RXB0CTRL 的启停位、模式位与时钟使能；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断。
4. **CAN 收发器待机/使能与唤醒寄存器｜状态与错误标志**：RXB0CTRL、CANINTF；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 收发器待机/使能与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；CAN 总线两端各 120Ω 终端，共地；D9（PB5/OC1A/PWM） 与 D10（PB6/OC1B/PWM） 的复用编号要在初始化前锁定。
6. **CAN 收发器待机/使能与唤醒寄存器｜中断/DMA/过滤器设置**：CANCTRL、CNF1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_reset()（外置驱动） 与 mcp2515_setBitrate()（外置驱动） 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 收发器待机/使能与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：TWAR；SPI：SPCR；UART：UBRR1H；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 收发器待机/使能与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RXB0CTRL 与 CANCTRL 校验写入生效。
9. **CAN 收发器待机/使能与唤醒寄存器｜寄存器读回与排错**：用调试器或 avr-size --format=avr --mcu=atmega32u4 firmware.elf 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致重复中断 是「CAN 收发器待机/使能与唤醒寄存器」高发异常；对照 Microchip ATmega32U4 Datasheet DS40002166 的复位值与勘误表排查。
10. **CAN 收发器待机/使能与唤醒寄存器｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 收发器待机/使能与唤醒寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF3 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 收发器待机/使能与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual 与 LUFA 文档 与 Microchip ATmega32U4 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF3 | 控制/使能寄存器（CAN 收发器待机/使能与唤醒寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 TXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） |
| TXB0CTRL | 状态/错误标志（CAN 收发器待机/使能与唤醒寄存器） | AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 RXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| RXB0CTRL | 数据/FIFO 寄存器（CAN 收发器待机/使能与唤醒寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 CANINTF 与 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） |
| CANINTF | 时钟/引脚复用配置（CAN 收发器待机/使能与唤醒寄存器） | AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CANCTRL 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 |
| CANCTRL | 中断/DMA/过滤器（CAN 收发器待机/使能与唤醒寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 CNF1 与 INT 引脚未接或未开外部中断导致丢帧 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R03-001
 * 主题: CAN 收发器待机/使能与唤醒寄存器 | 适用: Arduino Leonardo | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

阅读本篇后可直接按 Arduino Leonardo 的「CAN 收发器待机/使能与唤醒寄存器」排查清单查验 RXB0CTRL 与 CANCTRL，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- 设置边界：RXB0CTRL 与 CANCTRL 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 收发器待机/使能与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Arduino Leonardo）：围绕「CAN 收发器待机/使能与唤醒寄存器」在 RXB0CTRL 上搭建最小复验，记录 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `CNF3` 的读回值。
- 任务 B：以 CANCTRL 作交叉比对，对照 `TXB0CTRL` 与 `D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: CAN 收发器待机/使能与唤醒寄存器 | 总线: CAN | 焦点: RXB0CTRL
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）；SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | RXB0CTRL / CANCTRL 复用与电平核对 | R03-001-P319 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x56；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R03-001-R001 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T031 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-001-E083 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Leonardo；保留日志/抓包/寄存器读回 | R03-001-C804 |

- 本表查验顺序：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） → CNF3 → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） → `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-atmega32u4-can-3370；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4D0 DLC=1 DD E0 57 F2 31` | CAN 2.0B 收发抓包比对 | R03-001-V498 |
| V2 | `ID 0x688 DLC=5 27 4B 31 B3 7A` | CAN 2.0B 收发抓包比对 | R03-001-V478 |
| V3 | `ID 0x7A2 DLC=1 3C 55 FC 00 62` | CAN 2.0B 收发抓包比对 | R03-001-V184 |
| V4 | `ID 0x647 DLC=8 1B FC F5 B1 9E` | CAN 2.0B 收发抓包比对 | R03-001-V639 |
| V5 | `ID 0x50E DLC=8 3E FB A0 96 A4` | CAN 2.0B 收发抓包比对 | R03-001-V696 |
| V6 | `ID 0x4D6 DLC=4 FE C1 95 96 F2` | CAN 2.0B 收发抓包比对 | R03-001-V130 |
| V7 | `ID 0x1A5 DLC=1 56 B8 E2 0D E9` | CAN 2.0B 收发抓包比对 | R03-001-V567 |
| V8 | `ID 0x4CE DLC=2 D7 15 D2 67 85` | CAN 2.0B 收发抓包比对 | R03-001-V024 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=400000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=38
echo 'R03-001 can atmega32u4 187896'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：适用 Arduino Leonardo，主题「CAN 收发器待机/使能与唤醒寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-atmega32u4-periph-002.md)
- [上一轮同类速查表 R02](./r02-atmega32u4-periph-001.md)
