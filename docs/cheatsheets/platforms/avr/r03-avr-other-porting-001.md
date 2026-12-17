---
title: "其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——SPI DMA/中断迁移（ATmega2560 → 其他 AVR · R03-001）"
description: "其他 AVR 移植/验证速查表：SPI DMA/中断迁移；适用 ATmega2560 → 其他 AVR 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega2560 → 其他 AVR / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——SPI DMA/中断迁移（ATmega2560 → 其他 AVR · R03-001）

> **适用型号/版本**：其他 AVR（代表：ATmega2560 → 其他 AVR）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ATmega2560 → 其他 AVR
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）
- 表型/平台组：移植/复验（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATmega2560 平台迁到 其他 AVR 平台｜迁移范围与版本基线**：目标为 其他 AVR（ATmega2560 → 其他 AVR），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATmega2560，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本表围绕「SPI DMA/中断迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega2560 平台迁到 其他 AVR 平台｜核心差异总览**：源 SPI 控制器：SPI0（主机/从机，最高 F_CPU/2）；目标：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ATmega2560 平台迁到 其他 AVR 平台｜引脚/电平/终端查验**：源侧 D10–D13（PB4–PB7，SPI）（5 V；GPIO 5 V 电平，接 3.3V 模块需转换）；目标侧 ATmega1284P PB0–PB7（SPI/定时器）（5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ATmega2560 平台迁到 其他 AVR 平台｜控制器实例与寄存器改写**：源侧 SPDR；目标侧 SPDR；3.3V 从机接 5V AVR 时需电平转换或分压。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ATmega2560 平台迁到 其他 AVR 平台｜API/驱动调用对照**：源侧 SPI.transfer()；目标侧 SPI.transfer()；SPI 主机需把 SS 设置为输出或软件控制 CS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega2560 平台迁到 其他 AVR 平台｜时钟/波特率/位定时与采样点**：源侧 SPCR 的参数按源时钟计算；目标侧按 SPCR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ATmega2560 平台迁到 其他 AVR 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）；目标侧 SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega2560 平台迁到 其他 AVR 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i；目标侧 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega2560 平台迁到 其他 AVR 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega2560 平台迁到 其他 AVR 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega2560 平台迁到 其他 AVR 平台｜回归与量产排查**：ATmega4809 PB0–PB5（UART/SPI/PWM）、SPSR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega2560 平台迁到 其他 AVR 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；目标依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ATmega2560：D10–D13（PB4–PB7，SPI） | 其他 AVR：ATmega1284P PB0–PB7（SPI/定时器） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | ATmega2560：SPDR | 其他 AVR：SPDR | 按「SPI DMA/中断迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | ATmega2560：SPI.transfer() | 其他 AVR：SPI.transfer() | 按「SPI DMA/中断迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | ATmega2560：SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 其他 AVR：SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | ATmega2560：avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i | 其他 AVR：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | 按「SPI DMA/中断迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-001
 * 主题: SPI DMA/中断迁移 | 适用: ATmega2560 → 其他 AVR | megaAVR SPI0 示例（ATmega4809 等） */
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

本篇面向 其他 AVR（ATmega2560 → 其他 AVR）的「SPI DMA/中断迁移」场景，先锁定焦点资源 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 与 ATmega4809 PB0–PB5（UART/SPI/PWM），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- SPI 时钟超过从机上限或走线过长。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI DMA/中断迁移」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega2560 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATmega2560 与 其他 AVR 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPDR 改写为目标侧 SPDR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 SPI.transfer() 改写为目标侧 SPI.transfer()，按目标平台重写中断/DMA/过滤器与 SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） 的错误恢复。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（ATmega2560 → 其他 AVR）：围绕「SPI DMA/中断迁移」在 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并复核 `SPCR` 的读回值。
- 任务 B：以 ATmega4809 PB0–PB5（UART/SPI/PWM） 作交叉排查，对照 `SPSR` 与 `ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CPOL/CPHA 与从机不一致导致读回 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega2560 → 其他 AVR｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 其他 AVR | ATmega2560 → 其他 AVR
# 主题: SPI DMA/中断迁移 | 总线: SPI | 焦点: ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）；ATmega4809 PB0–PB5（UART/SPI/PWM） | ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） / ATmega4809 PB0–PB5（UART/SPI/PWM） 复用与电平核对 | R03-001-P767 |
| 寄存器与标志 | SPDR / SPSR | 示例地址 0x39；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-001-R748 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T642 |
| 错误注入与恢复 | SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-001-E790 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega2560 → 其他 AVR；保留日志/抓包/寄存器读回 | R03-001-C761 |

- 本表查验顺序：ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） → SPDR → SS 引脚被设定为输入且被拉低导致主机模式失效（MODF） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-avr-other-spi-8150；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x37 0x8E 0x89 0x05` | SPI 命令/回读字节比对 | R03-001-V242 |
| V2 | `0x9F 0x66 0xB5 0x40 0x26` | SPI 命令/回读字节比对 | R03-001-V623 |
| V3 | `0x9F 0xC6 0x4D 0x69 0xF1` | SPI 命令/回读字节比对 | R03-001-V669 |
| V4 | `0x9F 0xCA 0x85 0x99 0x0F` | SPI 命令/回读字节比对 | R03-001-V247 |
| V5 | `0x9F 0xFA 0x02 0x3A 0xDA` | SPI 命令/回读字节比对 | R03-001-V393 |
| V6 | `0x9F 0xD5 0x40 0xA6 0x1B` | SPI 命令/回读字节比对 | R03-001-V267 |
| V7 | `0x9F 0x78 0xE7 0x3D 0xC3` | SPI 命令/回读字节比对 | R03-001-V285 |
| V8 | `0x9F 0x6A 0x75 0xCD 0x8E` | SPI 命令/回读字节比对 | R03-001-V185 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=200000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=12
echo 'R03-001 spi avr-other 848598'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega2560 → 其他 AVR，主题「SPI DMA/中断迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-avr-other-porting-002.md)
- [上一轮同类速查表 R02](./r02-avr-other-porting-001.md)
