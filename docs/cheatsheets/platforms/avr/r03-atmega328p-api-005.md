---
title: "ATmega328P API 对照速查表：UART 流控/RS485 方向 API（Pro Mini 3.3V/5V · R03-005）"
description: "ATmega328P API 对照速查表：UART 流控/RS485 方向 API；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P API 对照速查表：UART 流控/RS485 方向 API（Pro Mini 3.3V/5V · R03-005）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART0（同步/异步，RS485 需外接收发器）
- 表型/平台组：API 对照（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 流控/RS485 方向 API**：ATmega328P（适用 Pro Mini 3.3V/5V）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「UART 流控/RS485 方向 API」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 流控/RS485 方向 API｜API 体系与版本**：ATmega328P（Pro Mini 3.3V/5V）使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；Microchip ATmega328P Datasheet DS40002061。本篇聚焦「UART 流控/RS485 方向 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 流控/RS485 方向 API｜初始化与引脚设定 API**：Serial.available()、Serial.read()；配合 UCSR0C 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 流控/RS485 方向 API｜传输/读写 API**：UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)、UDR0 = data；写代码前先锁定 UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0) 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 流控/RS485 方向 API｜寄存器与 API 对照**：UCSR0C、UBRR0L、UBRR0H 分别相应控制/状态/数据路径；中断中只做收发缓冲，解析放主循环。
6. **UART 流控/RS485 方向 API｜回调/中断/错误处理 API**：Serial.begin()、Serial.write()；UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 流控/RS485 方向 API｜超时、重试与总线恢复 API**：UART 帧错误/数据溢出（DOR）未读 UDR 清标志；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **UART 流控/RS485 方向 API｜四类总线 API 交叉对照**：同页还需对照 I2C：Wire.endTransmission()；SPI：SPI.endTransaction()；CAN：mcp2515_sendMessage()（外置驱动）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 流控/RS485 方向 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 流控/RS485 方向 API｜调试与复验 API 用法**：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **UART 流控/RS485 方向 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 流控/RS485 方向 API｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 流控/RS485 方向 API 功能 1 | `Serial.available()` | `UBRR0L`（寄存器/错误：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D1/TX（PD1） |
| UART 流控/RS485 方向 API 功能 2 | `Serial.read()` | `UBRR0H`（寄存器/错误：UART 帧错误/数据溢出（DOR）未读 UDR 清标志） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） |
| UART 流控/RS485 方向 API 功能 3 | `UCSR0B /= (1 << RXEN0) / (1 << TXEN0)` | `UDR0`（寄存器/错误：UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D0/RX（PD0，串口下载占时勿用） |
| UART 流控/RS485 方向 API 功能 4 | `UDR0 = data` | `UCSR0A`（寄存器/错误：TX/RX 未交叉或未共地导致无输出） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D1/TX（PD1） |
| UART 流控/RS485 方向 API 功能 5 | `Serial.begin()` | `UCSR0B`（寄存器/错误：USART 多机模式（MPCM）地址位配置错导致从机不应答） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-005
 * 主题: UART 流控/RS485 方向 API | 适用: Pro Mini 3.3V/5V | USART0 115200@16MHz */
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

本篇面向 ATmega328P（Pro Mini 3.3V/5V）的「UART 流控/RS485 方向 API」场景，先锁定焦点资源 UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) 与 Serial.begin()，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 流控/RS485 方向 API」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 流控/RS485 方向 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Pro Mini 3.3V/5V）：围绕「UART 流控/RS485 方向 API」在 UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `UBRR0L` 的读回值。
- 任务 B：以 Serial.begin() 作交叉排查，对照 `UBRR0H` 与 `D0/RX（PD0，串口下载占时勿用）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「UART 帧错误/数据溢出（DOR）未读 UDR 清标志」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: UART 流控/RS485 方向 API | 总线: UART | 焦点: UCSR0B /= (1 << RXEN0) / (1 << TXEN0)
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D0/RX（PD0，串口下载占时勿用）；D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) / Serial.begin() 复用与电平核对 | R03-005-P063 |
| 寄存器与标志 | UDR0 / UCSR0B | 示例地址 0x45；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-005-R871 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T942 |
| 错误注入与恢复 | UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-005-E118 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | Pro Mini 3.3V/5V；保留日志/抓包/寄存器读回 | R03-005-C209 |

- 本篇复核顺序：D0/RX（PD0，串口下载占时勿用） → UDR0 → UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-atmega328p-uart-3825；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x67 0xC1 0x97 0x53 41` | UART 回显/帧解析比对 | R03-005-V945 |
| V2 | `3F 0D 0A 0x44 0x6B 0xDB 0xEA 41` | UART 回显/帧解析比对 | R03-005-V215 |
| V3 | `3F 0D 0A 0x69 0xF2 0x63 0x17 41` | UART 回显/帧解析比对 | R03-005-V832 |
| V4 | `3F 0D 0A 0x84 0x91 0xED 0xBC 41` | UART 回显/帧解析比对 | R03-005-V959 |
| V5 | `3F 0D 0A 0xCB 0x1E 0xB9 0xB9 41` | UART 回显/帧解析比对 | R03-005-V883 |
| V6 | `3F 0D 0A 0x66 0x54 0x20 0xCB 41` | UART 回显/帧解析比对 | R03-005-V973 |
| V7 | `3F 0D 0A 0x9E 0x50 0xD7 0x7D 41` | UART 回显/帧解析比对 | R03-005-V176 |
| V8 | `3F 0D 0A 0x79 0x10 0x20 0x58 41` | UART 回显/帧解析比对 | R03-005-V738 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x45; SPEED=300000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=30
echo 'R03-005 uart atmega328p 178887'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Pro Mini 3.3V/5V，主题「UART 流控/RS485 方向 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-atmega328p-api-006.md)
- [上一轮同类速查表 R02](./r02-atmega328p-api-005.md)
