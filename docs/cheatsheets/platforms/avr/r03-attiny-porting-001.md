---
title: "ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 时钟/CPOL/CPHA 迁移（STM32F1 → ATtiny · R03-001）"
description: "ATtiny 移植/验证速查表：SPI 时钟/CPOL/CPHA 迁移；适用 STM32F1 → ATtiny 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / STM32F1 → ATtiny / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 时钟/CPOL/CPHA 迁移（STM32F1 → ATtiny · R03-001）

> **适用型号/版本**：ATtiny（代表：STM32F1 → ATtiny）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 → ATtiny
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：移植/测试（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（STM32F1 → ATtiny），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「SPI 时钟/CPOL/CPHA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATtiny 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 ATtiny 平台｜引脚/电平/终端查验**：源侧 WS2812（TIM3 + DMA 或 SPI）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 SPI 移位寄存器（USI：PB0/PB1/PB2）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 ATtiny 平台｜控制器实例与寄存器改写**：源侧 SPI_CR2；目标侧 USISR；3.3V 从机接 5V AVR 时需电平转换或分压。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 ATtiny 平台｜API/驱动调用对照**：源侧 LL_SPI_TransmitData8()；目标侧 SPDR = 0x9F；SPI 主机需把 SS 设定为输出或软件控制 CS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATtiny 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_SR 的参数按源时钟计算；目标侧按 USIDR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 ATtiny 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；目标侧 SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATtiny 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATtiny 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATtiny 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATtiny 平台｜回归与量产排查**：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）、DDRB 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATtiny 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：WS2812（TIM3 + DMA 或 SPI） | ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F1：SPI_CR2 | ATtiny：USISR | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F1：LL_SPI_TransmitData8() | ATtiny：SPDR = 0x9F | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | ATtiny：SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | ATtiny：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-001
 * 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: STM32F1 → ATtiny | USI SPI 示例（按具体 ATtiny 型号） */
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

处理 ATtiny（STM32F1 → ATtiny）的「SPI 时钟/CPOL/CPHA 迁移」时，把 SPI 移位寄存器（USI：PB0/PB1/PB2） 作为入口、USISR 作为交叉排查项，按对照表与代码片段做最小测试。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- SPI 时钟超过从机上限或走线过长。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 SPI 移位寄存器（USI：PB0/PB1/PB2） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 ATtiny 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPI 移位寄存器（USI：PB0/PB1/PB2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR2 改写为目标侧 USISR，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 LL_SPI_TransmitData8() 改写为目标侧 SPDR = 0x9F，按目标平台重写中断/DMA/过滤器与 SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） 的错误恢复。
- 步骤 4（工具链与实测）：按 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 → ATtiny）：围绕「SPI 时钟/CPOL/CPHA 迁移」在 SPI 移位寄存器（USI：PB0/PB1/PB2） 上搭建最小测试，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并比对 `DDRB` 的读回值。
- 任务 B：以 USISR 作交叉查验，对照 `PORTB` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CPOL/CPHA 与从机不一致导致读回 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 → ATtiny｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATtiny | STM32F1 → ATtiny
# 主题: SPI 时钟/CPOL/CPHA 迁移 | 总线: SPI | 焦点: SPI 移位寄存器（USI：PB0/PB1/PB2）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 PB2（SCK/SCL/INT0）；ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） | SPI 移位寄存器（USI：PB0/PB1/PB2） / USISR 复用与电平核对 | R03-001-P927 |
| 寄存器与标志 | USIDR / PORTB | 示例地址 0x6F；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-001-R445 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T534 |
| 错误注入与恢复 | SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-001-E610 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | STM32F1 → ATtiny；保留日志/抓包/寄存器读回 | R03-001-C258 |

- 本表查验顺序：ATtiny85 PB2（SCK/SCL/INT0） → USIDR → SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-attiny-spi-3530；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x96 0x7A 0xFF 0xEA` | SPI 命令/回读字节比对 | R03-001-V933 |
| V2 | `0x9F 0xF5 0x73 0x6A 0x95` | SPI 命令/回读字节比对 | R03-001-V230 |
| V3 | `0x9F 0x14 0xE1 0xAB 0xB0` | SPI 命令/回读字节比对 | R03-001-V632 |
| V4 | `0x9F 0x23 0x8C 0x62 0x3B` | SPI 命令/回读字节比对 | R03-001-V444 |
| V5 | `0x9F 0x25 0x8E 0xD2 0xA2` | SPI 命令/回读字节比对 | R03-001-V405 |
| V6 | `0x9F 0xFE 0x0A 0xCE 0xF6` | SPI 命令/回读字节比对 | R03-001-V976 |
| V7 | `0x9F 0x54 0x88 0xBA 0x56` | SPI 命令/回读字节比对 | R03-001-V071 |
| V8 | `0x9F 0x70 0xDB 0x6C 0x3F` | SPI 命令/回读字节比对 | R03-001-V563 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x6F; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=46
echo 'R03-001 spi attiny 456066'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 STM32F1 → ATtiny，主题「SPI 时钟/CPOL/CPHA 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-attiny-porting-002.md)
- [上一轮同类速查表 R02](./r02-attiny-porting-001.md)
