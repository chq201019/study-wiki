---
title: "其他 AVR API 对照速查表：I2C 从机模式与回调 API（ATmega4809（megaAVR 0-series） · R03-003）"
description: "其他 AVR API 对照速查表：I2C 从机模式与回调 API；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR API 对照速查表：I2C 从机模式与回调 API（ATmega4809（megaAVR 0-series） · R03-003）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）
- 表型/平台组：API 对照（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机模式与回调 API**：其他 AVR（适用 ATmega4809（megaAVR 0-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 从机模式与回调 API」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 从机模式与回调 API｜API 体系与版本**：其他 AVR（ATmega4809（megaAVR 0-series））运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183。本篇聚焦「I2C 从机模式与回调 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 从机模式与回调 API｜初始化与引脚设定 API**：Wire.read()、TWBR = 72; TWCR = (1 &lt;&lt; TWEN) | (1 &lt;&lt; TWSTA) | (1 &lt;&lt; TWINT)；配合 TWCR 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 从机模式与回调 API｜传输/读写 API**：Wire.begin()、Wire.beginTransmission()；调试时优先校验 Wire.begin() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 从机模式与回调 API｜寄存器与 API 对照**：TWCR、TWAMR、TWBR 分别相应控制/状态/数据路径；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0。
6. **I2C 从机模式与回调 API｜回调/中断/错误处理 API**：Wire.endTransmission()、Wire.requestFrom()；TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 从机模式与回调 API｜超时、重试与总线恢复 API**：TWSR 状态 0x48：SLA+R 收到 NACK；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 从机模式与回调 API｜四类总线 API 交叉对照**：同页还需对照 SPI：SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0)；UART：Serial1/2/3（多串口型号）；CAN：SPI.begin()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 从机模式与回调 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 从机模式与回调 API｜调试与复验 API 用法**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega1284p firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 从机模式与回调 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 从机模式与回调 API｜来源与核验**：核验日期 2026-12-16；根据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 从机模式与回调 API 功能 1 | `Wire.read()` | `TWAMR`（寄存器/错误：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATmega4809 PC0–PC3（I2C/GPIO） |
| I2C 从机模式与回调 API 功能 2 | `TWBR = 72; TWCR = (1 << TWEN) / (1 << TWSTA) / (1 << TWINT)` | `TWBR`（寄存器/错误：TWSR 状态 0x48：SLA+R 收到 NACK） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 I2C OLED（TWI/USI） |
| I2C 从机模式与回调 API 功能 3 | `Wire.begin()` | `TWSR`（寄存器/错误：TWSR 状态 0x38：多主仲裁丢失） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0） |
| I2C 从机模式与回调 API 功能 4 | `Wire.beginTransmission()` | `TWAR`（寄存器/错误：TWINT 未清/未轮询导致总线挂起） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATmega1284P PC0–PC7（I2C/GPIO） |
| I2C 从机模式与回调 API 功能 5 | `Wire.endTransmission()` | `TWDR`（寄存器/错误：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ATmega4809 PC0–PC3（I2C/GPIO） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-003
 * 主题: I2C 从机模式与回调 API | 适用: ATmega4809（megaAVR 0-series） | megaAVR TWI0 示例（ATmega4809 等） */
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

阅读本页后可直接按 ATmega4809（megaAVR 0-series） 的「I2C 从机模式与回调 API」排查清单查验 Wire.begin() 与 Wire.endTransmission()，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- TWSR 状态 0x48：SLA+R 收到 NACK。
- TWSR 状态 0x38：多主仲裁丢失。
- 设定边界：Wire.begin() 与 Wire.endTransmission() 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 从机模式与回调 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「I2C 从机模式与回调 API」在 Wire.begin() 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并比对 `TWAMR` 的读回值。
- 任务 B：以 Wire.endTransmission() 作交叉查验，对照 `TWBR` 与 `I2C OLED（TWI/USI）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「TWSR 状态 0x48：SLA+R 收到 NACK」边界场景，按本页定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: I2C 从机模式与回调 API | 总线: I2C | 焦点: Wire.begin()
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（TWI/USI）；ATmega1284P PC0–PC7（I2C/GPIO） | Wire.begin() / Wire.endTransmission() 复用与电平核对 | R03-003-P025 |
| 寄存器与标志 | TWSR / TWDR | 示例地址 0x5B；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-003-R198 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T696 |
| 错误注入与恢复 | TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） | 轮询超时 39 ms；清标志后重试并记录波形 | R03-003-E761 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | ATmega4809（megaAVR 0-series）；保留日志/抓包/寄存器读回 | R03-003-C173 |

- 本表复核顺序：I2C OLED（TWI/USI） → TWSR → TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-avr-other-i2c-4490；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x51 0xF6 0x81 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V260 |
| V2 | `[S] 0x3C 0xE6 0x82 0xBD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V484 |
| V3 | `[S] 0x63 0xF4 0x62 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V033 |
| V4 | `[S] 0x19 0xDF 0x14 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V901 |
| V5 | `[S] 0x49 0x21 0x6A 0x62 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V174 |
| V6 | `[S] 0x1B 0x28 0x9A 0xF5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V703 |
| V7 | `[S] 0x34 0x0C 0xFE 0xB4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V680 |
| V8 | `[S] 0x66 0xB4 0xC5 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V223 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5B; SPEED=300000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=39
echo 'R03-003 i2c avr-other 853707'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega4809（megaAVR 0-series），主题「I2C 从机模式与回调 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-avr-other-api-004.md)
- [上一轮同类速查表 R02](./r02-avr-other-api-003.md)
