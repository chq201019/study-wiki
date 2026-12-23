---
title: "ATmega328P 外设/寄存器速查表：Fuse / Lock（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 外设/寄存器速查表：Fuse / Lock；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU (Arduino Nano) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega328P 外设/寄存器速查表：Fuse / Lock（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Fuse / Lock**：关键寄存器/接口 LOW / HIGH / EXTENDED fuse；Lock bits；配置与用法：CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；易错/边界：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器。
2. **EEPROM** 寄存器组：EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；使用要点：按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；限制条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO 端口** — 配置入口 DDRx / PORTx / PINx（x=B/C/D 等）；写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；边界条件：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **跨平台寄存器抽象**：关键寄存器/接口各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；配置与用法：对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；易错/边界：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证。
5. **Timer0 / Timer1 / Timer2** 寄存器组：TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；使用要点：8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；限制条件：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台时钟树** — 配置入口 PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；边界条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台 Flash/NVS**：关键寄存器/接口 ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；配置与用法：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；易错/边界：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备。
8. **SPI** 寄存器组：SPCR / SPSR / SPDR；使用要点：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；限制条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；初始化前先确认外设时钟/引脚复用与复位值。
9. **TWI（I2C）** — 配置入口 TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；边界条件：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB（ATmega32U4 等）**：关键寄存器/接口 USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；配置与用法：原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；易错/边界：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序。
11. **跨平台低功耗** 寄存器组：ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；使用要点：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；限制条件：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台 DMA/搬运** — 配置入口 ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA；没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射；边界条件：软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Fuse / Lock | LOW / HIGH / EXTENDED fuse；Lock bits | CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN | 误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器 |
| EEPROM | EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE） | 按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次 | 写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验 |
| GPIO 端口 | DDRx / PORTx / PINx（x=B/C/D 等） | 写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚 | 读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件 |
| 跨平台寄存器抽象 | 各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象 | 对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态 | 直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证 |
| Timer0 / Timer1 / Timer2 | TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B | 8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024 | Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序 |
| 跨平台时钟树 | PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度 | 迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点 | 忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因 |

## 命令 / 代码片段

```c
/* ATmega328P 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：Fuse / Lock；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

在 ATmega328P-AU (Arduino Nano) 上落实「Fuse / Lock」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器。
- 边界条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「Fuse / Lock」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Fuse / Lock」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-atmega328p-periph-012](./r01-atmega328p-periph-012.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：模拟比较器 / 基准（ATmega328P-PU (A](./r01-atmega328p-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：TWI（I2C）（Pro Mini 3.3V/5V](./r01-atmega328p-periph-003.md)
