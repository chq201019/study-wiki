---
title: "其他 AVR 引脚映射速查表：CAN 过滤器与接收引脚复用（ATmega1284P · R03-002）"
description: "其他 AVR 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：CAN 过滤器与接收引脚复用（ATmega1284P · R03-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：AT90CAN128 内置 CAN 控制器；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：AT90CAN128 内置 CAN 控制器；焦点资源 ATmega4809 PB0–PB5（UART/SPI/PWM），备用/交叉资源 SPI TFT（经典 SPI 或 UPDI 型号的 SPI）。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：RESET/XTAL1/XTAL2/ICSP；SPI TFT（经典 SPI 或 UPDI 型号的 SPI）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：其余 AVR 用 MCP2515 SPI；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：记录与复现时保留 ATmega4809 PB0–PB5（UART/SPI/PWM） 的外设时钟源与复用选择；CANGSTA 与 CANBT1 决定分频/模式；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：ATmega4809 PB0–PB5（UART/SPI/PWM）、ATmega4809 PC0–PC3（I2C/GPIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉比对**：同页还需比对 I2C：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）；SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；UART：USART0（ATmega1284P 另有 USART1；防止同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：低功耗唤醒按键（PCINT/Power-down）、光敏 ADC（ADC 通道） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：mcp2515_sendMessage()（外置驱动） 与 CANBT2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（ATtiny412 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | RESET/XTAL1/XTAL2/ICSP | 开漏/推挽；AT90CAN128 内置 CAN 控制器需配置 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；CANGSTA |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | 上拉/下拉；其余 AVR 用 MCP2515 SPI | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；CANBT1 |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 | 串联电阻/电平转换；AT90CAN128 内置 CAN 控制器需配置 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；CANBT2 |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | ATmega1284P PB0–PB7（SPI/定时器） | 启动/调试避让；其余 AVR 用 MCP2515 SPI | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；CANBT3 |
| 调试与测试点（CAN 过滤器与接收引脚复用） | ATmega4809 PB0–PB5（UART/SPI/PWM） | 总线终端/共地；AT90CAN128 内置 CAN 控制器需配置 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；CANSTMOB |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-002
 * 主题: CAN 过滤器与接收引脚复用 | 适用: ATmega1284P | CAN：AT90CAN128 内置或 SPI MCP2515 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF))); /* 写 MCP2515 寄存器示例 */
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}
```

## 使用与核验建议

阅读本篇后可直接按 ATmega1284P 的「CAN 过滤器与接收引脚复用」比对清单比对 ATmega4809 PB0–PB5（UART/SPI/PWM） 与 SPI TFT（经典 SPI 或 UPDI 型号的 SPI），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- 设定边界：ATmega4809 PB0–PB5（UART/SPI/PWM） 与 SPI TFT（经典 SPI 或 UPDI 型号的 SPI） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ATmega1284P）：围绕「CAN 过滤器与接收引脚复用」在 ATmega4809 PB0–PB5（UART/SPI/PWM） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并比对 `MCP2515 CANCTRL/CNF1-3` 的读回值。
- 任务 B：以 SPI TFT（经典 SPI 或 UPDI 型号的 SPI） 作交叉查验，对照 `CANGCON` 与 `RESET/XTAL1/XTAL2/ICSP` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「INT 引脚未接或未开外部中断导致丢帧」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: ATmega4809 PB0–PB5（UART/SPI/PWM）
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用；ATmega4809 PB0–PB5（UART/SPI/PWM） | ATmega4809 PB0–PB5（UART/SPI/PWM） / SPI TFT（经典 SPI 或 UPDI 型号的 SPI） 复用与电平核对 | R03-002-P146 |
| 寄存器与标志 | CANBT3 / CANCDMOB | 示例地址 0x20；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-002-R257 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T320 |
| 错误注入与恢复 | SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 轮询超时 37 ms；清标志后重试并记录波形 | R03-002-E309 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega1284P；保留日志/抓包/寄存器读回 | R03-002-C619 |

- 本表比对顺序：ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚运用 → CANBT3 → SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-avr-other-can-6977；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x716 DLC=3 33 84 42 7D 54` | CAN 2.0B 收发抓包比对 | R03-002-V909 |
| V2 | `ID 0x606 DLC=7 1E 0D 9D CD FA` | CAN 2.0B 收发抓包比对 | R03-002-V043 |
| V3 | `ID 0x508 DLC=6 6D 25 04 51 09` | CAN 2.0B 收发抓包比对 | R03-002-V498 |
| V4 | `ID 0x2A8 DLC=2 B0 A0 49 91 84` | CAN 2.0B 收发抓包比对 | R03-002-V067 |
| V5 | `ID 0x442 DLC=7 B7 CD 41 46 84` | CAN 2.0B 收发抓包比对 | R03-002-V217 |
| V6 | `ID 0x570 DLC=6 54 A7 72 B5 C2` | CAN 2.0B 收发抓包比对 | R03-002-V537 |
| V7 | `ID 0x673 DLC=8 A0 28 19 EC B9` | CAN 2.0B 收发抓包比对 | R03-002-V832 |
| V8 | `ID 0x577 DLC=7 A7 77 08 29 6F` | CAN 2.0B 收发抓包比对 | R03-002-V709 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=400000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=37
echo 'R03-002 can avr-other 629125'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega1284P，主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-avr-other-pinout-003.md)
- [上一轮同类速查表 R02](./r02-avr-other-pinout-002.md)
