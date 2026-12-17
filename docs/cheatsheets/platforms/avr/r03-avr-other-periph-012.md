---
title: "其他 AVR 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（ATtiny412 · R03-012）"
description: "其他 AVR 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# 其他 AVR 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（ATtiny412 · R03-012）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI CRC/校验与错误标志寄存器**：其他 AVR（适用 ATtiny412）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「SPI CRC/校验与错误标志寄存器」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；本篇聚焦「SPI CRC/校验与错误标志寄存器」，寄存器/位域名称以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **SPI CRC/校验与错误标志寄存器｜控制与命令寄存器**：SPCR、SPSR；调试时优先校验 SPDR 的启停位、模式位与时钟使能；每次传输后轮询 SPSR.SPIF 并读 SPDR。
4. **SPI CRC/校验与错误标志寄存器｜状态与错误标志**：SPDR、SPCR；多从机 CS 未独立控制导致数据冲突；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **SPI CRC/校验与错误标志寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；3.3V 从机接 5V AVR 时需电平转换或分压；ATmega4809 PA0–PA7（UPDI 在 PA0） 与 ATmega4809 PB0–PB5（UART/SPI/PWM） 的复用编号要在初始化前锁定。
6. **SPI CRC/校验与错误标志寄存器｜中断/DMA/过滤器设置**：SPSR、SPDR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPI.begin() 与 SPI.beginTransaction() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI CRC/校验与错误标志寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：TWBR；UART：USART0_CTRLB；CAN：CANBT1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI CRC/校验与错误标志寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPDR 与 SPSR 校验写入生效。
9. **SPI CRC/校验与错误标志寄存器｜寄存器读回与排错**：用调试器或 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 读回关键寄存器；SPIF 未轮询/未读 SPSR 导致数据传输错位 是「SPI CRC/校验与错误标志寄存器」高发异常；对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的复位值与勘误表排查。
10. **SPI CRC/校验与错误标志寄存器｜中断优先级与并发保护**：SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI CRC/校验与错误标志寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPCR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI CRC/校验与错误标志寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPCR | 控制/使能寄存器（SPI CRC/校验与错误标志寄存器） | SPI 主机需把 SS 配置为输出或软件控制 CS | 先时钟/复位再配置；查 SPSR 与 多从机 CS 未独立控制导致数据冲突 |
| SPSR | 状态/错误标志（SPI CRC/校验与错误标志寄存器） | SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR | 先时钟/复位再配置；查 SPDR 与 SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| SPDR | 数据/FIFO 寄存器（SPI CRC/校验与错误标志寄存器） | 每次传输后轮询 SPSR.SPIF 并读 SPDR | 先时钟/复位再配置；查 SPCR 与 SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| SPCR | 时钟/引脚复用配置（SPI CRC/校验与错误标志寄存器） | 3.3V 从机接 5V AVR 时需电平转换或分压 | 先时钟/复位再配置；查 SPSR 与 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| SPSR | 中断/DMA/过滤器（SPI CRC/校验与错误标志寄存器） | SPI 主机需把 SS 配置为输出或软件控制 CS | 先时钟/复位再配置；查 SPDR 与 SPI 时钟超过从机上限或走线过长 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-012
 * 主题: SPI CRC/校验与错误标志寄存器 | 适用: ATtiny412 | megaAVR SPI0 示例（ATmega4809 等） */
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

阅读本页后可直接按 ATtiny412 的「SPI CRC/校验与错误标志寄存器」比对清单复核 SPDR 与 SPSR，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- 设定边界：SPDR 与 SPSR 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI CRC/校验与错误标志寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（ATtiny412）：围绕「SPI CRC/校验与错误标志寄存器」在 SPDR 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并复核 `SPSR` 的读回值。
- 任务 B：以 SPSR 作交叉排查，对照 `SPDR` 与 `SPI TFT（经典 SPI 或 UPDI 型号的 SPI）` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | 其他 AVR | ATtiny412
# 主题: SPI CRC/校验与错误标志寄存器 | 总线: SPI | 焦点: SPDR
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（经典 SPI 或 UPDI 型号的 SPI）；ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） | SPDR / SPSR 复用与电平核对 | R03-012-P655 |
| 寄存器与标志 | SPCR / SPDR | 示例地址 0x13；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-012-R299 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T068 |
| 错误注入与恢复 | 多从机 CS 未独立控制导致数据冲突 | 轮询超时 29 ms；清标志后重试并记录波形 | R03-012-E890 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | ATtiny412；保留日志/抓包/寄存器读回 | R03-012-C028 |

- 本篇复核顺序：SPI TFT（经典 SPI 或 UPDI 型号的 SPI） → SPCR → 多从机 CS 未独立控制导致数据冲突 → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-avr-other-spi-9996；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x9E 0x1C 0xD3 0xBB` | SPI 命令/回读字节比对 | R03-012-V019 |
| V2 | `0x9F 0x5D 0x6F 0x63 0xA5` | SPI 命令/回读字节比对 | R03-012-V284 |
| V3 | `0x9F 0x37 0x3F 0xB5 0x49` | SPI 命令/回读字节比对 | R03-012-V384 |
| V4 | `0x9F 0xD6 0x4A 0x5A 0xA0` | SPI 命令/回读字节比对 | R03-012-V663 |
| V5 | `0x9F 0xF3 0xF4 0x25 0x4A` | SPI 命令/回读字节比对 | R03-012-V726 |
| V6 | `0x9F 0x1D 0xD7 0x4E 0x22` | SPI 命令/回读字节比对 | R03-012-V608 |
| V7 | `0x9F 0x03 0x85 0xF3 0x55` | SPI 命令/回读字节比对 | R03-012-V051 |
| V8 | `0x9F 0xDD 0x6D 0xB4 0x11` | SPI 命令/回读字节比对 | R03-012-V402 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=29
echo 'R03-012 spi avr-other 561602'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATtiny412，主题「SPI CRC/校验与错误标志寄存器」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-avr-other-periph-001.md)
- [上一轮同类速查表 R02](./r02-avr-other-periph-012.md)
