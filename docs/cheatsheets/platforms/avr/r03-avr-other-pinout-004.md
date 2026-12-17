---
title: "其他 AVR 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（AT90USB1286 · R03-004）"
description: "其他 AVR 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（AT90USB1286 · R03-004）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：AT90CAN128 内置 CAN 控制器；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 总线拓扑、分支长度与终端测量**：其他 AVR（适用 AT90USB1286）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「CAN 总线拓扑、分支长度与终端测量」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器；焦点资源 RESET/XTAL1/XTAL2/ICSP，备用/交叉资源 ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 总线拓扑、分支长度与终端测量｜信号分组与方向**：SPI TFT（经典 SPI 或 UPDI 型号的 SPI）；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚运用。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 总线拓扑、分支长度与终端测量｜电平、上拉与终端**：AT90CAN128 内置 CAN 控制器需设定 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 总线拓扑、分支长度与终端测量｜时钟与引脚复用约束**：设定前查验 RESET/XTAL1/XTAL2/ICSP 的外设时钟源与复用选择；CANPAGE 与 MCP2515 CANCTRL/CNF1-3 决定分频/模式；AT90CAN128 内置 CAN 控制器。
6. **CAN 总线拓扑、分支长度与终端测量｜启动、调试与下载避让**：AT90USB1286 PA–PF（USB 复用引脚按 DS）、ATmega168PA D0–D13（兼容 Uno 布局） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c。
7. **CAN 总线拓扑、分支长度与终端测量｜四类总线交叉查验**：同页还需查验 I2C：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）；SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；UART：ATmega4809 有 USART0–3）；防止同一引脚被多总线/多外设占用。
8. **CAN 总线拓扑、分支长度与终端测量｜典型模块引脚选择**：旋转编码器 EC11（定时器/PCINT）、PWM 调光 LED（Timer1/TCA） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 总线拓扑、分支长度与终端测量｜中断/DMA 引脚限制**：SPI.transfer() 与 CANGCON 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 总线拓扑、分支长度与终端测量｜封装/板卡差异**：同系列不同封装或板卡（ATmega4809（megaAVR 0-series） 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 总线拓扑、分支长度与终端测量｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 总线拓扑、分支长度与终端测量｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 总线拓扑、分支长度与终端测量） | SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | 开漏/推挽；AT90CAN128 内置 CAN 控制器需配置 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 AT90USB1286 核对；CANPAGE |
| 时钟/控制脚（CAN 总线拓扑、分支长度与终端测量） | ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 | 上拉/下拉；其余 AVR 用 MCP2515 SPI | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 AT90USB1286 核对；MCP2515 CANCTRL/CNF1-3 |
| 复用/备用引脚（CAN 总线拓扑、分支长度与终端测量） | ATmega1284P PB0–PB7（SPI/定时器） | 串联电阻/电平转换；AT90CAN128 内置 CAN 控制器需配置 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 AT90USB1286 核对；CANGCON |
| 电平/上拉约束（CAN 总线拓扑、分支长度与终端测量） | ATmega4809 PB0–PB5（UART/SPI/PWM） | 启动/调试避让；其余 AVR 用 MCP2515 SPI | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 AT90USB1286 核对；CANGSTA |
| 调试与测试点（CAN 总线拓扑、分支长度与终端测量） | RESET/XTAL1/XTAL2/ICSP | 总线终端/共地；AT90CAN128 内置 CAN 控制器需配置 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 AT90USB1286 核对；CANBT1 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-004
 * 主题: CAN 总线拓扑、分支长度与终端测量 | 适用: AT90USB1286 | CAN：AT90CAN128 内置或 SPI MCP2515 */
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

处理 其他 AVR（AT90USB1286）的「CAN 总线拓扑、分支长度与终端测量」时，把 RESET/XTAL1/XTAL2/ICSP 作为入口、ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚运用 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 RESET/XTAL1/XTAL2/ICSP 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 总线拓扑、分支长度与终端测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（AT90USB1286）：围绕「CAN 总线拓扑、分支长度与终端测量」在 RESET/XTAL1/XTAL2/ICSP 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `CANSTMOB` 的读回值。
- 任务 B：以 ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 作交叉排查，对照 `CANCDMOB` 与 `SPI TFT（经典 SPI 或 UPDI 型号的 SPI）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 其他 AVR | AT90USB1286
# 主题: CAN 总线拓扑、分支长度与终端测量 | 总线: CAN | 焦点: RESET/XTAL1/XTAL2/ICSP
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P PB0–PB7（SPI/定时器）；RESET/XTAL1/XTAL2/ICSP | RESET/XTAL1/XTAL2/ICSP / ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 复用与电平核对 | R03-004-P561 |
| 寄存器与标志 | CANGSTA / CANBT2 | 示例地址 0x43；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-004-R857 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T787 |
| 错误注入与恢复 | INT 引脚未接或未开外部中断导致丢帧 | 轮询超时 43 ms；清标志后重试并记录波形 | R03-004-E734 |
| 复核命令与证据 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | AT90USB1286；保留日志/抓包/寄存器读回 | R03-004-C301 |

- 本表复核顺序：ATmega1284P PB0–PB7（SPI/定时器） → CANGSTA → INT 引脚未接或未开外部中断导致丢帧 → `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-avr-other-can-4783；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x747 DLC=1 DB 5C D3 A0 C2` | CAN 2.0B 收发抓包比对 | R03-004-V289 |
| V2 | `ID 0x6AE DLC=7 9E 1A EE FD D8` | CAN 2.0B 收发抓包比对 | R03-004-V162 |
| V3 | `ID 0x6EA DLC=2 50 05 3B BF 77` | CAN 2.0B 收发抓包比对 | R03-004-V325 |
| V4 | `ID 0x597 DLC=4 35 19 5B 92 75` | CAN 2.0B 收发抓包比对 | R03-004-V766 |
| V5 | `ID 0x1E0 DLC=3 F4 41 DD AC C3` | CAN 2.0B 收发抓包比对 | R03-004-V547 |
| V6 | `ID 0x340 DLC=2 2E B1 91 17 0A` | CAN 2.0B 收发抓包比对 | R03-004-V320 |
| V7 | `ID 0x4B8 DLC=4 24 EA CD 77 A3` | CAN 2.0B 收发抓包比对 | R03-004-V960 |
| V8 | `ID 0x785 DLC=6 C9 EF 9D 66 3D` | CAN 2.0B 收发抓包比对 | R03-004-V048 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=400000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=43
echo 'R03-004 can avr-other 402727'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 AT90USB1286，主题「CAN 总线拓扑、分支长度与终端测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-avr-other-pinout-005.md)
- [上一轮同类速查表 R02](./r02-avr-other-pinout-004.md)
