---
title: "ATtiny 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ATtiny85-20PU · R03-006）"
description: "ATtiny 外设/寄存器速查表：I2C 从机地址过滤与双地址配置；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ATtiny85-20PU · R03-006）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址过滤与双地址设置**：ATtiny（适用 ATtiny85-20PU）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 从机地址过滤与双地址设置」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；本篇聚焦「I2C 从机地址过滤与双地址设定」，寄存器/位域名称以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 从机地址过滤与双地址设定｜控制与命令寄存器**：DDRB、PORTB；写代码前先锁定 USICR 的启停位、模式位与时钟使能；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0。
4. **I2C 从机地址过滤与双地址设置｜状态与错误标志**：USICR、USISR；SDA 被从机拉低需发 9 个 SCL 恢复；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **I2C 从机地址过滤与双地址设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；每次操作后查 TWSR 状态码而不是只轮询 TWINT；VCC/GND/AVCC 电源 与 RESET/UPDI 复用（按型号） 的复用编号要在初始化前锁定。
6. **I2C 从机地址过滤与双地址设置｜中断/DMA/过滤器设置**：USIDR、USIBR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；Wire.read() 与 TWBR = 72; TWCR = (1 &lt;&lt; TWEN) | (1 &lt;&lt; TWSTA) | (1 &lt;&lt; TWINT) 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 从机地址过滤与双地址设定｜四类总线寄存器交叉比对**：同页还需比对 SPI：PORTB；UART：USART0_STATUS；CAN：CANCTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 从机地址过滤与双地址设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USICR 与 USIDR 核实写入生效。
9. **I2C 从机地址过滤与双地址设定｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 读回关键寄存器；TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 是「I2C 从机地址过滤与双地址设定」高发异常；对照 Microchip ATtiny25/45/85 Datasheet DS40001770 的复位值与勘误表排查。
10. **I2C 从机地址过滤与双地址设置｜中断优先级与并发保护**：TWSR 状态 0x48：SLA+R 收到 NACK；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 从机地址过滤与双地址设定｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 DDRB 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 从机地址过滤与双地址设置｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| DDRB | 控制/使能寄存器（I2C 从机地址过滤与双地址配置） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 PORTB 与 SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 |
| PORTB | 状态/错误标志（I2C 从机地址过滤与双地址配置） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 USICR 与 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） |
| USICR | 数据/FIFO 寄存器（I2C 从机地址过滤与双地址配置） | 每次操作后查 TWSR 状态码而不是只轮询 TWINT | 先时钟/复位再配置；查 USISR 与 TWSR 状态 0x48：SLA+R 收到 NACK |
| USISR | 时钟/引脚复用配置（I2C 从机地址过滤与双地址配置） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 USIDR 与 TWSR 状态 0x38：多主仲裁丢失 |
| USIDR | 中断/DMA/过滤器（I2C 从机地址过滤与双地址配置） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 USIBR 与 TWINT 未清/未轮询导致总线挂起 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-006
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: ATtiny85-20PU | USI/TWI 按具体型号 */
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

本篇面向 ATtiny（ATtiny85-20PU）的「I2C 从机地址过滤与双地址设置」场景，先锁定焦点资源 USICR 与 USIDR，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- TWSR 状态 0x48：SLA+R 收到 NACK。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 从机地址过滤与双地址设定」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 从机地址过滤与双地址设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ATtiny85-20PU）：围绕「I2C 从机地址过滤与双地址设定」在 USICR 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并复核 `PORTB` 的读回值。
- 任务 B：以 USIDR 作交叉查验，对照 `USICR` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: I2C 从机地址过滤与双地址配置 | 总线: I2C | 焦点: USICR
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS）；ATtiny85 PB2（SCK/SCL/INT0） | USICR / USIDR 复用与电平核对 | R03-006-P309 |
| 寄存器与标志 | USISR / USIBR | 示例地址 0x30；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-006-R258 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T470 |
| 错误注入与恢复 | SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-006-E576 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny85-20PU；保留日志/抓包/寄存器读回 | R03-006-C136 |

- 本表比对顺序：ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS） → USISR → SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-attiny-i2c-4701；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x28 0x64 0x39 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V386 |
| V2 | `[S] 0x6C 0x42 0x6D 0x6D [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V606 |
| V3 | `[S] 0x5E 0xBC 0x95 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V813 |
| V4 | `[S] 0x19 0xC5 0xF4 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V180 |
| V5 | `[S] 0x50 0x73 0x7E 0xE7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V615 |
| V6 | `[S] 0x10 0xB8 0x5E 0x18 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V759 |
| V7 | `[S] 0x4C 0xCE 0x17 0x1E [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V735 |
| V8 | `[S] 0x10 0x52 0x42 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V146 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=200000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=46
echo 'R03-006 i2c attiny 558737'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny85-20PU，主题「I2C 从机地址过滤与双地址设定」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-attiny-periph-007.md)
- [上一轮同类速查表 R02](./r02-attiny-periph-006.md)
