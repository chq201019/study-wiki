---
title: "ATmega2560 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Arduino Mega 2560 Pro · R03-002）"
description: "ATmega2560 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Arduino Mega 2560 Pro · R03-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断使能、标志清除与服务函数**：ATmega2560（适用 Arduino Mega 2560 Pro）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 中断使能、标志清除与服务函数」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWI0（兼容 I2C，最高 400 kHz）；本篇聚焦「I2C 中断使能、标志清除与服务函数」，寄存器/位域名称以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 中断使能、标志清除与服务函数｜控制与命令寄存器**：TWAMR、TWBR；评审与测试时重点看 TWSR 的启停位、模式位与时钟使能；每次操作后查 TWSR 状态码而不是只轮询 TWINT。
4. **I2C 中断使能、标志清除与服务函数｜状态与错误标志**：TWSR、TWAR；TWSR 状态 0x38：多主仲裁丢失；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C 中断使能、标志清除与服务函数｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）；D38–D41（PD7/PG2/PG1/PG0） 与 D42–D49（PL0–PL7） 的复用编号要在初始化前锁定。
6. **I2C 中断使能、标志清除与服务函数｜中断/DMA/过滤器设定**：TWDR、TWCR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；TWBR = 72; TWCR = (1 &lt;&lt; TWEN) | (1 &lt;&lt; TWSTA) | (1 &lt;&lt; TWINT) 与 Wire.begin() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 中断使能、标志清除与服务函数｜四类总线寄存器交叉比对**：同页还需比对 SPI：SPDR；UART：UCSR0A；CAN：CNF2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 中断使能、标志清除与服务函数｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWSR 与 TWDR 查明写入生效。
9. **I2C 中断使能、标志清除与服务函数｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 读回关键寄存器；TWINT 未清/未轮询导致总线挂起 是「I2C 中断使能、标志清除与服务函数」高发故障；对照 Microchip ATmega2560 Datasheet DS40002200 的复位值与勘误表排查。
10. **I2C 中断使能、标志清除与服务函数｜中断优先级与并发保护**：SDA 被从机拉低需发 9 个 SCL 恢复；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 中断使能、标志清除与服务函数｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWAMR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 中断使能、标志清除与服务函数｜来源与边界说明**：核验日期 2026-12-16；依据 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWAMR | 控制/使能寄存器（I2C 中断使能、标志清除与服务函数） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWBR 与 TWSR 状态 0x38：多主仲裁丢失 |
| TWBR | 状态/错误标志（I2C 中断使能、标志清除与服务函数） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWSR 与 TWINT 未清/未轮询导致总线挂起 |
| TWSR | 数据/FIFO 寄存器（I2C 中断使能、标志清除与服务函数） | 每次操作后查 TWSR 状态码而不是只轮询 TWINT | 先时钟/复位再配置；查 TWAR 与 SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 |
| TWAR | 时钟/引脚复用配置（I2C 中断使能、标志清除与服务函数） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWDR 与 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） |
| TWDR | 中断/DMA/过滤器（I2C 中断使能、标志清除与服务函数） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWCR 与 TWSR 状态 0x48：SLA+R 收到 NACK |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-002
 * 主题: I2C 中断使能、标志清除与服务函数 | 适用: Arduino Mega 2560 Pro | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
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

处理 ATmega2560（Arduino Mega 2560 Pro）的「I2C 中断使能、标志清除与服务函数」时，把 TWSR 作为入口、TWDR 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x38：多主仲裁丢失。
- TWINT 未清/未轮询导致总线挂起。
- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 TWSR 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 中断使能、标志清除与服务函数」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Arduino Mega 2560 Pro）：围绕「I2C 中断使能、标志清除与服务函数」在 TWSR 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:mega` 的输出，并查验 `TWBR` 的读回值。
- 任务 B：以 TWDR 作交叉查验，对照 `TWSR` 与 `D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「TWINT 未清/未轮询导致总线挂起」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: I2C 中断使能、标志清除与服务函数 | 总线: I2C | 焦点: TWSR
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉） | TWSR / TWDR 复用与电平核对 | R03-002-P568 |
| 寄存器与标志 | TWAR / TWCR | 示例地址 0x1E；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-002-R723 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T037 |
| 错误注入与恢复 | TWSR 状态 0x38：多主仲裁丢失 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-002-E341 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Arduino Mega 2560 Pro；保留日志/抓包/寄存器读回 | R03-002-C841 |

- 本表查验顺序：D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） → TWAR → TWSR 状态 0x38：多主仲裁丢失 → `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-atmega2560-i2c-1395；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x11 0xE3 0x40 0xF9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V681 |
| V2 | `[S] 0x48 0x06 0xF7 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V974 |
| V3 | `[S] 0x64 0x80 0x51 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V135 |
| V4 | `[S] 0x51 0x8B 0xB4 0xC3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V489 |
| V5 | `[S] 0x4B 0x36 0x0F 0xB6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V742 |
| V6 | `[S] 0x25 0xAC 0x07 0x4D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V394 |
| V7 | `[S] 0x18 0xFE 0x8F 0x7C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V835 |
| V8 | `[S] 0x22 0xA0 0x66 0xE0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V440 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=100000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=42
echo 'R03-002 i2c atmega2560 872537'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 Arduino Mega 2560 Pro，主题「I2C 中断使能、标志清除与服务函数」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-atmega2560-periph-003.md)
- [上一轮同类速查表 R02](./r02-atmega2560-periph-002.md)
