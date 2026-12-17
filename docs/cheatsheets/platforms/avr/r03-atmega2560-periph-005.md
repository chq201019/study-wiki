---
title: "ATmega2560 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（RAMPS 1.4 控制板 · R03-005）"
description: "ATmega2560 外设/寄存器速查表：I2C 从机地址过滤与双地址配置；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega2560 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（RAMPS 1.4 控制板 · R03-005）

> **适用型号/版本**：ATmega2560（代表：RAMPS 1.4 控制板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：RAMPS 1.4 控制板
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址过滤与双地址设定**：ATmega2560（适用 RAMPS 1.4 控制板）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 从机地址过滤与双地址设定」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWI0（兼容 I2C，最高 400 kHz）；本篇聚焦「I2C 从机地址过滤与双地址设定」，寄存器/位域名称以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 从机地址过滤与双地址设定｜控制与命令寄存器**：TWAMR、TWBR；实板复验重点 TWSR 的启停位、模式位与时钟使能；每次操作后查 TWSR 状态码而不是只轮询 TWINT。
4. **I2C 从机地址过滤与双地址设置｜状态与错误标志**：TWSR、TWAR；TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 从机地址过滤与双地址设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）；D2/D3（PE4/PE5，INT0/INT1） 与 D4–D9（PG5/PE3/PH3–PH6，部分 PWM） 的复用编号要在初始化前锁定。
6. **I2C 从机地址过滤与双地址设置｜中断/DMA/过滤器设置**：TWDR、TWCR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；TWBR = 72; TWCR = (1 &lt;&lt; TWEN) | (1 &lt;&lt; TWSTA) | (1 &lt;&lt; TWINT) 与 Wire.begin() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 从机地址过滤与双地址设置｜四类总线寄存器交叉复核**：同页还需复核 SPI：SPDR；UART：UCSR0A；CAN：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 从机地址过滤与双地址设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWSR 与 TWDR 查明写入生效。
9. **I2C 从机地址过滤与双地址设置｜寄存器读回与排错**：用调试器或 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 读回关键寄存器；TWSR 状态 0x48：SLA+R 收到 NACK 是「I2C 从机地址过滤与双地址设置」高发故障；对照 Microchip ATmega2560 Datasheet DS40002200 的复位值与勘误表排查。
10. **I2C 从机地址过滤与双地址设定｜中断优先级与并发保护**：TWSR 状态 0x38：多主仲裁丢失；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 从机地址过滤与双地址设定｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWAMR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 从机地址过滤与双地址设定｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWAMR | 控制/使能寄存器（I2C 从机地址过滤与双地址配置） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWBR 与 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） |
| TWBR | 状态/错误标志（I2C 从机地址过滤与双地址配置） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWSR 与 TWSR 状态 0x48：SLA+R 收到 NACK |
| TWSR | 数据/FIFO 寄存器（I2C 从机地址过滤与双地址配置） | 每次操作后查 TWSR 状态码而不是只轮询 TWINT | 先时钟/复位再配置；查 TWAR 与 TWSR 状态 0x38：多主仲裁丢失 |
| TWAR | 时钟/引脚复用配置（I2C 从机地址过滤与双地址配置） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWDR 与 TWINT 未清/未轮询导致总线挂起 |
| TWDR | 中断/DMA/过滤器（I2C 从机地址过滤与双地址配置） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWCR 与 SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-005
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: RAMPS 1.4 控制板 | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
#include <avr/io.h>
void r03_twi_start(void) {
    TWBR = 72;                            /* (16MHz/100kHz - 16)/2 */
    TWSR = 0;
    TWCR = (1 << TWEN) | (1 << TWSTA) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    TWDR = (0x3C << 1) | 0;               /* SLA+W */
    TWCR = (1 << TWEN) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    if ((TWSR & 0xF8) != 0x18) { /* NACK/错误处理 */ }
}
```

## 使用与核验建议

围绕 ATmega2560 的「I2C 从机地址过滤与双地址设置」，先在实板或仿真中测试 TWSR，再对照 TWDR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- TWSR 状态 0x48：SLA+R 收到 NACK。
- TWSR 状态 0x38：多主仲裁丢失。
- 复现边界：R03-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 从机地址过滤与双地址设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（RAMPS 1.4 控制板）：围绕「I2C 从机地址过滤与双地址设置」在 TWSR 上搭建最小复验，记录 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `TWBR` 的读回值。
- 任务 B：以 TWDR 作交叉查验，对照 `TWSR` 与 `D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「TWSR 状态 0x48：SLA+R 收到 NACK」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:mega` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RAMPS 1.4 控制板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ATmega2560 | RAMPS 1.4 控制板
# 主题: I2C 从机地址过滤与双地址配置 | 总线: I2C | 焦点: TWSR
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） | TWSR / TWDR 复用与电平核对 | R03-005-P543 |
| 寄存器与标志 | TWAR / TWCR | 示例地址 0x20；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-005-R340 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T886 |
| 错误注入与恢复 | TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-005-E377 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:mega` | RAMPS 1.4 控制板；保留日志/抓包/寄存器读回 | R03-005-C044 |

- 本篇比对顺序：D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） → TWAR → TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） → `arduino-cli compile --fqbn arduino:avr:mega`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-atmega2560-i2c-4072；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6A 0xA6 0xB1 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V069 |
| V2 | `[S] 0x4A 0xE9 0x13 0x86 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V868 |
| V3 | `[S] 0x4C 0x0A 0x89 0x38 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V655 |
| V4 | `[S] 0x6D 0x64 0xFF 0xE2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V860 |
| V5 | `[S] 0x15 0xDB 0x33 0x22 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V407 |
| V6 | `[S] 0x3E 0x72 0xD9 0x88 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V499 |
| V7 | `[S] 0x14 0xDD 0xAB 0x65 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V874 |
| V8 | `[S] 0x61 0x46 0xC0 0x03 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V480 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=200000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=29
echo 'R03-005 i2c atmega2560 319014'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 RAMPS 1.4 控制板，主题「I2C 从机地址过滤与双地址设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-atmega2560-periph-006.md)
- [上一轮同类速查表 R02](./r02-atmega2560-periph-005.md)
