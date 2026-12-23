---
title: "ATtiny 外设/寄存器速查表：模拟比较器 / 基准（ATtiny1614 (tinyAVR 1-series)）"
description: "ATtiny 外设/寄存器速查表：模拟比较器 / 基准；适用 ATtiny1614 (tinyAVR 1-series) 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1614 (tinyAVR 1-series) / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：模拟比较器 / 基准（ATtiny1614 (tinyAVR 1-series)）

> **适用型号/版本**：ATtiny（代表型号：ATtiny1614 (tinyAVR 1-series)）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1614 (tinyAVR 1-series)（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模拟比较器 / 基准**：关键寄存器/接口 ACSR / DIDR1；配置与用法：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；易错/边界：输入共模范围；迟滞/噪声；可关闭比较器省电。
2. **跨平台 Flash/NVS** 寄存器组：ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；使用要点：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；限制条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备；初始化前先确认外设时钟/引脚复用与复位值。
3. **睡眠模式** — 配置入口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；边界条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USI（ATtiny 等）**：关键寄存器/接口 USISR / USICR / USIDR；配置与用法：3 线 USI 可模拟 SPI/I2C；需软件状态机；易错/边界：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI。
5. **外部中断 / PCINT** 寄存器组：EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；使用要点：INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；限制条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台时钟树** — 配置入口 PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；边界条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台低功耗**：关键寄存器/接口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；配置与用法：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；易错/边界：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
8. **GPIO 端口** 寄存器组：DDRx / PORTx / PINx（x=B/C/D 等）；使用要点：写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；限制条件：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件；初始化前先确认外设时钟/引脚复用与复位值。
9. **引脚变化中断/引脚复用** — 配置入口 PCINT / ADC / Timer / USART 共用；ATmega328P 引脚少而复用密集；使用外设前查引脚功能表；边界条件：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USART0（/USART1 等）**：关键寄存器/接口 UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；配置与用法：异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；易错/边界：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC。
11. **SPI** 寄存器组：SPCR / SPSR / SPDR；使用要点：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；限制条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；初始化前先确认外设时钟/引脚复用与复位值。
12. **EEPROM** — 配置入口 EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；边界条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |
| 跨平台 Flash/NVS | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM | Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同 | Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备 |
| 睡眠模式 | SMCR（SE/SM2–0）；sleep_mode/sleep_cpu | Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒 | 进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟 |
| USI（ATtiny 等） | USISR / USICR / USIDR | 3 线 USI 可模拟 SPI/I2C；需软件状态机 | 非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI |
| 外部中断 / PCINT | EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect | INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚 | PCINT 共用向量；中断服务简短；未清标志会重复进中断 |
| 跨平台时钟树 | PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度 | 迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点 | 忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因 |

## 命令 / 代码片段

```c
/* ATtiny 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：模拟比较器 / 基准；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATtiny「模拟比较器 / 基准」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATtiny1614 (tinyAVR 1-series) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：输入共模范围；迟滞/噪声；可关闭比较器省电。
- 边界条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「模拟比较器 / 基准」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模拟比较器 / 基准」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-attiny-periph-005](./r01-attiny-periph-005.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：SPI（ATtiny2313）](./r01-attiny-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：USI（ATtiny85）](./r01-attiny-pinout-001.md)
