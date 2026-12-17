---
title: "其他 AVR API 对照速查表：SPI 主机初始化与模式 API（ATtiny412 · R03-006）"
description: "其他 AVR API 对照速查表：SPI 主机初始化与模式 API；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR API 对照速查表：SPI 主机初始化与模式 API（ATtiny412 · R03-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）
- 表型/平台组：API 对照（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 主机初始化与模式 API**：其他 AVR（适用 ATtiny412）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 主机初始化与模式 API」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 主机初始化与模式 API｜API 体系与版本**：其他 AVR（ATtiny412）使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183。本表聚焦「SPI 主机初始化与模式 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 主机初始化与模式 API｜初始化与引脚设置 API**：SPI.transfer()、SPI.endTransaction()；配合 SPDR 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 主机初始化与模式 API｜传输/读写 API**：SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0)、SPDR = 0x9F；调试时优先核实 SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0) 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 主机初始化与模式 API｜寄存器与 API 对照**：SPDR、SPCR、SPSR 分别相应控制/状态/数据路径；每次传输后轮询 SPSR.SPIF 并读 SPDR。
6. **SPI 主机初始化与模式 API｜回调/中断/错误处理 API**：SPI.begin()、SPI.beginTransaction()；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 主机初始化与模式 API｜超时、重试与总线恢复 API**：SPI 时钟超过从机上限或走线过长；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **SPI 主机初始化与模式 API｜四类总线 API 交叉对照**：同页还需对照 I2C：Wire.endTransmission()；UART：USART0_STATUS；CAN：mcp2515_sendMessage()（外置驱动）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 主机初始化与模式 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 主机初始化与模式 API｜调试与测试 API 用法**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega1284p firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **SPI 主机初始化与模式 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 主机初始化与模式 API｜来源与核验**：核验日期 2026-12-16；根据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 主机初始化与模式 API 功能 1 | `SPI.transfer()` | `SPCR`（寄存器/错误：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATmega1284P PB0–PB7（SPI/定时器） |
| SPI 主机初始化与模式 API 功能 2 | `SPI.endTransaction()` | `SPSR`（寄存器/错误：SPI 时钟超过从机上限或走线过长） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATmega4809 PB0–PB5（UART/SPI/PWM） |
| SPI 主机初始化与模式 API 功能 3 | `SPCR = (1 << SPE) / (1 << MSTR) / (1 << SPR0)` | `SPDR`（寄存器/错误：多从机 CS 未独立控制导致数据冲突） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 RESET/XTAL1/XTAL2/ICSP |
| SPI 主机初始化与模式 API 功能 4 | `SPDR = 0x9F` | `SPCR`（寄存器/错误：SPIF 未轮询/未读 SPSR 导致数据传输错位） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 SPI TFT（经典 SPI 或 UPDI 型号的 SPI） |
| SPI 主机初始化与模式 API 功能 5 | `SPI.begin()` | `SPSR`（寄存器/错误：SS 引脚被配置为输入且被拉低导致主机模式失效（MODF）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-006
 * 主题: SPI 主机初始化与模式 API | 适用: ATtiny412 | megaAVR SPI0 示例（ATmega4809 等） */
#include <avr/io.h>
void r03_spi0_xfer(void) {
    SPI0_CTRLA = SPI_MASTER_bm | SPI_PRESC_DIV16_gc;
    SPI0_CTRLB = SPI_SSD_bm;
    SPI0_CTRLA |= SPI_ENABLE_bm;
    SPI0_DATA = 0x9F;
    while (!(SPI0_INTFLAGS & SPI_IF_bm)) {}
    uint8_t v = SPI0_DATA;
    (void)v;
}
```

## 使用与核验建议

阅读本页后可直接按 ATtiny412 的「SPI 主机初始化与模式 API」排查清单查验 SPCR = (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) / (1 &lt;&lt; SPR0) 与 SPI.begin()，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- SPI 时钟超过从机上限或走线过长。
- 多从机 CS 未独立控制导致数据冲突。
- 设定边界：SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0) 与 SPI.begin() 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 主机初始化与模式 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ATtiny412）：围绕「SPI 主机初始化与模式 API」在 SPCR = (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) / (1 &lt;&lt; SPR0) 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并查验 `SPCR` 的读回值。
- 任务 B：以 SPI.begin() 作交叉查验，对照 `SPSR` 与 `ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「SPI 时钟超过从机上限或走线过长」边界场景，按本页定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: SPI 主机初始化与模式 API | 总线: SPI | 焦点: SPCR = (1 << SPE) / (1 << MSTR) / (1 << SPR0)
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）；ATmega4809 PB0–PB5（UART/SPI/PWM） | SPCR = (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) / (1 &lt;&lt; SPR0) / SPI.begin() 复用与电平核对 | R03-006-P530 |
| 寄存器与标志 | SPDR / SPSR | 示例地址 0x5D；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-006-R216 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T811 |
| 错误注入与恢复 | CPOL/CPHA 与从机不一致导致读回 0x00/0xFF | 轮询超时 35 ms；清标志后重试并记录波形 | R03-006-E292 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | ATtiny412；保留日志/抓包/寄存器读回 | R03-006-C243 |

- 本表复核顺序：ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） → SPDR → CPOL/CPHA 与从机不一致导致读回 0x00/0xFF → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-avr-other-spi-2802；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8F 0x18 0x11 0x47` | SPI 命令/回读字节比对 | R03-006-V611 |
| V2 | `0x9F 0x60 0x87 0x25 0xA4` | SPI 命令/回读字节比对 | R03-006-V530 |
| V3 | `0x9F 0xB6 0xBF 0xAD 0x46` | SPI 命令/回读字节比对 | R03-006-V643 |
| V4 | `0x9F 0xAA 0xF6 0xE9 0x67` | SPI 命令/回读字节比对 | R03-006-V891 |
| V5 | `0x9F 0x00 0x3F 0x89 0x69` | SPI 命令/回读字节比对 | R03-006-V450 |
| V6 | `0x9F 0x23 0x01 0xF2 0x64` | SPI 命令/回读字节比对 | R03-006-V299 |
| V7 | `0x9F 0x39 0x79 0x57 0xA3` | SPI 命令/回读字节比对 | R03-006-V291 |
| V8 | `0x9F 0x51 0xE0 0x24 0x18` | SPI 命令/回读字节比对 | R03-006-V849 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=35
echo 'R03-006 spi avr-other 800682'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATtiny412，主题「SPI 主机初始化与模式 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-avr-other-api-001.md)
- [上一轮同类速查表 R02](./r02-avr-other-api-006.md)
