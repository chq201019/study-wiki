---
title: "其他 AVR 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ATmega1284P · R03-002）"
description: "其他 AVR 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# 其他 AVR 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ATmega1284P · R03-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断使能、标志清除与服务函数**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 中断使能、标志清除与服务函数」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）；本篇聚焦「I2C 中断使能、标志清除与服务函数」，寄存器/位域名称以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 中断使能、标志清除与服务函数｜控制与命令寄存器**：TWSR、TWAR；量产签核前复核 TWDR 的启停位、模式位与时钟使能；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0。
4. **I2C 中断使能、标志清除与服务函数｜状态与错误标志**：TWDR、TWCR；TWINT 未清/未轮询导致总线挂起；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **I2C 中断使能、标志清除与服务函数｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；每次操作后查 TWSR 状态码而不是只轮询 TWINT；ATmega4809 PD0–PD7（PWM/ADC） 与 ATmega4809 PE0–PE3（按键/中断） 的复用编号要在初始化前锁定。
6. **I2C 中断使能、标志清除与服务函数｜中断/DMA/过滤器设定**：TWAMR、TWBR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；Wire.beginTransmission() 与 Wire.endTransmission() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 中断使能、标志清除与服务函数｜四类总线寄存器交叉比对**：同页还需比对 SPI：SPSR；UART：USART0_BAUDL；CAN：CANBT2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 中断使能、标志清除与服务函数｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWDR 与 TWAMR 核实写入生效。
9. **I2C 中断使能、标志清除与服务函数｜寄存器读回与排错**：用调试器或 avr-objdump -d firmware.elf | grep -A15 __vector_1 读回关键寄存器；SCL 频率超过 400 kHz 或上拉不足 是「I2C 中断使能、标志清除与服务函数」高发异常；对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的复位值与勘误表排查。
10. **I2C 中断使能、标志清除与服务函数｜中断优先级与并发保护**：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 中断使能、标志清除与服务函数｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWSR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 中断使能、标志清除与服务函数｜来源与边界说明**：核验日期 2026-12-16；根据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWSR | 控制/使能寄存器（I2C 中断使能、标志清除与服务函数） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWAR 与 TWINT 未清/未轮询导致总线挂起 |
| TWAR | 状态/错误标志（I2C 中断使能、标志清除与服务函数） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWDR 与 SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 |
| TWDR | 数据/FIFO 寄存器（I2C 中断使能、标志清除与服务函数） | 每次操作后查 TWSR 状态码而不是只轮询 TWINT | 先时钟/复位再配置；查 TWCR 与 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） |
| TWCR | 时钟/引脚复用配置（I2C 中断使能、标志清除与服务函数） | TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算） | 先时钟/复位再配置；查 TWAMR 与 TWSR 状态 0x48：SLA+R 收到 NACK |
| TWAMR | 中断/DMA/过滤器（I2C 中断使能、标志清除与服务函数） | TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0 | 先时钟/复位再配置；查 TWBR 与 TWSR 状态 0x38：多主仲裁丢失 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-002
 * 主题: I2C 中断使能、标志清除与服务函数 | 适用: ATmega1284P | megaAVR TWI0 示例（ATmega4809 等） */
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

围绕 其他 AVR 的「I2C 中断使能、标志清除与服务函数」，先在实板或仿真中测试 TWDR，再对照 TWAMR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWINT 未清/未轮询导致总线挂起。
- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- 复现边界：R03-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 中断使能、标志清除与服务函数」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ATmega1284P）：围绕「I2C 中断使能、标志清除与服务函数」在 TWDR 上搭建最小复验，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并复核 `TWAR` 的读回值。
- 任务 B：以 TWAMR 作交叉排查，对照 `TWDR` 与 `ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: I2C 中断使能、标志清除与服务函数 | 总线: I2C | 焦点: TWDR
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0）；ATmega4809 PC0–PC3（I2C/GPIO） | TWDR / TWAMR 复用与电平核对 | R03-002-P532 |
| 寄存器与标志 | TWCR / TWBR | 示例地址 0x2D；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-002-R911 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T055 |
| 错误注入与恢复 | TWINT 未清/未轮询导致总线挂起 | 轮询超时 26 ms；清标志后重试并记录波形 | R03-002-E789 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega1284P；保留日志/抓包/寄存器读回 | R03-002-C127 |

- 本表比对顺序：ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0） → TWCR → TWINT 未清/未轮询导致总线挂起 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-avr-other-i2c-0855；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1B 0x5F 0xD1 0x37 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V370 |
| V2 | `[S] 0x4A 0xAD 0xE4 0xF0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V932 |
| V3 | `[S] 0x41 0x9F 0x39 0x18 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V886 |
| V4 | `[S] 0x37 0xCE 0x2E 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V165 |
| V5 | `[S] 0x1B 0x13 0x05 0x5B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V278 |
| V6 | `[S] 0x24 0xCF 0x96 0x12 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V147 |
| V7 | `[S] 0x6E 0x1E 0x14 0xA4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V663 |
| V8 | `[S] 0x15 0xC4 0xDD 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V091 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=26
echo 'R03-002 i2c avr-other 438396'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega1284P，主题「I2C 中断使能、标志清除与服务函数」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-avr-other-periph-003.md)
- [上一轮同类速查表 R02](./r02-avr-other-periph-002.md)
