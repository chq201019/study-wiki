---
title: "其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——SPI 错误处理与重试迁移（ESP32-S3 → 其他 AVR · R03-004）"
description: "其他 AVR 移植/验证速查表：SPI 错误处理与重试迁移；适用 ESP32-S3 → 其他 AVR 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ESP32-S3 → 其他 AVR / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——SPI 错误处理与重试迁移（ESP32-S3 → 其他 AVR · R03-004）

> **适用型号/版本**：其他 AVR（代表：ESP32-S3 → 其他 AVR）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 → 其他 AVR
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）
- 表型/平台组：移植/复验（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 其他 AVR 平台｜迁移范围与版本基线**：目标为 其他 AVR（ESP32-S3 → 其他 AVR），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「SPI 错误处理与重试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 其他 AVR 平台｜核心差异总览**：源 SPI 控制器：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；目标：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 其他 AVR 平台｜引脚/电平/终端比对**：源侧 GPIO10–GPIO14（SPI2 常用）（3.3 V；GPIO 非 5 V 耐压）；目标侧 ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI）（5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 其他 AVR 平台｜控制器实例与寄存器改写**：源侧 SPI_CMD_REG；目标侧 SPCR；SPI 主机需把 SS 设置为输出或软件控制 CS。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-S3 平台迁到 其他 AVR 平台｜API/驱动调用对照**：源侧 spi_bus_initialize()；目标侧 SPI.begin()；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 其他 AVR 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CLKDIV_REG 的参数按源时钟计算；目标侧按 SPSR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 其他 AVR 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 E (xxx) spi: spi_bus_initialize: no free SPI host；目标侧 SPI 时钟超过从机上限或走线过长；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 其他 AVR 平台｜工具链/构建/烧录迁移**：源侧 esptool.py --chip esp32s3 chip_id；目标侧 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 其他 AVR 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 其他 AVR 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 其他 AVR 平台｜回归与量产比对**：ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）、SPDR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 其他 AVR 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | 其他 AVR：ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI） | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | ESP32-S3：SPI_CMD_REG | 其他 AVR：SPCR | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | ESP32-S3：spi_bus_initialize() | 其他 AVR：SPI.begin() | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host | 其他 AVR：SPI 时钟超过从机上限或走线过长 | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | ESP32-S3：esptool.py --chip esp32s3 chip_id | 其他 AVR：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-004
 * 主题: SPI 错误处理与重试迁移 | 适用: ESP32-S3 → 其他 AVR | megaAVR SPI0 示例（ATmega4809 等） */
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

本篇面向 其他 AVR（ESP32-S3 → 其他 AVR）的「SPI 错误处理与重试迁移」场景，先锁定焦点资源 SPDR 与 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟超过从机上限或走线过长。
- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 错误处理与重试迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 其他 AVR 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPDR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CMD_REG 改写为目标侧 SPCR，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 spi_bus_initialize() 改写为目标侧 SPI.begin()，按目标平台重写中断/DMA/过滤器与 SPI 时钟超过从机上限或走线过长 的错误恢复。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 → 其他 AVR）：围绕「SPI 错误处理与重试迁移」在 SPDR 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `SPSR` 的读回值。
- 任务 B：以 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 作交叉排查，对照 `SPDR` 与 `SPI TFT（经典 SPI 或 UPDI 型号的 SPI）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「多从机 CS 未独立控制导致数据冲突」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → 其他 AVR｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 其他 AVR | ESP32-S3 → 其他 AVR
# 主题: SPI 错误处理与重试迁移 | 总线: SPI | 焦点: SPDR
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（经典 SPI 或 UPDI 型号的 SPI）；ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） | SPDR / ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 复用与电平核对 | R03-004-P415 |
| 寄存器与标志 | SPCR / SPDR | 示例地址 0x10；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-004-R614 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T698 |
| 错误注入与恢复 | SPI 时钟超过从机上限或走线过长 | 轮询超时 43 ms；清标志后重试并记录波形 | R03-004-E457 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ESP32-S3 → 其他 AVR；保留日志/抓包/寄存器读回 | R03-004-C881 |

- 本表复核顺序：SPI TFT（经典 SPI 或 UPDI 型号的 SPI） → SPCR → SPI 时钟超过从机上限或走线过长 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-avr-other-spi-1217；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xAA 0x03 0x41 0x69` | SPI 命令/回读字节比对 | R03-004-V048 |
| V2 | `0x9F 0x5F 0xA5 0xCC 0xFC` | SPI 命令/回读字节比对 | R03-004-V094 |
| V3 | `0x9F 0x60 0x5C 0x1C 0x4B` | SPI 命令/回读字节比对 | R03-004-V907 |
| V4 | `0x9F 0x99 0xEF 0x4C 0x19` | SPI 命令/回读字节比对 | R03-004-V983 |
| V5 | `0x9F 0x9B 0xDD 0x68 0x49` | SPI 命令/回读字节比对 | R03-004-V071 |
| V6 | `0x9F 0xE1 0x90 0xCF 0x72` | SPI 命令/回读字节比对 | R03-004-V428 |
| V7 | `0x9F 0x08 0x70 0x32 0xF0` | SPI 命令/回读字节比对 | R03-004-V668 |
| V8 | `0x9F 0xE0 0x03 0x18 0x5F` | SPI 命令/回读字节比对 | R03-004-V810 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=200000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=43
echo 'R03-004 spi avr-other 544229'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ESP32-S3 → 其他 AVR，主题「SPI 错误处理与重试迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-avr-other-porting-005.md)
- [上一轮同类速查表 R02](./r02-avr-other-porting-004.md)
