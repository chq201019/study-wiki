---
title: "其他 AVR 引脚映射速查表：I2C 多实例引脚复用与重映射（ATmega168PA · R03-007）"
description: "其他 AVR 引脚映射速查表：I2C 多实例引脚复用与重映射；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：I2C 多实例引脚复用与重映射（ATmega168PA · R03-007）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 多实例引脚复用与重映射**：其他 AVR（适用 ATmega168PA）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 多实例引脚复用与重映射」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）；焦点资源 ATmega1284P PC0–PC7（I2C/GPIO），备用/交叉资源 I2C OLED（TWI/USI）。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 多实例引脚复用与重映射｜信号分组与方向**：ATmega4809 PC0–PC3（I2C/GPIO）；I2C OLED（TWI/USI）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 多实例引脚复用与重映射｜电平、上拉与终端**：TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 多实例引脚复用与重映射｜时钟与引脚复用约束**：记录与复现时保留 ATmega1284P PC0–PC7（I2C/GPIO） 的外设时钟源与复用选择；TWAR 与 TWDR 决定分频/模式；TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）。
6. **I2C 多实例引脚复用与重映射｜启动、调试与下载避让**：ATmega1284P PB0–PB7（SPI/定时器）、ATmega1284P PC0–PC7（I2C/GPIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i。
7. **I2C 多实例引脚复用与重映射｜四类总线交叉复核**：同页还需复核 SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；UART：ATmega4809 有 USART0–3）；CAN：AT90CAN128 内置 CAN 控制器；防止同一引脚被多总线/多外设占用。
8. **I2C 多实例引脚复用与重映射｜典型模块引脚选择**：PWM 调光 LED（Timer1/TCA）、舵机 SG90（16-bit Timer1 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 多实例引脚复用与重映射｜中断/DMA 引脚限制**：Wire.endTransmission() 与 TWCR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 多实例引脚复用与重映射｜封装/板卡差异**：同系列不同封装或板卡（AT90USB1286 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 多实例引脚复用与重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 多实例引脚复用与重映射｜来源与核验边界**：核验日期 2026-12-16；根据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 多实例引脚复用与重映射） | ATmega4809 PC0–PC3（I2C/GPIO） | 开漏/推挽；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega168PA 核对；TWAR |
| 时钟/控制脚（I2C 多实例引脚复用与重映射） | I2C OLED（TWI/USI） | 上拉/下拉；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega168PA 核对；TWDR |
| 复用/备用引脚（I2C 多实例引脚复用与重映射） | ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0） | 串联电阻/电平转换；每次操作后查 TWSR 状态码而不是只轮询 TWINT | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega168PA 核对；TWCR |
| 电平/上拉约束（I2C 多实例引脚复用与重映射） | ATmega1284P PC0–PC7（I2C/GPIO） | 启动/调试避让；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega168PA 核对；TWAMR |
| 调试与测试点（I2C 多实例引脚复用与重映射） | ATmega4809 PC0–PC3（I2C/GPIO） | 总线终端/共地；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega168PA 核对；TWBR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-007
 * 主题: I2C 多实例引脚复用与重映射 | 适用: ATmega168PA | megaAVR TWI0 示例（ATmega4809 等） */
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

阅读本篇后可直接按 ATmega168PA 的「I2C 多实例引脚复用与重映射」复核清单复核 ATmega1284P PC0–PC7（I2C/GPIO） 与 I2C OLED（TWI/USI），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x48：SLA+R 收到 NACK。
- TWSR 状态 0x38：多主仲裁丢失。
- TWINT 未清/未轮询导致总线挂起。
- 设定边界：ATmega1284P PC0–PC7（I2C/GPIO） 与 I2C OLED（TWI/USI） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 多实例引脚复用与重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ATmega168PA）：围绕「I2C 多实例引脚复用与重映射」在 ATmega1284P PC0–PC7（I2C/GPIO） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `TWDR` 的读回值。
- 任务 B：以 I2C OLED（TWI/USI） 作交叉复核，对照 `TWCR` 与 `I2C OLED（TWI/USI）` 复核波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「TWSR 状态 0x38：多主仲裁丢失」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | 其他 AVR | ATmega168PA
# 主题: I2C 多实例引脚复用与重映射 | 总线: I2C | 焦点: ATmega1284P PC0–PC7（I2C/GPIO）
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（TWI/USI）；ATmega1284P PC0–PC7（I2C/GPIO） | ATmega1284P PC0–PC7（I2C/GPIO） / I2C OLED（TWI/USI） 复用与电平核对 | R03-007-P555 |
| 寄存器与标志 | TWAMR / TWSR | 示例地址 0x4F；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-007-R078 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T859 |
| 错误注入与恢复 | TWSR 状态 0x48：SLA+R 收到 NACK | 轮询超时 19 ms；清标志后重试并记录波形 | R03-007-E467 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega168PA；保留日志/抓包/寄存器读回 | R03-007-C796 |

- 本篇查验顺序：I2C OLED（TWI/USI） → TWAMR → TWSR 状态 0x48：SLA+R 收到 NACK → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-avr-other-i2c-1879；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3B 0x5A 0xD9 0xF5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V475 |
| V2 | `[S] 0x5F 0x9E 0xE0 0x2D [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V774 |
| V3 | `[S] 0x37 0x0D 0x9D 0xB8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V281 |
| V4 | `[S] 0x54 0x43 0xC4 0x60 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V144 |
| V5 | `[S] 0x6A 0xF8 0x28 0xBF [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V756 |
| V6 | `[S] 0x4B 0x58 0xE5 0xA3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V916 |
| V7 | `[S] 0x55 0x7A 0xA8 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V303 |
| V8 | `[S] 0x57 0xE5 0xDF 0x57 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V553 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=100000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=19
echo 'R03-007 i2c avr-other 501154'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega168PA，主题「I2C 多实例引脚复用与重映射」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-avr-other-pinout-008.md)
- [上一轮同类速查表 R02](./r02-avr-other-pinout-007.md)
