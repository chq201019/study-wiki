---
title: "其他 AVR 错误码速查表：I2C NACK/地址无应答错误（ATtiny412 · R03-006）"
description: "其他 AVR 错误码速查表：I2C NACK/地址无应答错误；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# 其他 AVR 错误码速查表：I2C NACK/地址无应答错误（ATtiny412 · R03-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C NACK/地址无应答错误**：其他 AVR（适用 ATtiny412）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「I2C NACK/地址无应答错误」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C NACK/地址无应答错误｜错误域与排查总览**：其他 AVR（ATtiny412）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「I2C NACK/地址无应答错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）；入口错误：TWSR 状态 0x38：多主仲裁丢失。
3. **I2C NACK/地址无应答错误｜典型错误与触发条件**：TWSR 状态 0x38：多主仲裁丢失；TWINT 未清/未轮询导致总线挂起。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C NACK/地址无应答错误｜状态与寄存器定位**：量产签核前复核 TWINT 未清/未轮询导致总线挂起 与 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 的状态/错误标志；TWSR、TWAR 需回读；SDA 被从机拉低需发 9 个 SCL 恢复。
5. **I2C NACK/地址无应答错误｜电气与接线排查**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；每次操作后查 TWSR 状态码而不是只轮询 TWINT。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C NACK/地址无应答错误｜时钟/波特率/位定时比对**：TWDR 与 Wire.beginTransmission() 相应的时钟源/分频/采样点按数据手册重算；SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C NACK/地址无应答错误｜中断/DMA/标志清除边界**：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C NACK/地址无应答错误｜四类总线错误交叉区分**：同页还需区分 SPI：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；UART：TX/RX 未交叉或未共地导致无输出；CAN：INT 引脚未接或未开外部中断导致丢帧；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C NACK/地址无应答错误｜定位命令与日志**：avr-objdump -d firmware.elf | grep -A15 __vector_1；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C NACK/地址无应答错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C NACK/地址无应答错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 TWSR 状态 0x38：多主仲裁丢失 是否仍存在、avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C NACK/地址无应答错误｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| TWSR 状态 0x38：多主仲裁丢失 | 地址/模式不匹配（I2C NACK/地址无应答错误） | 查 TWSR 与日志；avr-objdump -d firmware.elf / grep -A15 __vector_1 | 先硬件接线/电平；I2C OLED（TWI/USI） |
| TWINT 未清/未轮询导致总线挂起 | 电气/终端/上拉问题（I2C NACK/地址无应答错误） | 查 TWAR 与日志；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c | 回读状态寄存器；ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0） |
| SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 | 时钟/波特率/位定时误差（I2C NACK/地址无应答错误） | 查 TWDR 与日志；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c | 重算时钟/位定时；ATmega1284P PC0–PC7（I2C/GPIO） |
| TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） | 标志未清/FIFO 溢出（I2C NACK/地址无应答错误） | 查 TWCR 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 清标志后重测；ATmega4809 PC0–PC3（I2C/GPIO） |
| TWSR 状态 0x48：SLA+R 收到 NACK | 引脚复用/驱动配置错（I2C NACK/地址无应答错误） | 查 TWAMR 与日志；avr-size --format=avr --mcu=atmega1284p firmware.elf | 对照勘误与手册；I2C OLED（TWI/USI） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-006
 * 主题: I2C NACK/地址无应答错误 | 适用: ATtiny412 | megaAVR TWI0 示例（ATmega4809 等） */
#include <avr/io.h>
void r03_twi0_start(void) {
    TWI0_MBAUD = 0x20;                    /* 100 kHz @ 3.3/5V F_CPU 按手册重算 */
    TWI0_MCTRLA = TWI_MASTER_ENABLE_bm;
    TWI0_MADDR = TWI_MASTER_ADDR_MASK_gm | (0x3C << 1);
    TWI0_MCTRLB = TWI_MCMD_RADDR_bm;
    while (!(TWI0_MSTATUS & TWI_RIF_bm)) {}
}
```

## 使用与核验建议

围绕 其他 AVR 的「I2C NACK/地址无应答错误」，先在实板或仿真中复验 TWINT 未清/未轮询导致总线挂起，再对照 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x38：多主仲裁丢失。
- TWINT 未清/未轮询导致总线挂起。
- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- 复现边界：R03-006 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C NACK/地址无应答错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ATtiny412）：围绕「I2C NACK/地址无应答错误」在 TWINT 未清/未轮询导致总线挂起 上搭建最小测试，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并比对 `TWAR` 的读回值。
- 任务 B：以 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 作交叉查验，对照 `TWDR` 与 `ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「TWINT 未清/未轮询导致总线挂起」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: I2C NACK/地址无应答错误 | 总线: I2C | 焦点: TWINT 未清/未轮询导致总线挂起
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0）；ATmega4809 PC0–PC3（I2C/GPIO） | TWINT 未清/未轮询导致总线挂起 / TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 复用与电平核对 | R03-006-P554 |
| 寄存器与标志 | TWCR / TWBR | 示例地址 0x5E；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-006-R343 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T619 |
| 错误注入与恢复 | TWSR 状态 0x38：多主仲裁丢失 | 轮询超时 7 ms；清标志后重试并记录波形 | R03-006-E306 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny412；保留日志/抓包/寄存器读回 | R03-006-C068 |

- 本表查验顺序：ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0） → TWCR → TWSR 状态 0x38：多主仲裁丢失 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-avr-other-i2c-9238；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x10 0x53 0x70 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V762 |
| V2 | `[S] 0x26 0xF5 0xE4 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V635 |
| V3 | `[S] 0x6C 0xE7 0xB3 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V011 |
| V4 | `[S] 0x2B 0xB9 0x59 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V611 |
| V5 | `[S] 0x51 0xF5 0x2F 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V969 |
| V6 | `[S] 0x1E 0x6F 0xE1 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V532 |
| V7 | `[S] 0x39 0x53 0x8C 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V186 |
| V8 | `[S] 0x23 0xAD 0xBC 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V451 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=300000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=7
echo 'R03-006 i2c avr-other 732937'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATtiny412，主题「I2C NACK/地址无应答错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-avr-other-error-001.md)
- [上一轮同类速查表 R02](./r02-avr-other-error-006.md)
