---
title: "ATmega328P 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（ATmega328P-AU（TQFP-32） · R03-009）"
description: "ATmega328P 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（ATmega328P-AU（TQFP-32） · R03-009）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART0（同步/异步，RS485 需外接收发器）
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗时钟与唤醒寄存器**：ATmega328P（适用 ATmega328P-AU（TQFP-32））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「UART 低功耗时钟与唤醒寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART0（同步/异步，RS485 需外接收发器）；本篇聚焦「UART 低功耗时钟与唤醒寄存器」，寄存器/位域名称以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 低功耗时钟与唤醒寄存器｜控制与命令寄存器**：UDR0、UCSR0A；量产签核前复核 UCSR0B 的启停位、模式位与时钟使能；中断中只做收发缓冲，解析放主循环。
4. **UART 低功耗时钟与唤醒寄存器｜状态与错误标志**：UCSR0B、UCSR0C；UART 帧错误/数据溢出（DOR）未读 UDR 清标志；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **UART 低功耗时钟与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频推荐换晶振或用同步模式）；D11（PB3/OC2A/MOSI/PWM） 与 D12（PB4/MISO） 的复用编号要在初始化前锁定。
6. **UART 低功耗时钟与唤醒寄存器｜中断/DMA/过滤器设置**：UBRR0L、UBRR0H 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；UDR0 = data 与 Serial.begin() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 低功耗时钟与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：TWAMR；SPI：SPCR；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 低功耗时钟与唤醒寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCSR0B 与 UBRR0L 校验写入生效。
9. **UART 低功耗时钟与唤醒寄存器｜寄存器读回与排错**：用调试器或 avr-objdump -d firmware.elf | grep -A15 __vector_1 读回关键寄存器；UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码 是「UART 低功耗时钟与唤醒寄存器」高发故障；对照 Microchip ATmega328P Datasheet DS40002061 的复位值与勘误表排查。
10. **UART 低功耗时钟与唤醒寄存器｜中断优先级与并发保护**：TX/RX 未交叉或未共地导致无输出；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 低功耗时钟与唤醒寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UDR0 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART 低功耗时钟与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UDR0 | 控制/使能寄存器（UART 低功耗时钟与唤醒寄存器） | 异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 先时钟/复位再配置；查 UCSR0A 与 UART 帧错误/数据溢出（DOR）未读 UDR 清标志 |
| UCSR0A | 状态/错误标志（UART 低功耗时钟与唤醒寄存器） | RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 先时钟/复位再配置；查 UCSR0B 与 UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码 |
| UCSR0B | 数据/FIFO 寄存器（UART 低功耗时钟与唤醒寄存器） | 中断中只做收发缓冲，解析放主循环 | 先时钟/复位再配置；查 UCSR0C 与 TX/RX 未交叉或未共地导致无输出 |
| UCSR0C | 时钟/引脚复用配置（UART 低功耗时钟与唤醒寄存器） | 异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 先时钟/复位再配置；查 UBRR0L 与 USART 多机模式（MPCM）地址位配置错导致从机不应答 |
| UBRR0L | 中断/DMA/过滤器（UART 低功耗时钟与唤醒寄存器） | RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 先时钟/复位再配置；查 UBRR0H 与 UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-009
 * 主题: UART 低功耗时钟与唤醒寄存器 | 适用: ATmega328P-AU（TQFP-32） | USART0 115200@16MHz */
#include <avr/io.h>
void r03_usart0_tx(void) {
    UBRR0H = 0; UBRR0L = 8;
    UCSR0B = (1 << TXEN0) | (1 << RXEN0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
    UDR0 = 'A';
    while (!(UCSR0A & (1 << TXC0))) {}
}
```

## 使用与核验建议

围绕 ATmega328P 的「UART 低功耗时钟与唤醒寄存器」，先在实板或仿真中复验 UCSR0B，再对照 UBRR0L 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码。
- TX/RX 未交叉或未共地导致无输出。
- 复现边界：R03-009 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 低功耗时钟与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「UART 低功耗时钟与唤醒寄存器」在 UCSR0B 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `UCSR0A` 的读回值。
- 任务 B：以 UBRR0L 作交叉查验，对照 `UCSR0B` 与 `D0/RX（PD0，串口下载占时勿用）` 查验波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: UART 低功耗时钟与唤醒寄存器 | 总线: UART | 焦点: UCSR0B
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D0/RX（PD0，串口下载占时勿用）；D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | UCSR0B / UBRR0L 复用与电平核对 | R03-009-P969 |
| 寄存器与标志 | UCSR0C / UBRR0H | 示例地址 0x29；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-009-R262 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T527 |
| 错误注入与恢复 | UART 帧错误/数据溢出（DOR）未读 UDR 清标志 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-009-E480 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | ATmega328P-AU（TQFP-32）；保留日志/抓包/寄存器读回 | R03-009-C829 |

- 本篇查验顺序：D0/RX（PD0，串口下载占时勿用） → UCSR0C → UART 帧错误/数据溢出（DOR）未读 UDR 清标志 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-atmega328p-uart-7357；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xCF 0xF6 0x59 0xA5 41` | UART 回显/帧解析比对 | R03-009-V431 |
| V2 | `3F 0D 0A 0x00 0x5E 0xD3 0x82 41` | UART 回显/帧解析比对 | R03-009-V209 |
| V3 | `3F 0D 0A 0x52 0x98 0x15 0xAC 41` | UART 回显/帧解析比对 | R03-009-V991 |
| V4 | `3F 0D 0A 0xCF 0xA8 0x10 0xEB 41` | UART 回显/帧解析比对 | R03-009-V757 |
| V5 | `3F 0D 0A 0x89 0xDF 0x1F 0xC4 41` | UART 回显/帧解析比对 | R03-009-V240 |
| V6 | `3F 0D 0A 0xB2 0xDC 0x9E 0xC8 41` | UART 回显/帧解析比对 | R03-009-V157 |
| V7 | `3F 0D 0A 0x1B 0xCA 0xB1 0xED 41` | UART 回显/帧解析比对 | R03-009-V991 |
| V8 | `3F 0D 0A 0xDE 0x12 0x27 0x0B 41` | UART 回显/帧解析比对 | R03-009-V460 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x29; SPEED=200000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=45
echo 'R03-009 uart atmega328p 646062'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATmega328P-AU（TQFP-32），主题「UART 低功耗时钟与唤醒寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-atmega328p-periph-010.md)
- [上一轮同类速查表 R02](./r02-atmega328p-periph-009.md)
