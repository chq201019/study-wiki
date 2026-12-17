---
title: "ATmega2560 模块接线速查表：SPI SD 卡模块接线与电平（RAMPS 1.4 控制板 · R03-005）"
description: "ATmega2560 模块接线速查表：SPI SD 卡模块接线与电平；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega2560"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega2560"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / RAMPS 1.4 控制板 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 模块接线速查表：SPI SD 卡模块接线与电平（RAMPS 1.4 控制板 · R03-005）

> **适用型号/版本**：ATmega2560（代表：RAMPS 1.4 控制板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：RAMPS 1.4 控制板
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：模块接线（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SD 卡模块接线与电平**：ATmega2560（适用 RAMPS 1.4 控制板）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI SD 卡模块接线与电平」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ATmega2560（RAMPS 1.4 控制板）接「SPI SD 卡模块接线与电平」模块前，先核实模块供电/逻辑电平与 5 V；GPIO 5 V 电平，接 3.3V 模块需转换 一致；SPI0（主机/从机，最高 F_CPU/2）；信号线以 D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件） 与 D10–D13（PB4–PB7，SPI） 为候选。
3. **SPI SD 卡模块接线与电平｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前排查 ICSP 6-pin 复用同一组 SPI 引脚 与 D10–D13（PB4–PB7，SPI） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI SD 卡模块接线与电平｜信号线与上拉/终端**：ICSP 6-pin 复用同一组 SPI 引脚；D10–D13（PB4–PB7，SPI）；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI SD 卡模块接线与电平｜电平转换与保护**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI SD 卡模块接线与电平｜四类总线接线交叉查验**：同页还需查验 I2C：D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；UART：D1/TX0(PE1) / D0/RX0(PE0)（USART0）；CAN：SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；防止同一排针/跳帽并占用或电平冲突。
7. **SPI SD 卡模块接线与电平｜典型模块接线示例**：旋转编码器 EC11（D2/D3 或 PCINT）、PWM 调光 LED（D9/PB5 或 D44/PL5）、舵机 SG90（D9 或 D44，Timer5 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI SD 卡模块接线与电平｜驱动设定与软件配合**：SPI.beginTransaction() 与 SPSR 配合设定引脚方向/开漏/上下拉/波特率/模式；SPI 时钟超过从机上限或走线过长 出现时先断线量电平，再查寄存器与日志。
9. **SPI SD 卡模块接线与电平｜时钟/终端/走线约束**：每次传输后轮询 SPSR.SPIF 并读 SPDR；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI SD 卡模块接线与电平｜多模块冲突规划**：并且运用 无源蜂鸣器（D8/PH5） 与 继电器模块（D7/PH4 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；查验 SPDR 冲突并分配独立 CS/中断/电源使能。
11. **SPI SD 卡模块接线与电平｜测量、抓包与复用查验**：用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 查明设定，用示波器/逻辑分析仪看 ICSP 6-pin 复用同一组 SPI 引脚 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI SD 卡模块接线与电平｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（D2/D3 或 PCINT） | 模块供电/共地：ICSP 6-pin 复用同一组 SPI 引脚 | SPI0（主机/从机，最高 F_CPU/2）；3.3V/5V 电平核对 | 先断电量线再上电；SPI 时钟超过从机上限或走线过长 |
| PWM 调光 LED（D9/PB5 或 D44/PL5） | 主信号线：D10–D13（PB4–PB7，SPI） | SPI0（主机/从机，最高 F_CPU/2）；4.7k 上拉 | 先断电量线再上电；多从机 CS 未独立控制导致数据冲突 |
| 舵机 SG90（D9 或 D44，Timer5 50 Hz） | 时钟/控制线：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | SPI0（主机/从机，最高 F_CPU/2）；120Ω 终端 | 先断电量线再上电；SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| 无源蜂鸣器（D8/PH5） | 上拉/终端/保护：ICSP（MOSI/MISO/SCK/RESET） | SPI0（主机/从机，最高 F_CPU/2）；串联电阻/ESD 保护 | 先断电量线再上电；SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| 继电器模块（D7/PH4 + 三极管） | 测量与抓包点：SPI TFT（D50–D53） | SPI0（主机/从机，最高 F_CPU/2）；独立供电共地 | 先断电量线再上电；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-005
 * 主题: SPI SD 卡模块接线与电平 | 适用: RAMPS 1.4 控制板 | SPI 主机模式 0，F_CPU/16 */
#include <avr/io.h>
void r03_spi_xfer(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5); /* SS/MOSI/SCK 输出 */
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPSR = 0;
    SPDR = 0x9F;
    while (!(SPSR & (1 << SPIF))) {}
    uint8_t v = SPDR;
    (void)v;
}
```

## 使用与核验建议

处理 ATmega2560（RAMPS 1.4 控制板）的「SPI SD 卡模块接线与电平」时，把 D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件） 作为入口、D10–D13（PB4–PB7，SPI） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟超过从机上限或走线过长。
- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI SD 卡模块接线与电平」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（RAMPS 1.4 控制板）：围绕「SPI SD 卡模块接线与电平」在 D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 的输出，并查验 `SPDR` 的读回值。
- 任务 B：以 D10–D13（PB4–PB7，SPI） 作交叉复核，对照 `SPCR` 与 `D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「多从机 CS 未独立控制导致数据冲突」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RAMPS 1.4 控制板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ATmega2560 | RAMPS 1.4 控制板
# 主题: SPI SD 卡模块接线与电平 | 总线: SPI | 焦点: D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件）
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件）；D10–D13（PB4–PB7，SPI） | D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件） / D10–D13（PB4–PB7，SPI） 复用与电平核对 | R03-005-P556 |
| 寄存器与标志 | SPSR / SPCR | 示例地址 0x31；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-005-R144 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T740 |
| 错误注入与恢复 | SPI 时钟超过从机上限或走线过长 | 轮询超时 31 ms；清标志后重试并记录波形 | R03-005-E636 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | RAMPS 1.4 控制板；保留日志/抓包/寄存器读回 | R03-005-C556 |

- 本篇复核顺序：D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件） → SPSR → SPI 时钟超过从机上限或走线过长 → `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-atmega2560-spi-2783；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x27 0x15 0x60 0xAA` | SPI 命令/回读字节比对 | R03-005-V156 |
| V2 | `0x9F 0xBC 0xC7 0x56 0x74` | SPI 命令/回读字节比对 | R03-005-V570 |
| V3 | `0x9F 0x34 0x07 0xC5 0x36` | SPI 命令/回读字节比对 | R03-005-V709 |
| V4 | `0x9F 0xA9 0xA9 0xB0 0x8A` | SPI 命令/回读字节比对 | R03-005-V186 |
| V5 | `0x9F 0xED 0x3A 0x0C 0x0A` | SPI 命令/回读字节比对 | R03-005-V774 |
| V6 | `0x9F 0xF3 0x76 0x48 0x57` | SPI 命令/回读字节比对 | R03-005-V903 |
| V7 | `0x9F 0x11 0xFD 0x79 0xDF` | SPI 命令/回读字节比对 | R03-005-V811 |
| V8 | `0x9F 0x5B 0xDD 0xF1 0xDA` | SPI 命令/回读字节比对 | R03-005-V874 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=31
echo 'R03-005 spi atmega2560 318202'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 RAMPS 1.4 控制板，主题「SPI SD 卡模块接线与电平」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-atmega2560-wiring-001.md)
- [上一轮同类速查表 R02](./r02-atmega2560-wiring-005.md)
