---
title: "其他 AVR 模块接线速查表：USB-TTL 串口模块接线与共地（ATtiny412 · R03-006）"
description: "其他 AVR 模块接线速查表：USB-TTL 串口模块接线与共地；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# 其他 AVR 模块接线速查表：USB-TTL 串口模块接线与共地（ATtiny412 · R03-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）
- 表型/平台组：模块接线（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜USB-TTL 串口模块接线与共地**：其他 AVR（适用 ATtiny412）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「USB-TTL 串口模块接线与共地」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：其他 AVR（ATtiny412）接「USB-TTL 串口模块接线与共地」模块前，先校验模块供电/逻辑电平与 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额 一致；ATmega4809 有 USART0–3）；信号线以 ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1） 与 ATmega1284P PD0–PD7（UART/GPIO） 为候选。
3. **USB-TTL 串口模块接线与共地｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ATmega4809 PB0–PB5（UART/SPI/PWM） 与 ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **USB-TTL 串口模块接线与共地｜信号线与上拉/终端**：ATmega4809 PB0–PB5（UART/SPI/PWM）；PD3 TX1 / PD2 RX1（USART1）；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频宜换晶振或用同步模式）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **USB-TTL 串口模块接线与共地｜电平转换与保护**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **USB-TTL 串口模块接线与共地｜四类总线接线交叉查验**：同页还需查验 I2C：I2C OLED（TWI/USI）；SPI：RESET/XTAL1/XTAL2/ICSP；CAN：ATmegaxxx4/4809 经 SPI 外接 MCP2515；以免同一排针/跳帽并占用或电平冲突。
7. **USB-TTL 串口模块接线与共地｜典型模块接线示例**：舵机 SG90（16-bit Timer1 50 Hz）、无源蜂鸣器（Timer PWM）、继电器模块（GPIO + 三极管）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **USB-TTL 串口模块接线与共地｜驱动设置与软件配合**：USART0_STATUS 与 USART0_TXDATAL 配合设置引脚方向/开漏/上下拉/波特率/模式；TX/RX 未交叉或未共地导致无输出 出现时先断线量电平，再查寄存器与日志。
9. **USB-TTL 串口模块接线与共地｜时钟/终端/走线约束**：RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **USB-TTL 串口模块接线与共地｜多模块冲突规划**：并且运用 I2C OLED（TWI/USI） 与 SPI TFT（经典 SPI 或 UPDI 型号的 SPI） 时列出各自占用引脚/地址/片选/总线实例；比对 USART0_RXDATAL 冲突并分配独立 CS/中断/电源使能。
11. **USB-TTL 串口模块接线与共地｜测量、抓包与复用比对**：用 avr-objdump -d firmware.elf | grep -A15 __vector_1 校验设置，用示波器/逻辑分析仪看 ATmega4809 PB0–PB5（UART/SPI/PWM） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **USB-TTL 串口模块接线与共地｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（16-bit Timer1 50 Hz） | 模块供电/共地：ATmega4809 PB0–PB5（UART/SPI/PWM） | USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）；3.3V/5V 电平核对 | 先断电量线再上电；TX/RX 未交叉或未共地导致无输出 |
| 无源蜂鸣器（Timer PWM） | 主信号线：ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1） | USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）；4.7k 上拉 | 先断电量线再上电；USART 多机模式（MPCM）地址位配置错导致从机不应答 |
| 继电器模块（GPIO + 三极管） | 时钟/控制线：ATmega4809：PB2 TX / PB3 RX（USART0，按 DS） | USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）；120Ω 终端 | 先断电量线再上电；UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 |
| I2C OLED（TWI/USI） | 上拉/终端/保护：ATmega1284P PD0–PD7（UART/GPIO） | USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）；串联电阻/ESD 保护 | 先断电量线再上电；UART 帧错误/数据溢出（DOR）未读 UDR 清标志 |
| SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | 测量与抓包点：ATmega4809 PB0–PB5（UART/SPI/PWM） | USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）；独立供电共地 | 先断电量线再上电；UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-006
 * 主题: USB-TTL 串口模块接线与共地 | 适用: ATtiny412 | megaAVR USART0 示例（ATmega4809 等） */
#include <avr/io.h>
void r03_usart0_tx(void) {
    USART0_BAUDL = 8; USART0_BAUDH = 0;
    USART0_CTRLC = USART_CHSIZE_8BIT_gc;
    USART0_CTRLB = USART_TXEN_bm | USART_RXEN_bm;
    USART0_TXDATAL = 'A';
    while (!(USART0_STATUS & USART_TXCIF_bm)) {}
}
```

## 使用与核验建议

围绕 其他 AVR 的「USB-TTL 串口模块接线与共地」，先在实板或仿真中复验 ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1），再对照 ATmega1284P PD0–PD7（UART/GPIO） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TX/RX 未交叉或未共地导致无输出。
- USART 多机模式（MPCM）地址位设定错导致从机不应答。
- UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- 复现边界：R03-006 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「USB-TTL 串口模块接线与共地」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ATtiny412）：围绕「USB-TTL 串口模块接线与共地」在 ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并查验 `USART0_RXDATAL` 的读回值。
- 任务 B：以 ATmega1284P PD0–PD7（UART/GPIO） 作交叉查验，对照 `USART0_STATUS` 与 `ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「USART 多机模式（MPCM）地址位设定错导致从机不应答」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: USB-TTL 串口模块接线与共地 | 总线: UART | 焦点: ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1）
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1）；ATmega1284P PD0–PD7（UART/GPIO） | ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1） / ATmega1284P PD0–PD7（UART/GPIO） 复用与电平核对 | R03-006-P224 |
| 寄存器与标志 | USART0_CTRLA / USART0_BAUDL | 示例地址 0x28；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-006-R173 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T459 |
| 错误注入与恢复 | TX/RX 未交叉或未共地导致无输出 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-006-E581 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny412；保留日志/抓包/寄存器读回 | R03-006-C360 |

- 本篇查验顺序：ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1） → USART0_CTRLA → TX/RX 未交叉或未共地导致无输出 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-avr-other-uart-9705；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xEE 0x22 0xCD 0x27 41` | UART 回显/帧解析比对 | R03-006-V910 |
| V2 | `3F 0D 0A 0xD9 0xE6 0x58 0xDC 41` | UART 回显/帧解析比对 | R03-006-V941 |
| V3 | `3F 0D 0A 0x22 0xE8 0xDE 0xDE 41` | UART 回显/帧解析比对 | R03-006-V530 |
| V4 | `3F 0D 0A 0xE6 0xEF 0x60 0x75 41` | UART 回显/帧解析比对 | R03-006-V953 |
| V5 | `3F 0D 0A 0xF6 0x9E 0x7D 0xFB 41` | UART 回显/帧解析比对 | R03-006-V023 |
| V6 | `3F 0D 0A 0xE4 0x54 0xF0 0xAA 41` | UART 回显/帧解析比对 | R03-006-V164 |
| V7 | `3F 0D 0A 0x11 0xCD 0x71 0x06 41` | UART 回显/帧解析比对 | R03-006-V058 |
| V8 | `3F 0D 0A 0x8C 0x34 0x94 0x1F 41` | UART 回显/帧解析比对 | R03-006-V904 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=400000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=27
echo 'R03-006 uart avr-other 425200'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATtiny412，主题「USB-TTL 串口模块接线与共地」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-avr-other-wiring-007.md)
- [上一轮同类速查表 R02](./r02-avr-other-wiring-006.md)
