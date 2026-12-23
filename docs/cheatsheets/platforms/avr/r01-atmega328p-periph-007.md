---
title: "ATmega328P 外设/寄存器速查表：跨平台 Flash/NVS（Pro Mini 3.3V/5V）"
description: "ATmega328P 外设/寄存器速查表：跨平台 Flash/NVS；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega328P 外设/寄存器速查表：跨平台 Flash/NVS（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台 Flash/NVS**：关键寄存器/接口 ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；配置与用法：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；易错/边界：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备。
2. **睡眠模式** 寄存器组：SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；使用要点：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；限制条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；初始化前先确认外设时钟/引脚复用与复位值。
3. **模拟比较器 / 基准** — 配置入口 ACSR / DIDR1；比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；边界条件：输入共模范围；迟滞/噪声；可关闭比较器省电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **TWI（I2C）**：关键寄存器/接口 TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；配置与用法：硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；易错/边界：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环。
5. **Flash / Bootloader / SPM** 寄存器组：SPMCSR / Boot 区 / 中断向量表；使用要点：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；限制条件：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台 DMA/搬运** — 配置入口 ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA；没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射；边界条件：软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC**：关键寄存器/接口 ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；配置与用法：10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；易错/边界：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入。
8. **SPI** 寄存器组：SPCR / SPSR / SPDR；使用要点：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；限制条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；初始化前先确认外设时钟/引脚复用与复位值。
9. **模拟外设/内部资源** — 配置入口内部 1.1V 参考 / 温度传感器 / 振荡器校准；ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；边界条件：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO 端口**：关键寄存器/接口 DDRx / PORTx / PINx（x=B/C/D 等）；配置与用法：写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；易错/边界：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件。
11. **Timer0 / Timer1 / Timer2** 寄存器组：TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；使用要点：8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；限制条件：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序；初始化前先确认外设时钟/引脚复用与复位值。
12. **外部中断 / PCINT** — 配置入口 EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；边界条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 跨平台 Flash/NVS | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM | Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同 | Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备 |
| 睡眠模式 | SMCR（SE/SM2–0）；sleep_mode/sleep_cpu | Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒 | 进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟 |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |
| TWI（I2C） | TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等 | 硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理 | 需外部上拉；总线挂死恢复；状态码判断不完整导致死循环 |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |
| 跨平台 DMA/搬运 | ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA | 没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射 | 软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐 |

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
    // 备注：跨平台 Flash/NVS；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega328P 的「跨平台 Flash/NVS」往往牵涉时钟、复用与电平三处约束，Pro Mini 3.3V/5V 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备。
- 边界条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「跨平台 Flash/NVS」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「跨平台 Flash/NVS」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-atmega328p-periph-009](./r01-atmega328p-periph-009.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：EEPROM（ATmega328P-AU (Ardui](./r01-atmega328p-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：调试与编程接口（ATmega328PB](./r01-atmega328p-periph-008.md)
