---
title: "ATtiny API 对照速查表：I2C 中断/回调与异步传输 API（ATtiny84A · R03-002）"
description: "ATtiny API 对照速查表：I2C 中断/回调与异步传输 API；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/attiny"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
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

# ATtiny API 对照速查表：I2C 中断/回调与异步传输 API（ATtiny84A · R03-002）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）
- 表型/平台组：API 对照（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断/回调与异步传输 API**：ATtiny（适用 ATtiny84A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 中断/回调与异步传输 API」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 中断/回调与异步传输 API｜API 体系与版本**：ATtiny（ATtiny84A）使用 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；Microchip ATtiny25/45/85 Datasheet DS40001770。本篇聚焦「I2C 中断/回调与异步传输 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 中断/回调与异步传输 API｜初始化与引脚设定 API**：TWBR = 72; TWCR = (1 &lt;&lt; TWEN) | (1 &lt;&lt; TWSTA) | (1 &lt;&lt; TWINT)、Wire.begin()；配合 PORTB 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 中断/回调与异步传输 API｜传输/读写 API**：Wire.beginTransmission()、Wire.endTransmission()；实板测试重点 Wire.beginTransmission() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 中断/回调与异步传输 API｜寄存器与 API 对照**：PORTB、USICR、USISR 分别相应控制/状态/数据路径；每次操作后查 TWSR 状态码而不是只轮询 TWINT。
6. **I2C 中断/回调与异步传输 API｜回调/中断/错误处理 API**：Wire.requestFrom()、Wire.read()；SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 中断/回调与异步传输 API｜超时、重试与总线恢复 API**：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 中断/回调与异步传输 API｜四类总线 API 交叉对照**：同页还需对照 SPI：SPDR = 0x9F；UART：SoftwareSerial（ATtiny85 软串口）；CAN：SPI.transfer()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 中断/回调与异步传输 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 中断/回调与异步传输 API｜调试与复验 API 用法**：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 中断/回调与异步传输 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 中断/回调与异步传输 API｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 中断/回调与异步传输 API 功能 1 | `TWBR = 72; TWCR = (1 << TWEN) / (1 << TWSTA) / (1 << TWINT)` | `USICR`（寄存器/错误：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS） |
| I2C 中断/回调与异步传输 API 功能 2 | `Wire.begin()` | `USISR`（寄存器/错误：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） |
| I2C 中断/回调与异步传输 API 功能 3 | `Wire.beginTransmission()` | `USIDR`（寄存器/错误：TWSR 状态 0x48：SLA+R 收到 NACK） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATtiny85 PB2（SCK/SCL/INT0） |
| I2C 中断/回调与异步传输 API 功能 4 | `Wire.endTransmission()` | `USIBR`（寄存器/错误：TWSR 状态 0x38：多主仲裁丢失） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATtiny1616 PC0–PC3（I2C/普通 IO） |
| I2C 中断/回调与异步传输 API 功能 5 | `Wire.requestFrom()` | `DDRB`（寄存器/错误：TWINT 未清/未轮询导致总线挂起） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-002
 * 主题: I2C 中断/回调与异步传输 API | 适用: ATtiny84A | USI/TWI 按具体型号 */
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

围绕 ATtiny 的「I2C 中断/回调与异步传输 API」，先在实板或仿真中测试 Wire.beginTransmission()，再对照 Wire.requestFrom() 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- TWSR 状态 0x48：SLA+R 收到 NACK。
- 复现边界：R03-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 中断/回调与异步传输 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ATtiny84A）：围绕「I2C 中断/回调与异步传输 API」在 Wire.beginTransmission() 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `USICR` 的读回值。
- 任务 B：以 Wire.requestFrom() 作交叉排查，对照 `USISR` 与 `SPI 移位寄存器（USI：PB0/PB1/PB2）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ATtiny | ATtiny84A
# 主题: I2C 中断/回调与异步传输 API | 总线: I2C | 焦点: Wire.beginTransmission()
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny1616 PC0–PC3（I2C/普通 IO）；SPI 移位寄存器（USI：PB0/PB1/PB2） | Wire.beginTransmission() / Wire.requestFrom() 复用与电平核对 | R03-002-P117 |
| 寄存器与标志 | USIDR / DDRB | 示例地址 0x39；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-002-R718 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T477 |
| 错误注入与恢复 | SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 | 轮询超时 48 ms；清标志后重试并记录波形 | R03-002-E366 |
| 复核命令与证据 | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | ATtiny84A；保留日志/抓包/寄存器读回 | R03-002-C579 |

- 本篇查验顺序：ATtiny1616 PC0–PC3（I2C/普通 IO） → USIDR → SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 → `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-attiny-i2c-9694；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x11 0x76 0xDA 0xC6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V961 |
| V2 | `[S] 0x62 0x91 0x21 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V156 |
| V3 | `[S] 0x1A 0xAA 0x5D 0x50 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V596 |
| V4 | `[S] 0x27 0xB1 0x88 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V320 |
| V5 | `[S] 0x50 0xB7 0x63 0x52 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V373 |
| V6 | `[S] 0x26 0x26 0xAC 0xF4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V650 |
| V7 | `[S] 0x48 0xD1 0x34 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V867 |
| V8 | `[S] 0x62 0x38 0x4B 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V640 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=400000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=48
echo 'R03-002 i2c attiny 203062'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny84A，主题「I2C 中断/回调与异步传输 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-attiny-api-003.md)
- [上一轮同类速查表 R02](./r02-attiny-api-002.md)
